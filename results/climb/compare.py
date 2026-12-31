"""Measure T6 walls and T10 trade-offs from the matched records. Stock seat only."""
import json
from pathlib import Path
from statistics import median
from seat import replay


def measure(path):
    row = {}

    def observe(seat, order, result):
        if seat.over:
            return
        t = seat.state["turn"]
        if t not in (6, 10) or str(t) in row:
            return
        towns = {c["name"]: c for c in seat.state["cities"]}
        walls = any(i["id"] == 8 for i in towns.get("Thebes", {}).get("improvements", []))
        row[str(t)] = dict(cities=sorted(towns), gold=seat.state["civ"]["gold"], walls=walls)

    p = replay(path, show=observe)
    try:
        row.update(seed=p.start["seed"], difficulty=p.hello["difficulty"])
        assert "6" in row and "10" in row
        return row
    finally:
        p.close()


def summary(rows):
    assert sorted(x["seed"] for x in rows) == list(range(31501, 31517))
    holdings = [set(x["10"]["cities"]) for x in rows]
    home = {"Pella", "Athens", "Thebes"}
    coast = home | {"Sardis", "Ephesus"}
    return dict(walls_t6=sum(r["6"]["walls"] for r in rows),
                home=sum(home <= h for h in holdings), five=sum(coast <= h for h in holdings),
                cities={c: sum(c in h for h in holdings) for c in sorted(coast | {"Miletus"})},
                median_gold=median(x["10"]["gold"] for x in rows))


if __name__ == "__main__":
    results = {}
    for arm in ("warlord", "prince", "retain", "gun", "walls"):
        pattern = "games/alexander_convoy-{}.orders" if arm == "prince" else "matched/" + arm + "-{}.orders"
        rows = [measure(Path(pattern.format(n))) for n in range(31501, 31517)]
        results[arm] = dict(totals=summary(rows), samples=rows)
        print(arm, summary(rows), flush=True)
        Path("comparison.json").write_text(json.dumps(results, indent=1) + "\n")
