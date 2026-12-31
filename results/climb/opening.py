"""Reproduce the Warlord opening comparison. Run with tools/player at 02e64d96 on PYTHONPATH."""
from pathlib import Path
import json
from alexander_convoy import PLAYER, SCENARIO, CIV
from alexander_coast import schedule


def opening(seed, dest, retain=False, gun=False, walls=False):
    p = PLAYER(SCENARIO, CIV, seed, difficulty=2 if retain or gun or walls else 1)
    try:
        # Same initialization as Convoy.play and Coast.play, stop before T11.
        p.last, p.sailing, p.jobs = set(), {}, {}
        p.plan_turns, p.cast = schedule(), {}
        if retain:
            opening = p.plan_turns[0]
            kept = [a for a in opening if not (a[0] == "goto" and a[1]["unit"] == 53)]
            assert len(kept) == len(opening)-1
            p.plan_turns[0] = kept
        if gun:
            for turn in p.plan_turns[:6]:
                turn[:] = [a for a in turn if a[1].get("unit") != 52]
        p.began = dict(substitutions=0, missing=0, refused=0)
        while not p.over and p.state["turn"] < 11:
            p.turn()
            if walls and p.state["turn"] == 5 and p.city_at((2, 14)):
                p.act("build", city=24, improvement=8)
                p.act("buy", city=24)
            if not p.over:
                p.end_turn()
        arm = "walls" if walls else "gun" if gun else "retain" if retain else "warlord"
        (dest / f"{arm}-{seed}.orders").write_text(json.dumps(p.recorded()))
    finally:
        p.close()


if __name__ == "__main__":
    dest = Path("matched")
    dest.mkdir(exist_ok=True)
    for seed in range(31501, 31517):
        opening(seed, dest)
        opening(seed, dest, True)
        opening(seed, dest, gun=True)
        opening(seed, dest, walls=True)
