"""Integrity checks for the archived development data. No installation needed."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent


def read(name):
    return json.loads((ROOT / name).read_text())


class Records(unittest.TestCase):
    def test_games(self):
        rows = read("runs.json")
        self.assertEqual(len(rows), 79)
        self.assertEqual(len({r["seed"] for r in rows}), 79)
        for row in rows:
            game = read(f"games/alexander_convoy-{row['seed']}.orders")
            self.assertEqual(game.get("board"), row["board"])
            self.assertEqual(game["difficulty"], row["difficulty"])
            self.assertEqual(game["barbarian_level"], 2)

    def test_pairs(self):
        record = read("hold.json")
        rows = record["rows"] + read("finance.json") + read("delay.json")
        keys = set()
        for row in rows:
            key = row["arm"], row["seed"]
            self.assertNotIn(key, keys)
            keys.add(key)
            game = read("hold/%s-%s.orders" % key)
            self.assertEqual(game["difficulty"], 2)
            self.assertEqual(game["seed"], row["seed"])
            self.assertEqual(row["held"], {"Pella", "Thebes", "Athens", "Miletus", "Ephesus"}
                             <= set(row["30"]["cities"]))
        self.assertEqual(len(keys), 96)
        self.assertEqual(sum(r["held"] for r in rows if r["arm"] == "walls"), 13)
        self.assertEqual(sum(r["held"] for r in rows if r["arm"] == "baseline"), 8)


if __name__ == "__main__":
    unittest.main()
