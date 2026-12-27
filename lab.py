#!/usr/bin/env python3
"""ToTEngine lab: experiments with computer players, counted from the games kept here.

    python3 lab.py tables            writes results/*/README.md and the index in README.md from the raw games
    python3 lab.py check             says whether they are what the raw games give (nothing is written)
    python3 lab.py plan NAME         the arena's commands of an experiment, arm by arm
    python3 lab.py run NAME ENGINE   plays them with a checkout of the engine, into work/NAME (needs your own game files)

An experiment is one JSON file in experiments/: its question, its answer, what counts as success, its arms with their
line-ups and seeds, and which arms are compared. A raw game is one line of JSON from the engine's arena: civilizations are
numbers, and nothing of a game's files is in it. Python 3.11 or later and nothing else.
"""

import argparse
import itertools
import json
import os
import random
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARK = "<!-- index -->", "<!-- /index -->"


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


def experiments():
    return {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / "experiments").glob("*.json"))}


def games_of(name, arm):
    path = ROOT / "results" / name / arm["games"]
    games = load(path)
    if sorted(games) != seeds_of(arm["seeds"]):
        raise SystemExit(f"{path}: the seeds are not those of the experiment")
    if any(g["lineup"] != arm["lineup"] for g in games.values()):
        raise SystemExit(f"{path}: another line-up than the experiment's")
    if any(g["gaps"] for g in games.values()):
        raise SystemExit(f"{path}: a game read something unwritten")
    return games


def number(value):
    return f"{value:g}"


def chance(p):
    return f"{p:.3f}" if p >= 0.001 else "under 0.001"


def fate(games, civ):
    """Won, stalemate, lost by the scenario's own thresholds; nothing where the civ has no verdict of its own."""
    ranks = [g["verdict"][civ] for g in games.values() if g["protagonist"] in (0, civ) and g["verdict"][civ] is not None]
    return f"{sum(r < 2 for r in ranks)}, {ranks.count(2)}, {sum(r > 2 for r in ranks)}" if ranks else ""


def named(exp, arm, civ):
    return arm.get("names", exp["civs"]).get(str(civ), f"civ {civ}")


def tables(name, exp):
    arms = {arm["name"]: (arm, games_of(name, arm)) for arm in exp.get("arms", [])}
    out = [f"# {exp['title']}", "", "*Made by `lab.py tables` from the raw games beside it.*" if arms else "*Kept as it was reported.*", "", f"**Question.** {exp['question']}", "",
           f"**Answer.** {exp['answer']}", ""]
    if exp.get("success"):
        out += [f"**What counts as success.** {exp['success']}", ""]
    if exp.get("limits"):
        out += [f"**Limits.** {exp['limits']}", ""]
    out += [f"**Scenario.** {exp['scenario']}. **Engine.** {exp['engine']}", ""]
    if exp.get("comparisons"):
        out += ["## Comparisons", "", "The same seeds on both sides; objectives at the deadline.", ""]
        for part in dict.fromkeys(c["part"] for c in exp["comparisons"]):
            out += [f"### {part}", "", "| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |",
                    "| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |"]
            for c in (c for c in exp["comparisons"] if c["part"] == part):
                (_, before), (_, after), civ = arms[c["against"]], arms[c["arm"]], c["civ"]
                r = compared(before, after, civ)
                medians = [statistics.median(g["end"][civ] for g in side.values()) for side in (before, after)]
                was, now = fate(before, civ), fate(after, civ)
                out.append(f"| {c['arm']} | {c['against']} | {named(exp, arms[c['arm']][0], civ)} | {r['n']} | {number(medians[0])} to {number(medians[1])} | {r['mean']:+.1f} | "
                           f"{r['interval'][0]:+.1f} to {r['interval'][1]:+.1f} | {r['better']}, {r['worse']} | {chance(r['p'])} | {now}{f' (before: {was})' if was else ''} |")
            out.append("")
    if arms and exp.get("standings", True):
        out += ["## Arms", "", "| Arm | Line-up | Sheet | Seeds | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |", "| --- | --- | --- | --- | --- | ---: | ---: | --- | --- |"]
        for arm, games in arms.values():
            for civ in arm["civs"]:
                end = [g["end"][civ] for g in games.values()]
                start = statistics.median(g["start"][civ] for g in games.values())
                out.append(f"| {arm['name']} | `{arm['lineup']}` | {'`' + arm['sheet'] + '`' if arm.get('sheet') else ''} | {arm['seeds']} | {named(exp, arm, civ)} | {number(start)} | "
                           f"{number(statistics.median(end))} | {number(min(end))} to {number(max(end))} | {fate(games, civ)} |")
        out.append("")
    out += exp.get("notes", [])
    return "\n".join(out).rstrip() + "\n", sum(len(g) for _, g in arms.values())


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


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=["tables", "check", "plan", "run"])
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
    if args.name not in experiments():
        raise SystemExit("which experiment? " + ", ".join(experiments()))
    if args.what == "plan":
        for arm in experiments()[args.name].get("arms", []):
            print(" ".join(f'"{w}"' if " " in w else w for w in commands(experiments()[args.name], arm, args.engine or "ENGINE", None)))
    else:
        run(args.name, args.engine or sys.exit("where is the engine's checkout?"))


if __name__ == "__main__":
    main()
