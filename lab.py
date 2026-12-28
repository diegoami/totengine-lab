#!/usr/bin/env python3
"""ToTEngine lab: experiments with computer players, counted from the games kept here.

    python3 lab.py tables            writes VICTORIES.md, results/*/README.md and the index in README.md from the raw games
    python3 lab.py check             says whether they are what the raw games give (nothing is written)
    python3 lab.py commits CHECKOUT  says which commits named in these pages no checkout has (several, separated by commas)
    python3 lab.py plan NAME         the arena's commands of an experiment, arm by arm
    python3 lab.py run NAME ENGINE   plays them with a checkout of the engine, into work/NAME (needs your own game files)

An experiment is one JSON file in experiments/: its question, its answer, what counts as success, its arms with their
line-ups and seeds, and which arms are compared. A raw game is one line of JSON from the engine's arena: civilizations are
numbers, and nothing of a game's files is in it. Python 3.11 or later and nothing else.
"""

import argparse
import csv
import itertools
import json
import math
import os
import random
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARK = "<!-- index -->", "<!-- /index -->"
AGES = ["Ancient", "Medieval", "Renaissance and discovery", "18th century and Napoleonic", "Industrial", "World wars", "Modern", "Fantasy and other"]
VERDICTS = ["decisive victory", "marginal victory", "stalemate", "marginal defeat", "decisive defeat"]
#: The computer players, as the pages call them.
PLAYERS = {"original-units-1": "the original's AI, ported", "builtin-1": "ToTEngine's own", "builtin-2": "ToTEngine's second", "mge-ai": "Multiplayer Gold's own"}
SOURCES = {"ToTEngine": "https://github.com/diegoami/totengine", "OpenCiv2 lab": "https://github.com/diegoami/openciv2_lab"}


def load(path):
    games = {}
    for line in path.read_text().splitlines():
        game = json.loads(line)
        if game["seed"] in games:
            raise SystemExit(f"{path}: seed {game['seed']} twice")
        games[game["seed"]] = game
    return dict(sorted(games.items()))


def seeds_of(text):
    out = []
    for part in text.split(","):
        first, _, last = part.partition("-")
        out.extend(range(int(first), int(last or first) + 1))
    return out


def flips(differences, rounds=20000):
    """How often a mean at least as far from 0 comes about when each pair could as well have been the other way round:
    exact up to 16 pairs, drawn beyond."""
    n, seen = len(differences), abs(sum(differences))
    if n <= 16:
        signs, total = itertools.product((1, -1), repeat=n), 2**n
    else:
        rng = random.Random(1)
        signs, total = (tuple(rng.choice((1, -1)) for _ in range(n)) for _ in range(rounds)), rounds
    return sum(abs(sum(s * d for s, d in zip(row, differences))) >= seen for row in signs) / total


def interval(differences, rounds=4000):
    """Between what the mean difference lies, 95 in 100 (percentile bootstrap)."""
    rng, n = random.Random(1), len(differences)
    means = sorted(sum(rng.choices(differences, k=n)) / n for _ in range(rounds))
    return means[int(rounds * 0.025)], means[int(rounds * 0.975) - 1]


def compared(before, after, civ):
    seeds = sorted(set(before) & set(after))
    d = [after[s]["end"][civ] - before[s]["end"][civ] for s in seeds]
    return {"n": len(seeds), "mean": statistics.fmean(d), "interval": interval(d), "better": sum(x > 0 for x in d), "worse": sum(x < 0 for x in d), "p": flips(d)}


def splits(a, b):
    """How often dealing the same games out by chance gives a difference of the means as large, by counting every way."""
    # For each number of games taken: how many ways lead to each sum.
    ways = [{} for _ in range(len(a) + 1)]
    ways[0][0] = 1
    for value in a + b:
        for taken in range(len(a), 0, -1):
            for total, n in ways[taken - 1].items():
                ways[taken][total + value] = ways[taken].get(total + value, 0) + n
    # The means' difference times both numbers of games, in whole numbers.
    apart = lambda total: abs((sum(a + b) - total) * len(a) - total * len(b))
    seen = apart(sum(a))
    return sum(n for total, n in ways[-1].items() if apart(total) >= seen) / math.comb(len(a + b), len(a))


def apart(one, other, civ):
    """Two groups of games that have no seeds in common: the difference of the mean objectives, between what it lies (95 in
    100), and how often chance alone gives one as large."""
    a, b = ([g["end"][civ] for g in games.values()] for games in (one, other))
    rng = random.Random(1)
    means = sorted(statistics.fmean(rng.choices(b, k=len(b))) - statistics.fmean(rng.choices(a, k=len(a))) for _ in range(4000))
    return {"mean": statistics.fmean(b) - statistics.fmean(a), "interval": (means[100], means[3899]), "p": splits(a, b)}


def experiments():
    return {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / "experiments").glob("*.json"))}


def games_of(name, arm):
    path = ROOT / "results" / name / arm["games"]
    games = load(path)
    if sorted(games) != seeds_of(arm["seeds"]):
        raise SystemExit(f"{path}: the seeds are not those of the experiment")
    if any(g["lineup"] != arm["lineup"] for g in games.values()):
        raise SystemExit(f"{path}: another line-up than the experiment's")
    # A game in which the original's AI came to something the engine lacks (`gaps`) is faulty and counts for nothing.
    arm["faulty"] = sum(g["gaps"] > 0 for g in games.values())
    # Where the author's own event ends a game as lost, its line says only that it ended early, with several left.
    for g in games.values():
        if arm.get("early") == "lost" and g["verdict"][g["protagonist"]] is None and sum(map(bool, g["end_cities"][1:])) > 1:
            g["verdict"] = [4] * 8
    return {seed: g for seed, g in games.items() if not g["gaps"]}


def number(value):
    return f"{value:g}"


def chance(p):
    return f"{p:.3f}" if p >= 0.001 else "under 0.001"


def rank(game, civ):
    """The civ's verdict, 0 for a decisive victory to 4 for a decisive defeat. A game that ended early has none of its
    own: whoever is left alone has conquered all others, and where an event removed everybody all have lost."""
    left = [c for c in range(1, 8) if game["end_cities"][c]]
    if game["verdict"][civ] is None and len(left) < 2:
        return 0 if left == [civ] else 4
    return game["verdict"][civ]


def fate(games, civ, mirror=False):
    """Won, stalemate, lost by the scenario's own thresholds; nothing where the civ has no verdict of its own."""
    ranks = [r for r in (rank(g, civ) for g in games.values() if mirror or g["protagonist"] in (0, civ)) if r is not None]
    return f"{sum(r < 2 for r in ranks)}, {ranks.count(2)}, {sum(r > 2 for r in ranks)}" if ranks else ""


def named(exp, arm, civ):
    return arm.get("names", exp["civs"]).get(str(civ), f"civ {civ}")


def scripted(name, exp):
    """The scripted player's games: a line of tab-separated values each, for they are not the arena's."""
    spec = exp["scripted"]
    with open(ROOT / "results" / name / spec["games"], newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    civ, (_, computer) = spec["civ"], next(iter({a["name"]: (a, games_of(name, a)) for a in exp["arms"]}.values()))
    out = []
    for title, sets in spec["sets"].items():
        out += [f"## {title}", "", "| Strategy | Opponents | Seeds | Games | Median | Lowest to highest | Won, stalemate, lost |", "| --- | --- | --- | ---: | ---: | --- | --- |"]
        groups = {}
        for row in rows:
            if row["set"] in sets:
                groups.setdefault((row["opponents"], row["style"]), []).append(row)
        for (opponents, style), group in sorted(groups.items(), key=lambda g: (g[0][0], statistics.median(int(r["points"]) for r in g[1])), reverse=True):
            points, seeds = [int(r["points"]) for r in group], sorted(int(r["seed"]) for r in group)
            ends = [r["verdict"] for r in group]
            won, even = sum("Victory" in v for v in ends), ends.count("Stalemate")
            out.append(f"| `{style}` | `{opponents}` | {seeds[0]} to {seeds[-1]} | {len(group)} | {number(statistics.median(points))} | {min(points)} to {max(points)} | {won}, {even}, {len(ends) - won - even} |")
        out.append("")
    mine = {int(r["seed"]): int(r["points"]) for r in rows if [r["set"], r["opponents"], r["style"]] == spec["against_computer"]}
    d = [mine[s] - g["end"][civ] for s, g in computer.items()]
    low, high = interval(d)
    out += ["## Against a computer in the same seat", "", f"The same {len(d)} seeds with the original's AI in every seat. The scripted player has {statistics.fmean(d):+.1f} objectives more on average "
            f"({low:+.1f} to {high:+.1f}, 95 in 100; chance alone {chance(flips(d))}); it is ahead on {sum(x > 0 for x in d)} seeds and behind on {sum(x < 0 for x in d)}.", ""]
    return out, len(rows)


def played(name, exp, sets):
    """The games of a player program, a set after the other. Each is a line of its own judge, not of the arena: the
    verdict is the one of the side played, `deciding` the points of the side whose objectives decide. The original's AI in
    the same seat (`computer`) comes from the arena, and its lines are put into that form."""
    out, civ = [], exp["player"].get("civ")
    for part in exp["player"].get(sets, []):
        games = load(ROOT / "results" / name / part["games"])
        if sets == "computer":
            ranks = {s: rank(g, civ) for s, g in games.items()}
            games = {s: {"seed": s, "won": ranks[s] < 2, "verdict": VERDICTS[ranks[s]].title(), "deciding": g["end"][g["protagonist"]]} for s, g in games.items()}
        if sorted(games) != seeds_of(part["seeds"]):
            raise SystemExit(f"{name}/{part['games']}: the seeds are not those of the experiment")
        out.append((part, games))
    return out


def program(name, exp):
    """The page's table of a player program: its games beside those of the original's AI in the seat and of a seat that only ends its turns."""
    p = exp["player"]
    out = ["## Games", "", f"The {p['side']} against {p['against']}. Points are those of the {p['deciding']}, whose objectives decide: the {p['better']} the better.", "",
           "| Who plays | Rules and opponent | Seeds | Games | Won | Decisive | Stalemate | Lost | Points of the " + p["deciding"] + ", median | Lowest to highest | Seeds not won |", "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |"]
    total = 0
    for sets in ("judged", "computer", "idle"):
        for part, games in played(name, exp, sets):
            total += len(games)
            won = [g for g in games.values() if g["won"]]
            missed = [str(s) for s, g in games.items() if not g["won"]]
            even = sum(g["verdict"] == "Stalemate" for g in games.values())
            points = [g["deciding"] for g in games.values()]
            out.append(f"| {part['name']} | {part['play']} | {part['seeds']} | {len(games)} | {len(won)} | {sum(g['verdict'] == 'Decisive Victory' for g in won)} | {even} | {len(missed) - even} | "
                       f"{number(statistics.median(points))} | {min(points)} to {max(points)} | {'all' if len(missed) == len(games) else ', '.join(missed) if len(missed) < 9 else 'the others'} |")
    return [*out, ""], total


def pieces(name, exp):
    """A player program with one part of its plan left out at a time, against the whole on the same seeds."""
    p = exp["parts"]
    read = lambda file: load(ROOT / "results" / name / file)
    whole, wanted = read(p["whole"]["games"]), seeds_of(p["seeds"])
    # Where another civ's objectives decide the verdict, theirs are counted, and fewer are better.
    others = p.get("others")
    key, sign = ("deciding", -1) if others else ("own", 1)
    out = ["## One part left out at a time", "", *([f"The points are those of the {others['name']}, which decide: the fewer the better.", ""] if others else []),
           "| Left out | Won | Median points | Lowest to highest | Mean difference | Better, worse | Chance alone |", "| --- | ---: | ---: | --- | ---: | :---: | ---: |"]
    total = 0
    for part in [p["whole"], *p["without"]]:
        games = read(part["games"])
        if sorted(games) != wanted:
            raise SystemExit(f"{name}/{part['games']}: the seeds are not those of the experiment")
        total += len(games)
        points, d = [g[key] for g in games.values()], [sign * (g[key] - whole[s][key]) for s, g in games.items()]
        against = f"{sign * statistics.fmean(d):+.1f} | {sum(x > 0 for x in d)}, {sum(x < 0 for x in d)} | {flips(d):.4f}" if part is not p["whole"] else " | | "
        out.append(f"| {part['name']} | {sum(g['won'] for g in games.values())} of {len(games)} | {number(statistics.median(points))} | {min(points)} to {max(points)} | {against} |")
    games = read(p["computer"])
    points = [g["end"][others["civ"] if others else p["civ"]] for g in games.values()]
    out.append(f"| *the original's AI in the seat instead* | {sum(rank(g, p['civ']) < 2 for g in games.values())} of {len(games)} | {number(statistics.median(points))} | {min(points)} to {max(points)} | | | |")
    return [*out, ""], total + len(games)


def programs(exps):
    """The table of the player programs for the victories."""
    out = []
    plans = [(name, exp) for name, exp in exps.items() if "player" in exp]
    for name, exp in sorted(plans, key=lambda plan: AGES.index(plan[1]["player"]["age"])):
        p = exp["player"]
        sets = {}
        for part, games in played(name, exp, "judged"):
            sets.setdefault(part["play"], []).append(f"{sum(g['won'] for g in games.values())} of {len(games)} (seeds {part['seeds']})")
        won = "; ".join(f"{play}: {', '.join(won)}" for play, won in sets.items())
        control = {sets: [g for _, games in played(name, exp, sets) for g in games.values()] for sets in ("computer", "idle")}
        share = lambda games: f"{sum(g['won'] for g in games)} of {len(games)}" if games else ""
        game = {s: g for part, games in played(name, exp, "judged") if part["play"] == p["current"] for s, g in games.items()}[p["show"]]
        out.append(f"| {p['age']} | {p['scenario']} | {p['side']} | [{p['strategy_name']}]({p['strategy']}) | {p['application']} | {p['against']} | {won} | {share(control['computer'])} | {share(control['idle'])} | "
                   f"{game['verdict'].lower()} | {p['show']} | [`{p['commit'][:8]}`]({SOURCES[p['application']]}/commit/{p['commit']}) | `{p['command']}` | [experiment](results/{name}/README.md) |")
    return ["## Won by a plan", "", "A **player program with a strategy** plays one side, straight through and with nothing taken back; the computer plays the others. The strategy is written down, and was found by playing. "
            "*The original's AI in the seat*: how often the side wins when the computer plays it too. *Only ends its turns*: when nobody does.", "",
            "| Age | Scenario | Side played | Strategy | Application | Against | Won | The original's AI in the seat | Only ends its turns | Verdict | Seed | Commit | Watch it | Games |",
            "| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | --- | ---: | --- | --- | --- |", *out, "",
            "**Watch it** opens the recorded game of that seed in the browser, on the map; for a window of its own put `--features desktop --bin totdesktop` in place of `--bin totplay`. The keys 1 to 4 set the speed, and 1 shows the most. "
            "At the end it says whether the board is the recorded one. It needs a checkout of the commit, your own Test of Time with the scenario in its folder, and:", "",
            "```bash", "export CIVTOT_HOME=/path/to/CIVTOT", "```", ""]


def beside(exp, arms, pairs, left, right):
    out = [f"| Scenario | Civ | Median: {left}, {right} | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: {left} | {right} |", "| --- | --- | --- | ---: | :---: | ---: | --- | --- |"]
    for pair in pairs:
        (arm, one), (_, other) = arms[pair["one"]], arms[pair["other"]]
        if not (one and other):
            out.append(f"| {arm['title']} | not played in both yet | | | | | | |")
            continue
        for civ in pair["civs"]:
            r = apart(one, other, civ)
            p = f"{r['p']:.4f}" if r["p"] >= 0.0001 else "under 0.0001"
            out.append(f"| {arm['title']} | {named(exp, arm, civ)} | {', '.join(number(statistics.median(g['end'][civ] for g in side.values())) for side in (one, other))} | {r['mean']:+.1f} | "
                       f"{r['interval'][0]:+.1f} to {r['interval'][1]:+.1f} | {p} | {fate(one, civ)} | {fate(other, civ)} |")
    return out


def tables(name, exp):
    arms = {arm["name"]: (arm, {} if arm.get("pending") else games_of(name, arm)) for arm in exp.get("arms", [])}
    out = [f"# {exp['title']}", "", "*Made by `lab.py tables` from the raw games beside it.*" if arms or "player" in exp or "parts" in exp else "*Kept as it was reported.*", "", f"**Question.** {exp['question']}", "",
           f"**Answer.** {exp['answer']}", ""]
    if exp.get("success"):
        out += [f"**What counts as success.** {exp['success']}", ""]
    if exp.get("limits"):
        out += [f"**Limits.** {exp['limits']}", ""]
    out += [f"**Scenario.** {exp['scenario']}. **Engine.** {exp['engine']}", ""]
    if exp.get("comparisons"):
        other = f" The objectives counted are those of the {exp['civs'][str(exp['counts'])]}, which decide: the difference is how many fewer they hold." if exp.get("counts") else ""
        out += ["## Comparisons", "", f"The same seeds on both sides; objectives at the deadline.{other}", ""]
        for part in dict.fromkeys(c["part"] for c in exp["comparisons"]):
            out += [f"### {part}", "", "| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |",
                    "| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |"]
            for c in (c for c in exp["comparisons"] if c["part"] == part):
                (_, before), (_, after), civ = arms[c["against"]], arms[c["arm"]], c["civ"]
                # Where another civ's objectives decide, theirs are counted, and the difference is how many fewer they are.
                counts = exp.get("counts", civ)
                r = compared(before, after, civ) if counts == civ else compared(after, before, counts)
                medians = [statistics.median(g["end"][counts] for g in side.values()) for side in (before, after)]
                was, now = (fate(side, civ, bool(exp.get("counts"))) for side in (before, after))
                out.append(f"| {c['arm']} | {c['against']} | {named(exp, arms[c['arm']][0], civ)} | {r['n']} | {number(medians[0])} to {number(medians[1])} | {r['mean']:+.1f} | "
                           f"{r['interval'][0]:+.1f} to {r['interval'][1]:+.1f} | {r['better']}, {r['worse']} | {chance(r['p'])} | {now}{f' (before: {was})' if was else ''} |")
            out.append("")
    if exp.get("apart"):
        out += ["## Side by side", "", "The two applications deal other games from the same seed, so nothing is paired: the distributions are compared. *Chance alone* counts every way of dealing the games out.", "",
                *beside(exp, arms, exp["apart"], "ToTEngine", "OpenCiv2 lab"), ""]
    if exp.get("rules"):
        out += ["## What the patch's rules change in ToTEngine", "", exp["rules_note"], "", *beside(exp, arms, exp["rules"], "without", "with the rules"), ""]
    if arms and not exp.get("scripted"):
        out += ["## Arms", "", "| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |", "| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |"]
        for arm, games in arms.values():
            if not games:
                out.append(f"| {arm['name']} | `{arm['lineup']}` | | {arm['seeds']} | {arm.get('faulty', '')} | {'not played yet' if arm.get('pending') else ''} | | | | |")
            for civ in arm["civs"] if games else []:
                end = [g["end"][civ] for g in games.values()]
                start = statistics.median(g["start"][civ] for g in games.values())
                out.append(f"| {arm['name']} | `{arm['lineup']}` | {'`' + arm['sheet'] + '`' if arm.get('sheet') else ''} | {arm['seeds']} | {arm['faulty']} | {named(exp, arm, civ)} | {number(start)} | "
                           f"{number(statistics.median(end))} | {number(min(end))} to {number(max(end))} | {fate(games, civ, bool(exp.get('counts')))} |")
        out.append("")
    more = 0
    if "player" in exp:
        lines, more = program(name, exp)
        out += lines
    if "parts" in exp:
        lines, more = pieces(name, exp)
        out += lines
    if exp.get("scripted"):
        lines, more = scripted(name, exp)
        out += lines
    out += exp.get("notes", [])
    return "\n".join(out).rstrip() + "\n", more + sum(len(g) for _, g in arms.values())


def seat(lineup, civ):
    """Who plays the civ, and who the others."""
    others, *odd = lineup.split(",")
    odd = dict(part.split("=") for part in odd)
    mine = odd.pop(str(civ), others)
    return mine, others, {int(c): player for c, player in odd.items()}


def who(arm, civ):
    """The columns "in the winner's seat" and "in the others"."""
    mine, others, odd = seat(arm["lineup"], civ)
    return PLAYERS[mine], PLAYERS[others] + "".join(f"; {arm['names'][str(c)]}: {PLAYERS[p]}" for c, p in odd.items())


def victories(exps):
    """One row for the likeliest and one for the closest win of each scenario, application and kind of player in the winner's seat."""
    groups, best, order = {}, {}, {}
    for name, exp in exps.items():
        for arm in exp.get("arms", []):
            if "scenario" not in arm or arm.get("pending"):
                continue
            place = (AGES.index(arm["age"]), order.setdefault(arm["scenario"], len(order)), arm["scenario"], arm.get("application", "ToTEngine"))
            groups.setdefault(place, {})
            games = games_of(name, arm)
            if not games:
                continue
            chosen = next(iter(games.values()))["protagonist"]
            for civ in [chosen] if chosen else [int(c) for c in arm["names"]]:
                ranks = {s: rank(g, civ) for s, g in games.items()}
                won = sum(r < 2 for r in ranks.values())
                seed = min(games, key=lambda s: (ranks[s], 0 if ranks[s] < 2 else -games[s]["end"][civ], s))
                row = {"arm": arm, "civ": civ, "seed": seed, "rank": ranks[seed], "points": games[seed]["end"][civ], "won": won, "of": len(games),
                       "decisive": sum(r == 0 for r in ranks.values())}
                if won:
                    groups[place].setdefault(who(arm, civ)[0], []).append(row)
                known = best.get(place)
                if known is None or (row["rank"], -row["points"]) < (known["rank"], -known["points"]):
                    best[place] = row
    out, none = [], []
    for place in sorted(groups):
        if not groups[place]:
            if place in best:
                none.append((place, best[place]))
            continue
        # The kind of player that wins most often first; "closest" is the win share nearest to one half.
        kinds = sorted(groups[place].values(), key=lambda rows: -max(r["won"] / r["of"] for r in rows))
        for rows in kinds:
            likeliest = max(rows, key=lambda r: (r["won"] / r["of"], r["decisive"] / r["of"]))
            others = [r for r in rows if r is not likeliest]
            out.append((place, "likeliest" if others else "only", likeliest))
            if others:
                out.append((place, "closest", min(others, key=lambda r: abs(r["won"] / r["of"] - 0.5))))
    return out, none


def shown(row):
    """The game in the words of its application's command."""
    arm = row["arm"]
    if "command" in arm:
        return arm["command"].format(seed=row["seed"], civ=row["civ"])
    file = f"--watch={arm['file']}"
    file = f'"{file}"' if " " in file or "&" in file else file
    return f"cargo run --release -p totui --bin totplay -- {file} --seed={row['seed']} --bots={arm['lineup']} --follow={row['civ']}"


def asks(arm):
    """The mark of a scenario that asks for the rules of the patch."""
    return " †" if arm.get("totpp") else ""


def victory_page(exps):
    plans = programs(exps)
    # An experiment says so until its games are played again on newer play.
    old = [exp["superseded"] for exp in exps.values() if exp.get("superseded")]
    out = ["# Victories", "", "*Made by `lab.py tables` from the raw games in `results/`.*", "",
           "Two kinds of victory, in this order:", "", "1. [Won by a plan](#won-by-a-plan): a program plays one side by a strategy that is written down here. This is how to win.",
              "2. [Computer players among themselves](#computer-players-among-themselves): which side comes out ahead, with which AI. This is no way to win.", "",
           "None of this says how the original game would end a scenario.", "", *plans, "## Computer players among themselves", "",
           "Which side comes out ahead, with which AI, in which application. Nobody plays to a plan here, and a seed only starts the same game again.", "",
           "- **Two rows a kind of player**: the *likeliest* win is the line-up in which that player wins most often; the *closest* the one whose share of wins is nearest to one half. *Only* means there is no second.",
           "- **Won** counts all games of the line-up. The verdict and the points are those of the one game that the seed and the command show: a decisive victory if there is one, else a marginal one, the first seed of that kind.",
           *([f"- **Played on commit `{old[0][:8]}`.** Computer play changes after it: on a newer version of ToTEngine the same seed plays another game. To see the games of this table, `git checkout {old[0][:8]}` first."] if old else []),
           *(["- **†** The scenario's author also asks for rules of the community patch ToTPP (`@COSMIC2`: no stack kills and others), and ToTEngine's games follow them; with `--totpp=off` the same seed plays another game."]
             if any(arm.get("totpp") for exp in exps.values() for arm in exp.get("arms", [])) else []),
           "- **A seed belongs to its application.** The same number starts another game elsewhere, so two applications can be compared by how often a side wins, never game by game.",
           "- **Points** are the scenario's objectives, a major one three. Verdicts go by the scenario's own thresholds; who alone is left before the last turn has won decisively.",
           "- **To watch one** in ToTEngine you need your own Test of Time: [once and every time](https://github.com/diegoami/totengine/issues/905), [where each scenario comes from](https://github.com/diegoami/totengine/blob/main/docs/scenarios.md). In the OpenCiv2 lab: [its recorded games](https://github.com/diegoami/openciv2_lab/tree/claude/tot-support/docs/tot-games), by the commit named here.",
           "",
           "| Age | Scenario | Application | AI in the winner's seat | AI in the others | Winner | Win | Verdict | Points | Won | Seed | Commit | Command |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |"]
    rows, none = victories(exps)
    for (age, _, scenario, application), kind, row in rows:
        arm, civ = row["arm"], row["civ"]
        mine, rest = who(arm, civ)
        out.append(f"| {AGES[age]} | {scenario}{asks(arm)} | {application} | {mine} | {rest} | {arm['names'][str(civ)]} | {kind} | {VERDICTS[row['rank']]} | {row['points']} | "
                   f"{row['won']} of {row['of']} | {row['seed']} | [`{arm['commit'][:8]}`]({SOURCES[application]}/commit/{arm['commit']}) | `{shown(row)}` |")
    if none:
        out += ["", "### No victory", "", "| Age | Scenario | Application | The best game | Verdict | Points | Seed | Command |", "| --- | --- | --- | --- | --- | ---: | ---: | --- |"]
        for (age, _, scenario, application), row in none:
            out.append(f"| {AGES[age]} | {scenario}{asks(row['arm'])} | {application} | {row['arm']['names'][str(row['civ'])]}, {who(row['arm'], row['civ'])[0]} | {VERDICTS[row['rank']]} | {row['points']} | {row['seed']} | `{shown(row)}` |")
    return "\n".join(out) + "\n"


def index(rows):
    out = [MARK[0], "", "| Question | Answer | Games | Engine |", "| --- | --- | ---: | --- |"]
    for name, exp, games in rows:
        out.append(f"| [{exp['question']}](results/{name}/README.md) | {exp['short']} | {games or exp.get('games', '')} | {exp['engine_short']} |")
    return "\n".join([*out, "", MARK[1]])


def pages():
    """Every page that is made, by path."""
    made, rows = {}, []
    for name, exp in experiments().items():
        if not exp.get("page_by_hand"):
            made[ROOT / "results" / name / "README.md"], games = tables(name, exp)
        else:
            games = 0
        rows.append((name, exp, games))
    readme = (ROOT / "README.md").read_text()
    before, rest = readme.split(MARK[0])
    made[ROOT / "README.md"] = before + index(rows) + rest.split(MARK[1])[1]
    made[ROOT / "VICTORIES.md"] = victory_page(experiments())
    return made


def commands(exp, arm, engine, work):
    sheet = [str(ROOT / arm["sheet"])] if arm.get("sheet") else []
    return [str(Path(engine) / "target/release/examples/arena"), f"{os.environ.get('CIVTOT_HOME', '$CIVTOT_HOME')}/{arm.get('file', exp.get('file'))}", arm["lineup"], arm["seeds"], str(os.cpu_count() or 1), *sheet]


def run(name, engine):
    exp, work = experiments()[name], ROOT / "work" / name
    for arm in exp["arms"]:
        out = work / arm["games"]
        if out.exists():
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        done = subprocess.run(commands(exp, arm, engine, work), capture_output=True, text=True)
        if done.returncode:
            raise SystemExit(f"{arm['name']}: {done.stderr}")
        out.write_text(done.stdout)
        kept = load(ROOT / "results" / name / arm["games"]) if (ROOT / "results" / name / arm["games"]).exists() else {}
        now = load(out)
        same = sum({**kept.get(s, {}), "seconds": 0} == {**g, "seconds": 0} for s, g in now.items())
        print(f"{arm['name']}: {same} of {len(now)} games are as kept here", flush=True)


def strangers(checkouts):
    """The commits named in the pages that none of the checkouts has: a name typed wrong, or history that is gone."""
    named = set()
    for path in [*ROOT.glob("*.md"), *ROOT.glob("strategies/*.md"), *ROOT.glob("results/*/*.md"), *ROOT.glob("experiments/*.json")]:
        named |= set(re.findall(r"(?:`|/commit/|/blob/|/tree/|checkout )([0-9a-f]{7,40})\b", path.read_text()))
    here = lambda name: any(subprocess.run(["git", "-C", c, "cat-file", "-e", f"{name}^{{commit}}"], capture_output=True).returncode == 0 for c in checkouts)
    # Sixteen digits are the checksum of a board.
    return sorted(name for name in named if len(name) != 16 and not here(name))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=["tables", "check", "commits", "plan", "run"])
    parser.add_argument("name", nargs="?")
    parser.add_argument("engine", nargs="?")
    args = parser.parse_args()
    if args.what in ("tables", "check"):
        stale = []
        for path, text in pages().items():
            if args.what == "tables":
                path.write_text(text)
            elif not path.exists() or path.read_text() != text:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            raise SystemExit("not what the raw games give: " + ", ".join(stale))
        return
    if args.what == "commits":
        lost = strangers((args.name or sys.exit("which checkouts?")).split(","))
        if lost:
            raise SystemExit("in no checkout: " + ", ".join(lost))
        return
    if args.name not in experiments():
        raise SystemExit("which experiment? " + ", ".join(experiments()))
    if args.what == "plan":
        for arm in experiments()[args.name].get("arms", []):
            print(" ".join(f'"{w}"' if " " in w else w for w in commands(experiments()[args.name], arm, args.engine or "ENGINE", None)))
    else:
        run(args.name, args.engine or sys.exit("where is the engine's checkout?"))


if __name__ == "__main__":
    main()
