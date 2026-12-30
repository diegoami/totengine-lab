#!/usr/bin/env python3
"""Publish baseline batch verdicts and the cross-batch status from the arena rows."""
import argparse
import json
from pathlib import Path
import statistics
import subprocess
import sys

from one_seat import ROOT, raw_path, seeds_of


def read(path):
    return json.loads(path.read_text())


def batch_logs(batch, specification):
    planned = seeds_of(specification["seeds"])
    return [
        (scenario, int(civ), name, planned, raw_path(batch, scenario, int(civ)))
        for scenario in specification["batch"]
        for civ, name in sorted(scenario["civs"].items(), key=lambda item: int(item[0]))
    ]


def verdict(scenario, civ, game):
    result = game["verdict"][civ]
    if result is not None or not game.get("event"):
        return result
    # The arena's terminal flag also covers ordinary conquest. Require an early ending with multiple
    # civilizations still holding cities before interpreting it as an authored event.
    if sum(count > 0 for count in game["end_cities"][1:]) < 2:
        return None
    if game["rounds"] >= scenario["limit"] - scenario["turn"] - 1:
        return None
    if scenario.get("event_rule") == "protagonist-loss":
        return 4 if civ == scenario["protagonist"] else 0
    if scenario.get("event_rule") == "protagonist-win":
        return 0 if civ == scenario["protagonist"] else 4
    if scenario.get("event_rule") == "hannibal" and game.get("owners") == [1]:
        return 4 if civ == 6 else 0
    if scenario.get("event_rule") == "napoleon":
        rank = 0 if game["end"][6] >= 11 else 4
        return rank if civ == 6 else 4 - rank
    return None


def counts(batch, specification):
    observed = []
    for scenario, civ, name, planned, path in batch_logs(batch, specification):
        games = {}
        if path.is_file():
            for line in path.read_text().splitlines():
                game = json.loads(line)
                seed = game["seed"]
                if seed not in planned or seed in games:
                    raise ValueError(f"{path}: unexpected or repeated seed {seed}")
                if game["lineup"] != f"original-units-1,{civ}=builtin-2":
                    raise ValueError(f"{path}: unexpected line-up for seed {seed}")
                games[seed] = game
        rows = [(seed, game) for seed, game in sorted(games.items()) if not game.get("gaps", 0)]
        scored = [(seed, verdict(scenario, civ, game)) for seed, game in rows]
        scored = [(seed, rank) for seed, rank in scored if rank is not None]
        good = {seed for seed, rank in scored}
        points = [game["end"][civ] for seed, game in rows if seed in good]
        winners = [seed for seed, rank in scored if rank <= 1]
        observed.append({
            "scenario": scenario["name"], "civ": civ, "name": name,
            "protagonist": scenario["protagonist"], "file": scenario["file"],
            "played": len(games), "planned": len(planned), "seed_range": specification["seeds"],
            "won": len(winners), "decisive": sum(rank == 0 for _, rank in scored),
            "marginal": sum(rank == 1 for _, rank in scored),
            "stalemate": sum(rank == 2 for _, rank in scored),
            "lost": sum(rank >= 3 for _, rank in scored),
            "unscored": len(rows) - len(scored), "faulty": len(games) - len(rows),
            "missing": sorted(set(planned) - games.keys()),
            "mean_objectives": statistics.fmean(points) if points else None,
            "seeds_won": winners,
            "raw": path.relative_to(ROOT).as_posix() if path.is_file() else None,
        })
    return observed


def fate(row):
    if row["won"]:
        return "wins"
    if row["played"] == row["planned"] and not row["faulty"] and not row["unscored"]:
        return "zero"
    return "unclassified"


def seat_rule(row):
    return "Protagonist’s opponent" if row["protagonist"] not in (None, 0, row["civ"]) else "Own objectives"


def seat_link(row, batch=None):
    if row["raw"] is None:
        return row["name"]
    path = row["raw"].removeprefix(f"results/{batch}/") if batch else row["raw"]
    return f"[{row['name']}]({path})"


def finish(batch):
    source = ROOT / "experiments" / f"{batch}.json"
    spec = read(source)
    rows = counts(batch, spec)
    winners = [r for r in rows if fate(r) == "wins"]
    zero = sum(fate(r) == "zero" for r in rows)
    other = len(rows)-len(winners)-zero
    expected = sum(r["planned"] for r in rows)
    actual = sum(r["played"] for r in rows)
    by_scenario = len({r["scenario"] for r in winners})
    spec["games"] = str(actual)
    spec["answer"] = (
        f"{actual} of {expected} scheduled games produced arena rows. "
        f"{len(winners)} seats won at least once across {by_scenario} scenarios. "
        f"{zero} seats won 0/12 in scored games. {other} seats remain unclassified."
    )
    spec["short"] = f"{len(winners)} winning seats, {zero} scored 0/12, {other} unclassified."
    source.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n")
    subprocess.run([sys.executable, str(ROOT/"tools/one_seat.py"), batch, "--seeds", spec["seeds"], "--summary-only"], check=True)
    directory = ROOT/"results"/batch
    (directory/"baseline.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n")
    lines = [
        f"# {spec['title']}", "", f"Engine {spec['engine_short']}. {spec['answer']}", "",
        f"[Registration](../../experiments/{batch}.json) · [Seat counts](baseline.json)", "",
        "An opponent victory reverses the protagonist’s defeat. A stalemate remains a stalemate. "
        "Only scored runs contribute to mean objectives. In a scored author event, the objective tally is the ending tally.", "",
        "| Scenario | Seat and raw runs | Verdict basis | Rows | Seeds | Wins | Decisive | Marginal | Stalemate | Lost | Unscored | Faulty | Missing | Mean objectives | Winning seeds |",
        "| --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in rows:
        mean = f"{row['mean_objectives']:.1f}" if row["mean_objectives"] is not None else "—"
        seeds = ", ".join(map(str,row["seeds_won"])) or "—"
        lines.append(
            f"| {row['scenario']} | {seat_link(row,batch)} | {seat_rule(row)} | {row['played']} | {row['seed_range']} | "
            f"{row['won']} | {row['decisive']} | {row['marginal']} | {row['stalemate']} | {row['lost']} | {row['unscored']} | "
            f"{row['faulty']} | {len(row['missing'])} | {mean} | {seeds} |"
        )
    notes = [(s["name"],s["notes"]) for s in spec["batch"] if s.get("notes")]
    if notes:
        lines += ["", "## Variant and event notes", "", *[f"- **{title}**. {note}" for title,note in notes]]
    (directory/"README.md").write_text("\n".join(lines)+"\n")


def update_status():
    batches = []
    all_rows = []
    for file in sorted((ROOT/"experiments").glob("*-one-seat-wins-*.json")):
        spec = read(file)
        if "engine_commit" not in spec:
            continue
        batch = file.stem
        result = ROOT/"results"/batch/"baseline.json"
        if result.is_file():
            rows = read(result)
            all_rows.extend((batch,row) for row in rows)
        else:
            rows = []
        batches.append((batch,spec,rows))
    if not batches:
        raise ValueError("No frozen baseline batches")
    commit = batches[0][1]["engine_commit"]
    if any(spec["engine_commit"] != commit for _,spec,_ in batches):
        raise ValueError("Mixed engine commits in the remaining-start investigation")
    planned = sum(sum(len(s["civs"])*len(seeds_of(spec["seeds"])) for s in spec["batch"])
                  for _,spec,_ in batches)
    scenarios = sum(len(spec["batch"]) for _,spec,_ in batches)
    actual = sum(row["played"] for _,row in all_rows)
    checked = {(batch,row["scenario"]) for batch,row in all_rows if row["played"]}
    winners = [(batch,row) for batch,row in all_rows if fate(row)=="wins"]
    covered = {(batch,row["scenario"]) for batch,row in winners}
    zeros = [(batch,row) for batch,row in all_rows if fate(row)=="zero"]
    unclassified = [(batch,row) for batch,row in all_rows if fate(row)=="unclassified"]
    complete = sum(bool(rows) for _,_,rows in batches)
    all_loss_scenarios = {
        row["scenario"] for _,row in zeros
        if all(fate(other) == "zero" for _,other in all_rows if other["scenario"] == row["scenario"])
    }
    ages = {
        (batch,s["name"]): s["age"]
        for batch,spec,_ in batches
        for s in spec["batch"]
    }
    own_winners = {(batch,row["scenario"]) for batch,row in winners if seat_rule(row) == "Own objectives"}
    lines = [
        "# Remaining scenario baseline", "",
        f"Frozen ToTEngine commit `{commit}`. Seeds 1–12, one `builtin-2` seat and `original-units-1` everywhere else.", "",
        f"**Progress.** {complete}/{len(batches)} batches reported, {actual:,}/{planned:,} scheduled arena rows, "
        f"{len(checked)}/{scenarios} starts with a baseline game. {len(covered)} starts have a winning baseline seat. "
        f"{len(zeros)} seats went 0/12, and {len(unclassified)} reported seats have no win with at least one missing, faulty, or unscored game.", "",
        "The original 13 starts are covered by experiments 01–04. The [preflight exclusions](BASELINE-EXCLUSIONS.md) give the reasons for starts outside this run.", "",
        "## Batches", "", "| Batch | Starts | Games | Status |", "| --- | ---: | ---: | --- |",
    ]
    for batch,spec,rows in batches:
        progress = sum(r["played"] for r in rows)
        label = "Reported" if rows else "Registered"
        lines.append(f"| [{spec['title']}](results/{batch}/README.md) | {len(spec['batch'])} | {progress} | {label} |")
    lines += ["", "## Results by age", "",
              "| Age | Registered starts | Reported starts | Starts with wins | Starts with own-objective wins | Scored 0/12 seats |",
              "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for age in dict.fromkeys(ages.values()):
        starts = {key for key, period in ages.items() if period == age}
        zero_count = sum((batch,row["scenario"]) in starts for batch,row in zeros)
        lines.append(f"| {age} | {len(starts)} | {len(starts & checked)} | {len(starts & covered)} | "
                     f"{len(starts & own_winners)} | {zero_count} |")
    lines += ["", "## Wins", ""]
    for batch,row in winners:
        seed = row["seeds_won"][0]
        lines.append(f"- **{row['scenario']}**, {seat_link(row)}. {row['won']}/{row['planned']}, seed {seed}; {seat_rule(row).lower()}.")
    if not winners:
        lines.append("No winning seats reported yet.")
    lines += ["", "## Scored 0/12", ""]
    for title in sorted(all_loss_scenarios):
        lines.append(f"- **{title}**. All its tested seats went 0/12.")
    if all_loss_scenarios:
        lines.append("")
    for batch,row in sorted(zeros,key=lambda item:(seat_rule(item[1]) != "Own objectives",item[1]["scenario"],item[1]["civ"])):
        lines.append(f"- **{row['scenario']}**, {seat_link(row)}. 0/12; {seat_rule(row).lower()}.")
    if not zeros:
        lines.append("No scored 0/12 seats reported yet.")
    lines += ["", "## Unclassified seats from reported batches", ""]
    for batch,row in unclassified:
        lines.append(f"- **{row['scenario']}**, {seat_link(row)}. {row['faulty']} faulty, {row['unscored']} unscored, {len(row['missing'])} missing.")
    if not unclassified:
        lines.append("None reported yet.")
    (ROOT/"BASELINE.md").write_text("\n".join(lines)+"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--finish")
    batch = parser.parse_args().finish
    if batch:
        finish(batch)
    update_status()


if __name__ == "__main__":
    main()
