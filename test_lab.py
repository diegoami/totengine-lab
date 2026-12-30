import os
from pathlib import Path
import sys
import tempfile
import unittest

import lab
from tools import one_seat


def game(seed, points, verdict=4, protagonist=0):
    return {"seed": seed, "end": [0, points] + [0] * 6, "verdict": [4, verdict] + [4] * 6, "protagonist": protagonist, "end_cities": [1] * 8}


class LabTests(unittest.TestCase):
    def test_seeds(self):
        self.assertEqual(lab.seeds_of("1-3,7"), [1, 2, 3, 7])

    def test_the_exact_test_counts_the_ways(self):
        # All four pairs one way: two of sixteen ways are as far from 0.
        self.assertEqual(lab.flips([1, 2, 3, 4]), 2 / 16)
        self.assertEqual(lab.flips([1, -1]), 1.0)

    def test_a_comparison_takes_the_seeds_both_have(self):
        before = {s: game(s, 5) for s in (1, 2, 3)}
        after = {s: game(s, 5 + s) for s in (2, 3, 4)}
        r = lab.compared(before, after, 1)
        self.assertEqual((r["n"], r["mean"], r["better"], r["worse"]), (2, 2.5, 2, 0))

    def test_fate_is_the_civs_own_or_nothing(self):
        games = {s: game(s, 5, v) for s, v in enumerate((0, 1, 2, 3, 4))}
        self.assertEqual(lab.fate(games, 1), "2, 1, 2")
        self.assertEqual(lab.fate({1: game(1, 5, 0, protagonist=3)}, 1), "")

    def test_the_seat_says_who_plays_whom(self):
        self.assertEqual(lab.seat("builtin-1,3=original-units-1", 3), ("original-units-1", "builtin-1", {}))
        self.assertEqual(lab.seat("builtin-1,3=original-units-1", 2), ("builtin-1", "builtin-1", {3: "original-units-1"}))

    def test_a_game_that_ended_early(self):
        early = {**game(1, 5), "verdict": [None] * 8}
        self.assertEqual([lab.rank({**early, "end_cities": [0, 3] + [0] * 6}, c) for c in (1, 2)], [0, 4])
        self.assertEqual(lab.rank({**early, "end_cities": [0] * 8}, 1), 4)
        self.assertIsNone(lab.rank(early, 1))

    def test_likeliest_and_closest(self):
        def arm(name, lineup):
            return {"name": name, "lineup": lineup, "scenario": "A Tale", "age": "Modern", "names": {"1": "Ones", "2": "Twos"}, "file": "a.scn", "commit": "c" * 40, "games": name}
        kept = {"all": {s: game(s, 9, 1 if s < 4 else 4, protagonist=1) for s in range(1, 25)}, "alone": {s: game(s, 20 + s, 1 - (s == 7), protagonist=1) for s in range(1, 25)},
                "own": {s: game(s, s, 4, protagonist=1) for s in range(1, 25)}}
        was, lab.games_of = lab.games_of, lambda name, a: kept[a["name"]]
        try:
            rows, none = lab.victories({"x": {"arms": [arm("all", "original-units-1"), arm("alone", "builtin-1,1=original-units-1")]}})
            self.assertEqual([(kind, r["seed"], r["won"], r["rank"]) for _, kind, r in rows], [("likeliest", 7, 24, 0), ("closest", 1, 3, 1)])
            self.assertEqual(none, [])
            rows, none = lab.victories({"x": {"arms": [arm("own", "builtin-1")]}})
            self.assertEqual((rows, none[0][1]["seed"]), ([], 24))
        finally:
            lab.games_of = was

    def test_a_player_programs_games(self):
        def line(seed, won):
            return {"seed": seed, "won": won, "verdict": "Decisive Victory" if won else "Marginal Defeat", "deciding": 0 if won else 6}
        kept = {"p": {1: line(1, True), 2: line(2, False)}, "i": {1: line(1, False), 2: line(2, False)}}
        part = lambda name: {"play": "now", "name": name, "seeds": "1-2", "games": name}
        exp = {"player": {"judged": [part("p")], "idle": [part("i")], "show": 1, "side": "Ones", "deciding": "Twos", "better": "fewer", "against": "somebody", "age": "Modern", "scenario": "A Tale",
                          "strategy": "strategies/a.md", "strategy_name": "First", "application": "ToTEngine", "commit": "c" * 40, "command": "again", "current": "now"}}
        was, lab.load = lab.load, lambda path: kept[path.name]
        try:
            lines, total = lab.program("x", exp)
            self.assertEqual(total, 4)
            self.assertIn("| p | now | 1-2 | 2 | 1 | 1 | 0 | 1 | 3 | 0 to 6 | 2 |", lines)
            row = next(l for l in lab.programs({"x": exp}) if "A Tale" in l)
            self.assertIn("| [First](strategies/a.md) | ToTEngine | somebody | now: 1 of 2 (seeds 1-2) |  | 0 of 2 | decisive victory | 1 |", row)
        finally:
            lab.load = was

    def test_groups_without_common_seeds(self):
        low, high = ({s: game(s, v) for s, v in enumerate(range(n, n + 12))} for n in (0, 20))
        self.assertLess(lab.apart(low, high, 1)["p"], 0.001)
        self.assertEqual(lab.apart(low, high, 1)["mean"], 20)
        self.assertGreater(lab.apart(low, low, 1)["p"], 0.9)
        # All twenty ways of dealing six games out, two of them as far apart as 1, 2, 3 against 4, 5, 6.
        self.assertEqual(lab.splits([1, 2, 3], [4, 5, 6]), 2 / 20)
        self.assertEqual(lab.splits([1], [2, 5]), 2 / 3)

    def test_every_page_is_what_the_games_give(self):
        for path, text in lab.pages().items():
            self.assertEqual(path.read_text(), text, path)

    def test_baseline_resume_keeps_a_seed_completed_before_failure(self):
        lineup = "original-units-1,1=builtin-2"
        emit = "import json, sys; print(json.dumps({'seed': int(sys.argv[1]), 'lineup': sys.argv[2]}))"
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "civ1.jsonl"
            env = dict(os.environ)
            fail = [sys.executable, "-c", emit.replace("int(sys.argv[1])", "1") + "; sys.exit(1)", "ignored", lineup]
            with self.assertRaises(RuntimeError):
                one_seat.checkpoint_arm(out, fail, [1, 2], lineup, env)
            self.assertEqual(list(one_seat.load(out)), [1])
            resume = [sys.executable, "-c", emit, "ignored", lineup]
            one_seat.checkpoint_arm(out, resume, [1, 2], lineup, env)
            self.assertEqual(list(one_seat.load(out)), [1, 2])

    def test_nothing_but_numbers_in_the_raw_games(self):
        known = {"lineup", "seed", "protagonist", "rounds", "deadline", "start", "start_cities", "end", "end_cities", "verdict", "last_living", "way", "gaps", "seconds"}
        openciv2 = known - {"last_living", "way"} | {"application", "commit", "ai", "scenario", "names", "limits", "difficulty", "rules_left_out"}
        player = {"seed", "verdict", "won", "own", "deciding", "total", "turn", "reason", "board", "seconds"}
        with_cities = player | {"cities"}
        levels = {"difficulty", "barbarian_level"}
        babylon = with_cities | levels | {"parts"}
        for path in (lab.ROOT / "results").rglob("*.jsonl"):
            for g in lab.load(path).values():
                arena_with_event = known | {"owners", "event"}
                self.assertIn(set(g), (known, arena_with_event, player, with_cities, openciv2,
                                       known | levels, with_cities | levels, babylon), path)
                if levels <= set(g):
                    for field, limit in (("difficulty", 6), ("barbarian_level", 4)):
                        self.assertIs(type(g[field]), int, path)
                        self.assertIn(g[field], range(limit), path)
                if set(g) == babylon:
                    parts = g["parts"]
                    fields = {"towns", "peak", "first", "sent", "samples"}
                    if path.parent.name == "campaign-tools-dev":
                        fields.add("column")
                        for turn, event, unit, stage in parts["column"]:
                            self.assertIn(event, {"assigned", "in_radius", "released", "departed",
                                                  "stalled", "left_roster"}, path)
                            for number in (turn, unit, stage):
                                self.assertIs(type(number), int, path)
                                self.assertGreaterEqual(number, 0, path)
                    self.assertEqual(set(parts), fields, path)
                    for field in ("towns", "peak"):
                        self.assertIs(type(parts[field]), int, path)
                    for field in ("first", "sent"):
                        for location, value in parts[field].items():
                            self.assertRegex(location, r"^\(\d+, \d+\)$", path)
                            self.assertIs(type(value), int, path)
                    for sample in parts["samples"]:
                        self.assertEqual(len(sample), 4, path)
                        self.assertTrue(all(type(value) is int for value in sample), path)
                if set(g) == arena_with_event:
                    self.assertIs(type(g["event"]), bool, path)
                    self.assertIsInstance(g["owners"], list, path)
                    self.assertTrue(all(type(owner) is int for owner in g["owners"]), path)


if __name__ == "__main__":
    unittest.main()
