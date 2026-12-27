import unittest

import lab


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

    def test_every_page_is_what_the_games_give(self):
        for path, text in lab.pages().items():
            self.assertEqual(path.read_text(), text, path)

    def test_nothing_but_numbers_in_the_raw_games(self):
        known = {"lineup", "seed", "protagonist", "rounds", "deadline", "start", "start_cities", "end", "end_cities", "verdict", "last_living", "way", "gaps", "seconds"}
        for path in (lab.ROOT / "results").rglob("*.jsonl"):
            for g in lab.load(path).values():
                self.assertEqual(set(g), known, path)


if __name__ == "__main__":
    unittest.main()
