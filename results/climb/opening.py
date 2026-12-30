"""Reproduce the Warlord opening comparison. Run with tools/player at 02e64d96 on PYTHONPATH."""
from pathlib import Path
import json
from alexander_convoy import PLAYER, SCENARIO, CIV
from alexander_coast import schedule


def opening(seed, dest):
    p = PLAYER(SCENARIO, CIV, seed, difficulty=1)
    try:
        # Same initialization as Convoy.play and Coast.play, stop before T11.
        p.last, p.sailing, p.jobs = set(), {}, {}
        p.plan_turns, p.cast = schedule(), {}
        p.began = dict(substitutions=0, missing=0, refused=0)
        while not p.over and p.state["turn"] < 11:
            p.turn()
            if not p.over:
                p.end_turn()
        (dest / f"warlord-{seed}.orders").write_text(json.dumps(p.recorded()))
    finally:
        p.close()


if __name__ == "__main__":
    dest = Path("matched")
    dest.mkdir(exist_ok=True)
    for seed in range(31501, 31517):
        opening(seed, dest)
