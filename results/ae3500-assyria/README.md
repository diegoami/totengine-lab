# Ancient Empires 3500 BC • Assyrian siege

**The siege program won 0 of 24 games.** It never held a second capital. On the only seed with a direct assault on the first target, 23524, twelve ladder attacks across six turns failed. The original AI in Assyria held up to three objectives. Five are needed to win.

[Registered experiment](../../experiments/ae3500-assyria.md) · [Frozen program](https://github.com/diegoami/totengine/blob/65afc19c/tools/player/ae3500.py) · [Baseline](../04-one-seat-wins/README.md)

All arms used Assyria's staged scenario on seeds 23501–23524, engine build `65afc19c` with six `original-units-1` opponents. No games were discarded. No crashes, hangs or reported arena gaps. The earlier `builtin-2` result for Assyria was 0/12 on seeds 1–12 at `caf8dbe1`. No other specialized seat was judged.

| Seat 3 | Wins | Deadline games | Median end turn | Deadline objectives |
|---|---:|---:|---:|---|
| [Program](program.jsonl) | 0/24 | 0 | 278 | No deadline verdict |
| [Idle](idle.jsonl) | 0/24 | 1 | 281 | One on seed 23521 |
| [Original AI](original.jsonl) | 0/24 | 24 | 352 | Zero in 7 games, one in 6, two in 3, three in 8 |

Early GameOver rows have null verdicts and count as losses. The cities field in a seat row is the last player view. It can still show a city just before elimination. For arena rows use column 3, counting barbarians as column 0.

[Progress](progress.json) holds the program's extra measurements separately. Each sample gives turn, towns and objectives. Peak counts objectives, towns counts peak towns, first gives each objective's first turn in hand by one-based scenario list position. Closest measures the distance of an accepted move's destination from the Persian capital and aimed counts direct orders. A battle can be lost on that tile.

[Practice](practice.json) keeps 26 development outcomes, two Persian baseline checks and three Hittite envoy games apart. Development versions changed between attempts. These games carry no weight in the registered result.
