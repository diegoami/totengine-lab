"""Fresh opening comparison. Run with tools/player at 02e64d96 on PYTHONPATH."""
from concurrent.futures import ProcessPoolExecutor
import json
from math import comb
from pathlib import Path
from alexander_convoy import PLAYER, SCENARIO, CIV
from alexander_coast import schedule

HOME = {"Pella", "Athens", "Thebes", "Miletus", "Ephesus"}


def sample(p):
    towns = {c["name"]: c for c in p.cities}
    return dict(cities=sorted(towns), gold=p.state["civ"]["gold"],
                walls=any(i["id"] == 8 for i in towns.get("Thebes", {}).get("improvements", [])))


def play(job):
    seed, walls = job
    delay = walls == "delay"
    finance = walls == "finance"
    arm = "finance" if finance else "delay" if delay else "walls" if walls else "baseline"
    out = dict(seed=seed, arm=arm, held=False)
    p = None
    try:
        p = PLAYER(SCENARIO, CIV, seed, difficulty=2)
        p.last, p.sailing, p.jobs = set(), {}, {}
        p.plan_turns, p.cast = schedule(), {}
        p.began = dict(substitutions=0, missing=0, refused=0)
        sales = {}
        while not p.over:
            t = p.state["turn"]
            if t in (6, 7, 10, 30):
                out[str(t)] = sample(p)
            if t >= 30:
                break
            p.turn()
            if walls and t == 5 and p.city_at((2, 14)):
                p.act("build", city=24, improvement=8)
            if walls and t == (6 if delay else 5) and p.city_at((2, 14)):
                before = p.state["civ"]["gold"]
                purchase = p.act("buy", city=24)
                out["paid"] = before - p.state["civ"]["gold"] if purchase.get("ok") else None
            if finance and 6 <= t <= 10:
                for pos in [(2, 14), (12, 20), (2, 4), (13, 23)]:
                    c = p.city_at(pos)
                    if c and c["name"] not in sales and any(i["id"] == 5 for i in c["improvements"]):
                        old_gold = p.state["civ"]["gold"]
                        if p.act("sell", city=c["index"], improvement=5).get("ok"):
                            sales[c["name"]] = p.state["civ"]["gold"] - old_gold
                out["sales"] = sales
            if not p.over:
                p.end_turn()
        Path(f"hold/{arm}-{seed}.orders").write_text(json.dumps(p.recorded()))
        out["held"] = HOME <= set(out.get("30", {}).get("cities", []))
    except Exception as e:
        out["error"] = str(e)
    finally:
        if p:
            p.close()
    return out


def evaluate(rows):
    by_key = {(r["seed"], r["arm"]): r["held"] for r in rows}
    pairs = [(by_key.get((s, "baseline"), False), by_key.get((s, "walls"), False))
             for s in range(31601, 31625)]
    better, worse = pairs.count((False, True)), pairs.count((True, False))
    n = better+worse
    p = min(1, 2 * sum(comb(n, k) for k in range(min(better, worse)+1)) / 2**n)
    return dict(baseline=sum(a for a, _ in pairs), walls=sum(b for _, b in pairs),
                better=better, worse=worse, p=p)


if __name__ == "__main__":
    Path("hold").mkdir(exist_ok=True)
    jobs = [(s, w) for s in range(31601, 31625) for w in (False, True)]
    with ProcessPoolExecutor(3) as pool:
        rows = list(pool.map(play, jobs))
    Path("hold.json").write_text(json.dumps(dict(result=evaluate(rows), rows=rows), indent=1)+"\n")
    print(evaluate(rows))
