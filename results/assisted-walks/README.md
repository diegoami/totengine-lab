# Macedon and Babylon development walkthroughs

Six scripted games, all with the stock seat ebcf3c06 and original-units-1 in all other seats. Every final board matched on independent stock replay. [Full measurements](runs.json) retain the judge output with a player field added. This is development only. No new control arms or judged success rate. Exclude these seeds from future judgments for the corresponding scenario.

## Alexander the Great, Macedonians 1

Chieftain (0) override from Deity (5), Restless Tribes (2). [Hand game](https://github.com/diegoami/totengine/tree/52982bed/docs/play/alexander-assisted) and [imitation player](https://github.com/diegoami/totengine/blob/52982bed/tools/player/alexander_coast.py). The timetable was learned from 31001. The other seeds test whether matching units by type and location can recover the same opening.

| Orders | First gains | Missing actor orders | T150 |
|---|---|---:|---|
| [31001](alexander_coast-31001.orders) | Ephesus T4, Sardis T5, Miletus T6, Halicarnassus T15, Tyre T30, Gaza T44, Ancyra T72, Pelusium T82, Memphis T84 | 0 | 21/30 training win |
| [31101](alexander_coast-31101.orders) | Ephesus T4, Sardis T5, Miletus T6 | 117 | 10/30 defeat |
| [31102](alexander_coast-31102.orders) | Ephesus T4, Sardis T5, Halicarnassus T15 | 155 | 12/30 defeat |

The schedule failed to recover a missing coastal town. Assemble a full landing force based on available units before sailing for Tyre.

## Ancient Empires 3500 BC, Babylonians 2

Separate Prince (2) / Roving Bands (1) copy with matching events from Deity (5) / Raging Hordes (3). [Wave player](https://github.com/diegoami/totengine/blob/b426c100/tools/player/ae_babylon_wave.py). Seed 20030 repeats the old hand seed. The other two repeat seeds from the [frozen series](../ae-babylon/README.md), which scored 0/24 as did both controls. These repeats cannot count as new evidence for that series.

| Orders | First objectives held | Western releases | T352 |
|---|---|---:|---|
| [20030](ae_babylon_wave-20030.orders) | Ur T2, Nineveh T336 | 6 | 2/7 defeat |
| [782403](ae_babylon_wave-782403.orders) | Ur T2, Nineveh T321, Ecbatana T322 | 3 | 3/7 defeat |
| [782411](ae_babylon_wave-782411.orders) | Ur T2 only | 0 | 1/6 defeat |

The release count is a count of distinct unit identities cleared to depart. The first six-unit release left at most 16 turns to close the gap. Test a guarded approach to Nineveh before optimizing the western road.

From the software repository with the matching installation and seat, use the commands below. For individual verification run `python3 tools/player/seat.py replay /path/to/file.orders`.

```sh
python3 tools/player/judge.py alexander_coast 31001,31101,31102 coast.jsonl --difficulty 0 --orders coast
python3 tools/player/judge.py ae_babylon_wave 20030,782403,782411 wave.jsonl --orders wave
```
