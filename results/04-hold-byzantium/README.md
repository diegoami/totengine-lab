# Guards in the objective cities: Byzantium

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Does Byzantium hold more objectives when its objective cities keep a garrison?

**Answer.** No difference shown: -0.1 with the best form of the tuning, +0.7 with the plan's.

**What counts as success.** Fixed before the judged games: the best form of the tuning and the plan's own form, on seeds 101 to 124, against the original's AI on the same seeds; a setting without a gain there is taken out.

**Limits.** One game spreads by about five objectives, so a small effect could have been missed.

**Scenario.** The Fall of Rome, the Byzantines' version. **Engine.** Judged games: the code of commit `0c75a80f`. Tuning: trial states on the way to it, whose games came out the same on it where that was checked. The setting is in the engine up to commit `b8875820` and in no later one. The original's AI of the tuning is that of the bench, `6089c79f`.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### Judged, seeds 101 to 124

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 2 3 near build, judged | original's AI, judged | Byzantines | 24 | 30 to 30 | -0.1 | -2.9 to +2.9 | 11, 12 | 0.960 | 0, 6, 18 (before: 0, 7, 17) |
| 2 3 stay build, judged | original's AI, judged | Byzantines | 24 | 30 to 32.5 | +0.7 | -2.4 to +3.8 | 13, 9 | 0.704 | 0, 5, 19 (before: 0, 7, 17) |

### Tuning, seeds 1 to 12

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 2 3 stay build | original's AI, tuning | Byzantines | 12 | 34.5 to 31.5 | -0.5 | -4.5 to +3.9 | 6, 6 | 0.852 | 0, 4, 8 (before: 0, 4, 8) |
| 2 3 build | original's AI, tuning | Byzantines | 12 | 34.5 to 27.5 | -5.2 | -11.0 to +0.2 | 5, 7 | 0.109 | 0, 3, 9 (before: 0, 4, 8) |
| 2 3 near build | original's AI, tuning | Byzantines | 12 | 34.5 to 36 | +1.4 | -2.2 to +5.6 | 5, 7 | 0.545 | 1, 5, 6 (before: 0, 4, 8) |
| 2 3 near stay build send | original's AI, tuning | Byzantines | 12 | 34.5 to 31 | -1.4 | -6.3 to +2.9 | 6, 6 | 0.586 | 0, 5, 7 (before: 0, 4, 8) |
| 2 3 near build send | original's AI, tuning | Byzantines | 12 | 34.5 to 35 | -0.3 | -5.2 to +4.4 | 5, 6 | 0.922 | 0, 6, 6 (before: 0, 4, 8) |
| 3 6 near build send | original's AI, tuning | Byzantines | 12 | 34.5 to 28 | -4.4 | -8.3 to -0.3 | 3, 8 | 0.072 | 0, 1, 11 (before: 0, 4, 8) |
| 2 3 near send | original's AI, tuning | Byzantines | 12 | 34.5 to 33 | -2.4 | -6.2 to +1.2 | 4, 8 | 0.268 | 0, 5, 7 (before: 0, 4, 8) |
| 2 3 near stay send | original's AI, tuning | Byzantines | 12 | 34.5 to 30 | -2.4 | -6.7 to +1.8 | 5, 7 | 0.317 | 0, 3, 9 (before: 0, 4, 8) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI, tuning | `original-units-1` |  | 1-12 | 0 | Byzantines | 31 | 34.5 | 23 to 42 | 0, 4, 8 |
| 2 3 stay build | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-stay-build.txt` | 1-12 | 0 | Byzantines | 31 | 31.5 | 25 to 41 | 0, 4, 8 |
| 2 3 build | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-build.txt` | 1-12 | 0 | Byzantines | 31 | 27.5 | 3 to 42 | 0, 3, 9 |
| 2 3 near build | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-build.txt` | 1-12 | 0 | Byzantines | 31 | 36 | 22 to 46 | 1, 5, 6 |
| 2 3 near stay build send | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-stay-build-send.txt` | 1-12 | 0 | Byzantines | 31 | 31 | 18 to 39 | 0, 5, 7 |
| 2 3 near build send | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-build-send.txt` | 1-12 | 0 | Byzantines | 31 | 35 | 19 to 42 | 0, 6, 6 |
| 3 6 near build send | `original-units-1,6=character-1` | `sheets/hold-ere-3-6-near-build-send.txt` | 1-12 | 0 | Byzantines | 31 | 28 | 23 to 41 | 0, 1, 11 |
| 2 3 near send | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-send.txt` | 1-12 | 0 | Byzantines | 31 | 33 | 8 to 40 | 0, 5, 7 |
| 2 3 near stay send | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-stay-send.txt` | 1-12 | 0 | Byzantines | 31 | 30 | 22 to 39 | 0, 3, 9 |
| original's AI, judged | `original-units-1` |  | 101-124 | 0 | Byzantines | 31 | 30 | 18 to 41 | 0, 7, 17 |
| 2 3 near build, judged | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-near-build.txt` | 101-124 | 0 | Byzantines | 31 | 30 | 20 to 43 | 0, 6, 18 |
| 2 3 stay build, judged | `original-units-1,6=character-1` | `sheets/hold-ere-2-3-stay-build.txt` | 101-124 | 0 | Byzantines | 31 | 32.5 | 14 to 42 | 0, 5, 19 |

## The forms

`M N means`: an objective city that counts one is to have M defenders, one that counts three N. `stay`: the best defenders inside do not move; `build`: a city short of them builds one; `send`: soldiers within six steps come; `near`: only while an enemy is within three steps.
