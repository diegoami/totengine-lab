#!/usr/bin/env python3
"""Play one-seat experiments: builtin-2 in one seat, original-units-1 in every other seat.

    python3 tools/one_seat.py EXP [--engine DIR] [--seeds 1-12] [--workers 8] [--jobs-per-arm 4] [--force]

EXP is the name of experiments/EXP.json, whose "batch" lists scenario, age, file and civs.
Raw games go to results/EXP/<scenario-slug>/civ<N>.jsonl; results/EXP/README.md and summary.json are made from them.
"""
import argparse
import json
import os
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGES = ["Ancient", "Medieval", "Renaissance and discovery", "18th century and Napoleonic", "Industrial", "World wars", "Modern", "Fantasy and other"]


def seeds_of(text):
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out.extend(range(int(a), int(b or a) + 1))
    return out


def slug(name):
    keep = "".join(c.lower() if c.isalnum() else "-" for c in name)
    while "--" in keep:
        keep = keep.replace("--", "-")
    return keep.strip("-")


def raw_path(exp, scenario, civ):
    return ROOT / "results" / exp / slug(scenario["name"]) / f"civ{civ}.jsonl"


def complete(path, n):
    if not path.is_file():
        return False
    return sum(1 for l in path.read_text().splitlines() if l.strip()) == n


def checkpoint_arm(path, words, expected, lineup, env):
    """Keep each completed seed even if a later seed in the arm fails."""
    rows = {}
    if path.exists():
        for line in path.read_text().splitlines():
            game = json.loads(line)
            seed = game["seed"]
            if seed not in expected or seed in rows or game["lineup"] != lineup:
                raise RuntimeError(f"{path}: existing rows do not match the arm")
            rows[seed] = line
    missing = sorted(set(expected) - rows.keys())
    if not missing:
        return
    words[3] = ",".join(map(str, missing))
    checkpoint = path.with_suffix(".tmp")
    with tempfile.TemporaryFile(mode="w+t", encoding="utf-8") as stderr:
        with subprocess.Popen(words, stdout=subprocess.PIPE, stderr=stderr, text=True, env=env) as proc:
            try:
                for line in proc.stdout:
                    game = json.loads(line)
                    seed = game["seed"]
                    if seed not in missing or seed in rows or game["lineup"] != lineup:
                        raise RuntimeError(f"{path}: unexpected row from arena")
                    rows[seed] = line.rstrip("\n")
                    checkpoint.write_text("".join(rows[seed] + "\n" for seed in sorted(rows)))
                    checkpoint.replace(path)
            except BaseException:
                proc.kill()
                raise
            if proc.wait():
                stderr.seek(0)
                raise RuntimeError(f"{path}: {stderr.read().strip()[-500:]}")
    if len(rows) != len(expected):
        raise RuntimeError(f"{path}: arena omitted seeds")


def run_arm(job):
    exp, scenario, civ, seeds, args = job
    path = raw_path(exp, scenario, civ)
    n = len(seeds_of(seeds))
    if complete(path, n) and not args.force and not args.checkpoint_seeds:
        return (scenario["name"], civ, "kept")
    path.parent.mkdir(parents=True, exist_ok=True)
    home = Path(os.environ.get("CIVTOT_HOME", ""))
    scenario_path = Path((scenario.get("files") or {}).get(str(civ), scenario["file"]))
    if not scenario_path.is_absolute():
        scenario_path = home / scenario_path
    engine = Path(args.engine or os.environ.get("TOTENGINE_DIR") or ROOT.parent / "totengine")
    arena = engine / "target" / "release" / "examples" / "arena"
    lineup = f"original-units-1,{civ}=builtin-2"
    words = [str(arena), str(scenario_path), lineup, seeds, str(args.jobs_per_arm)]
    env = dict(os.environ)
    if args.checkpoint_seeds and not args.force:
        kept = complete(path, n)
        checkpoint_arm(path, words, seeds_of(seeds), lineup, env)
        return (scenario["name"], civ, "kept" if kept else "played")
    r = subprocess.run(words, capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"{scenario['name']} civ {civ}: {r.stderr.strip()[-500:]}")
    path.write_text(r.stdout)
    return (scenario["name"], civ, "played")


def load(path):
    games = {}
    for line in path.read_text().splitlines():
        if line.strip():
            g = json.loads(line)
            games[g["seed"]] = g
    return dict(sorted(games.items()))


def summarize(exp_name, exp, seeds):
    summary = {"experiment": exp_name, "title": exp["title"], "question": exp["question"], "engine": exp["engine_short"], "seeds": seeds, "scenarios": []}
    lines = [f"# {exp['title']}", "", "*Made by `tools/one_seat.py` from the raw games in this folder.*", "",
             f"**Question.** {exp['question']}", "", f"**Answer.** {exp['answer']}", "",
             f"**What counts as success.** {exp['success']}", "", f"**Limits.** {exp['limits']}", "",
             f"**Engine.** {exp['engine']}", "", "## Can win by scenario", "",
             "A win is decisive or marginal victory. Where a scenario has a protagonist, others win when the protagonist fails its own thresholds; the detailed table keeps that verdict. `none` means a game ended without a verdict for that civ.", ""]
    for scenario in exp["batch"]:
        entry = {"name": scenario["name"], "age": scenario["age"], "file": scenario["file"], "civs": []}
        for civ_s, name in sorted(scenario["civs"].items(), key=lambda kv: int(kv[0])):
            civ = int(civ_s)
            path = raw_path(exp_name, scenario, civ)
            if not path.is_file():
                continue
            games = load(path)
            rows = []
            for seed, g in games.items():
                v = g["verdict"][civ] if civ < len(g["verdict"]) else None
                rows.append((seed, g, v))
            protagonist = next((g["protagonist"] for _, g, _ in rows if g.get("protagonist")), 0)
            good = [(s, g, v) for s, g, v in rows if g.get("gaps", 0) == 0]
            wins = [(s, g, v) for s, g, v in good if v is not None and v < 2]
            dec = sum(v == 0 for _, _, v in wins)
            mar = sum(v == 1 for _, _, v in wins)
            stale = sum(v == 2 for _, _, v in good)
            lost = sum(v is not None and v > 2 for _, _, v in good)
            none = sum(v is None for _, _, v in good)
            faulty = len(rows) - len(good)
            points = [g["end"][civ] for _, g, _ in good]
            mean = statistics.fmean(points) if points else 0
            entry["civs"].append({"civ": civ, "name": name, "protagonist": protagonist == civ or protagonist == 0, "seeds": len(games),
                                  "won": len(wins), "decisive": dec, "marginal": mar, "stalemate": stale, "lost": lost,
                                  "no_verdict": none, "faulty": faulty, "mean_points": mean, "seeds_won": [s for s, _, _ in wins]})
        summary["scenarios"].append(entry)
        winners = [f"{c['name']} ({c['won']}/{c['seeds']})" for c in entry["civs"] if c["won"]]
        lines.append(f"- **{scenario['name']}** — {', '.join(winners) if winners else 'no civ won'}")
    lines += ["", "## Detail", "",
              "| Scenario | Age | Civ | Own objectives? | Seats | Won | Decisive | Marginal | Stalemate | Lost | No verdict | Faulty | Mean points | Seeds won |",
              "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    for scenario, entry in zip(exp["batch"], summary["scenarios"]):
        for c in entry["civs"]:
            seeds_won = ", ".join(str(s) for s in c["seeds_won"][:12]) or "-"
            lines.append(f"| {scenario['name']} | {scenario['age']} | {c['name']} | {'yes' if c['protagonist'] else 'no (opponent)'} | {c['seeds']} | {c['won']} | {c['decisive']} | {c['marginal']} | {c['stalemate']} | {c['lost']} | {c['no_verdict']} | {c['faulty']} | {c['mean_points']:.1f} | {seeds_won} |")
    outdir = ROOT / "results" / exp_name
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "README.md").write_text("\n".join(lines).rstrip() + "\n")
    (outdir / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    return summary


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("experiment")
    p.add_argument("--engine")
    p.add_argument("--seeds", default="1-12")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--jobs-per-arm", type=int, default=4)
    p.add_argument("--force", action="store_true")
    p.add_argument("--summary-only", action="store_true")
    args = p.parse_args()
    exp_path = ROOT / "experiments" / f"{args.experiment}.json"
    exp = json.loads(exp_path.read_text())
    args.checkpoint_seeds = bool(exp.get("engine_commit"))
    if not args.summary_only:
        jobs = [(args.experiment, scenario, civ, args.seeds, args) for scenario in exp["batch"] for civ in scenario["civs"]]
        with ThreadPoolExecutor(args.workers) as pool:
            for name, civ, what in pool.map(run_arm, jobs):
                print(f"{what}: {name} civ {civ}", flush=True)
    summary = summarize(args.experiment, exp, args.seeds)
    wins = [(s["name"], c["name"], c["won"], c["seeds"]) for s in summary["scenarios"] for c in s["civs"] if c["won"]]
    print(f"done: {len(wins)} winning civ/scenarios")
    for name, civ, won, of in wins:
        print(f"  {name}: {civ} {won}/{of}")


if __name__ == "__main__":
    main()
