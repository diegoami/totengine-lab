# Guards in the objective cities: West Rome

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Does West Rome hold more objectives when its objective cities keep a garrison?

**Answer.** No. The best of 22 forms gained 5.4 objectives on 24 unseen seeds, and 0.6 on 60 fresh ones: the gain did not come again.

**What counts as success.** Fixed before the judged games: the best form of the tuning and the plan's own form, on seeds 101 to 124, against the original's AI on the same seeds; a setting without a gain there is taken out. Then, because the original's AI did badly on just those seeds, one more comparison fixed before it was played: the best form alone on seeds 201 to 260.

**Limits.** One game spreads by about seven objectives, so an effect under about three could have been missed.

**Scenario.** The Fall of Rome, the West Romans' version. **Engine.** Judged games: the code of commit `0c75a806`. Tuning: trial states on the way to it, whose games came out the same on it where that was checked. The setting is in the engine up to commit `b8875826` and in no later one. The original's AI of the tuning is that of the bench, `6089c79f`.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### Fresh seeds 201 to 260

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 2 3 near build send, fresh seeds | original's AI, fresh seeds | West Romans | 60 | 28 to 28.5 | +0.6 | -2.4 to +3.6 | 28, 30 | 0.730 | 5, 16, 39 (before: 6, 14, 40) |

### Judged, seeds 101 to 124

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 2 3 near build send, judged | original's AI, judged | West Romans | 24 | 23.5 to 31 | +5.4 | +1.3 to +9.7 | 14, 7 | 0.021 | 3, 7, 14 (before: 1, 3, 20) |
| 3 6 stay build, judged | original's AI, judged | West Romans | 24 | 23.5 to 26 | +2.0 | -1.5 to +5.7 | 12, 10 | 0.309 | 0, 2, 22 (before: 1, 3, 20) |

### Tuning, seeds 1 to 12

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 1 2 stay build | original's AI, tuning | West Romans | 12 | 31.5 to 26 | -5.4 | -11.2 to +0.1 | 3, 9 | 0.101 | 0, 1, 11 (before: 0, 6, 6) |
| 2 3 stay build | original's AI, tuning | West Romans | 12 | 31.5 to 22 | -7.9 | -14.2 to -1.8 | 4, 8 | 0.044 | 0, 2, 10 (before: 0, 6, 6) |
| 3 6 stay build | original's AI, tuning | West Romans | 12 | 31.5 to 30 | -3.4 | -9.5 to +2.5 | 4, 8 | 0.320 | 0, 1, 11 (before: 0, 6, 6) |
| 1 2 build | original's AI, tuning | West Romans | 12 | 31.5 to 31.5 | -1.1 | -7.3 to +5.2 | 5, 6 | 0.822 | 2, 4, 6 (before: 0, 6, 6) |
| 3 6 build | original's AI, tuning | West Romans | 12 | 31.5 to 29 | -2.2 | -6.4 to +2.0 | 5, 6 | 0.384 | 1, 4, 7 (before: 0, 6, 6) |
| 1 2 stay build, defending role only | original's AI, tuning | West Romans | 12 | 31.5 to 27.5 | -3.2 | -8.2 to +1.8 | 4, 7 | 0.261 | 1, 3, 8 (before: 0, 6, 6) |
| 3 6 stay build, defending role only | original's AI, tuning | West Romans | 12 | 31.5 to 23 | -6.6 | -12.8 to +0.3 | 2, 9 | 0.098 | 1, 1, 10 (before: 0, 6, 6) |
| 1 2 stay | original's AI, tuning | West Romans | 12 | 31.5 to 27 | -4.2 | -9.7 to +1.2 | 2, 10 | 0.191 | 0, 0, 12 (before: 0, 6, 6) |
| 3 6 stay | original's AI, tuning | West Romans | 12 | 31.5 to 26.5 | -2.5 | -5.5 to +1.0 | 2, 9 | 0.190 | 0, 2, 10 (before: 0, 6, 6) |
| 1 2 stay, defending role only | original's AI, tuning | West Romans | 12 | 31.5 to 27.5 | -4.4 | -10.3 to +0.8 | 4, 8 | 0.175 | 1, 3, 8 (before: 0, 6, 6) |
| 3 6 stay, defending role only | original's AI, tuning | West Romans | 12 | 31.5 to 26.5 | -5.2 | -9.4 to -1.2 | 3, 8 | 0.041 | 0, 3, 9 (before: 0, 6, 6) |
| 2 3 near stay build | original's AI, tuning | West Romans | 12 | 31.5 to 23 | -5.7 | -12.2 to +0.8 | 5, 7 | 0.130 | 2, 2, 8 (before: 0, 6, 6) |
| 3 6 near stay build | original's AI, tuning | West Romans | 12 | 31.5 to 26.5 | -5.1 | -11.2 to +0.8 | 3, 8 | 0.152 | 0, 2, 10 (before: 0, 6, 6) |
| 2 3 near build | original's AI, tuning | West Romans | 12 | 31.5 to 30.5 | -1.5 | -9.8 to +6.9 | 6, 6 | 0.752 | 3, 3, 6 (before: 0, 6, 6) |
| 3 6 near build | original's AI, tuning | West Romans | 12 | 31.5 to 26.5 | -4.6 | -9.8 to +0.1 | 3, 8 | 0.130 | 0, 4, 8 (before: 0, 6, 6) |
| 2 3 near stay | original's AI, tuning | West Romans | 12 | 31.5 to 26 | -4.5 | -10.4 to +1.3 | 5, 7 | 0.183 | 0, 4, 8 (before: 0, 6, 6) |
| 3 6 near stay | original's AI, tuning | West Romans | 12 | 31.5 to 28 | -2.7 | -8.2 to +2.6 | 5, 6 | 0.395 | 0, 3, 9 (before: 0, 6, 6) |
| 2 3 near stay build send | original's AI, tuning | West Romans | 12 | 31.5 to 22 | -6.8 | -14.3 to +1.5 | 3, 8 | 0.133 | 1, 3, 8 (before: 0, 6, 6) |
| 2 3 near build send | original's AI, tuning | West Romans | 12 | 31.5 to 31.5 | +0.5 | -4.9 to +6.2 | 5, 7 | 0.885 | 1, 5, 6 (before: 0, 6, 6) |
| 3 6 near build send | original's AI, tuning | West Romans | 12 | 31.5 to 27.5 | -2.7 | -9.3 to +4.0 | 6, 6 | 0.473 | 1, 5, 6 (before: 0, 6, 6) |
| 2 3 near send | original's AI, tuning | West Romans | 12 | 31.5 to 30.5 | -0.8 | -7.5 to +5.5 | 6, 5 | 0.836 | 1, 4, 7 (before: 0, 6, 6) |
| 2 3 near stay send | original's AI, tuning | West Romans | 12 | 31.5 to 22 | -7.7 | -14.9 to -0.2 | 4, 8 | 0.083 | 1, 1, 10 (before: 0, 6, 6) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI, tuning | `original-units-1` |  | 1-12 | 0 | West Romans | 35 | 31.5 | 15 to 36 | 0, 6, 6 |
| 1 2 stay build | `original-units-1,1=character-1` | `sheets/hold-wre-1-2-stay-build.txt` | 1-12 | 0 | West Romans | 35 | 26 | 8 to 33 | 0, 1, 11 |
| 2 3 stay build | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-stay-build.txt` | 1-12 | 0 | West Romans | 35 | 22 | 7 to 34 | 0, 2, 10 |
| 3 6 stay build | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-stay-build.txt` | 1-12 | 0 | West Romans | 35 | 30 | 9 to 34 | 0, 1, 11 |
| 1 2 build | `original-units-1,1=character-1` | `sheets/hold-wre-1-2-build.txt` | 1-12 | 0 | West Romans | 35 | 31.5 | 9 to 38 | 2, 4, 6 |
| 3 6 build | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-build.txt` | 1-12 | 0 | West Romans | 35 | 29 | 13 to 41 | 1, 4, 7 |
| 1 2 stay build, defending role only | `original-units-1,1=character-1` |  | 1-12 | 0 | West Romans | 35 | 27.5 | 6 to 38 | 1, 3, 8 |
| 3 6 stay build, defending role only | `original-units-1,1=character-1` |  | 1-12 | 0 | West Romans | 35 | 23 | 9 to 37 | 1, 1, 10 |
| 1 2 stay | `original-units-1,1=character-1` | `sheets/hold-wre-1-2-stay.txt` | 1-12 | 0 | West Romans | 35 | 27 | 6 to 31 | 0, 0, 12 |
| 3 6 stay | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-stay.txt` | 1-12 | 0 | West Romans | 35 | 26.5 | 21 to 34 | 0, 2, 10 |
| 1 2 stay, defending role only | `original-units-1,1=character-1` |  | 1-12 | 0 | West Romans | 35 | 27.5 | 13 to 38 | 1, 3, 8 |
| 3 6 stay, defending role only | `original-units-1,1=character-1` |  | 1-12 | 0 | West Romans | 35 | 26.5 | 11 to 34 | 0, 3, 9 |
| 2 3 near stay build | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-stay-build.txt` | 1-12 | 0 | West Romans | 35 | 23 | 12 to 38 | 2, 2, 8 |
| 3 6 near stay build | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-near-stay-build.txt` | 1-12 | 0 | West Romans | 35 | 26.5 | 10 to 36 | 0, 2, 10 |
| 2 3 near build | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-build.txt` | 1-12 | 0 | West Romans | 35 | 30.5 | 9 to 42 | 3, 3, 6 |
| 3 6 near build | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-near-build.txt` | 1-12 | 0 | West Romans | 35 | 26.5 | 14 to 35 | 0, 4, 8 |
| 2 3 near stay | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-stay.txt` | 1-12 | 0 | West Romans | 35 | 26 | 11 to 36 | 0, 4, 8 |
| 3 6 near stay | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-near-stay.txt` | 1-12 | 0 | West Romans | 35 | 28 | 11 to 35 | 0, 3, 9 |
| 2 3 near stay build send | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-stay-build-send.txt` | 1-12 | 0 | West Romans | 35 | 22 | 9 to 39 | 1, 3, 8 |
| 2 3 near build send | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-build-send.txt` | 1-12 | 0 | West Romans | 35 | 31.5 | 16 to 37 | 1, 5, 6 |
| 3 6 near build send | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-near-build-send.txt` | 1-12 | 0 | West Romans | 35 | 27.5 | 11 to 41 | 1, 5, 6 |
| 2 3 near send | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-send.txt` | 1-12 | 0 | West Romans | 35 | 30.5 | 6 to 37 | 1, 4, 7 |
| 2 3 near stay send | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-stay-send.txt` | 1-12 | 0 | West Romans | 35 | 22 | 9 to 38 | 1, 1, 10 |
| original's AI, judged | `original-units-1` |  | 101-124 | 0 | West Romans | 35 | 23.5 | 9 to 37 | 1, 3, 20 |
| 2 3 near build send, judged | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-build-send.txt` | 101-124 | 0 | West Romans | 35 | 31 | 15 to 41 | 3, 7, 14 |
| 3 6 stay build, judged | `original-units-1,1=character-1` | `sheets/hold-wre-3-6-stay-build.txt` | 101-124 | 0 | West Romans | 35 | 26 | 14 to 34 | 0, 2, 22 |
| original's AI, fresh seeds | `original-units-1` |  | 201-260 | 0 | West Romans | 35 | 28 | 3 to 48 | 6, 14, 40 |
| 2 3 near build send, fresh seeds | `original-units-1,1=character-1` | `sheets/hold-wre-2-3-near-build-send.txt` | 201-260 | 0 | West Romans | 35 | 28.5 | 6 to 39 | 5, 16, 39 |

## The forms

`M N means`: an objective city that counts one is to have M defenders, one that counts three N. `stay`: the best defenders inside do not move; `build`: a city short of them builds one; `send`: soldiers within six steps come; `near`: only while an enemy is within three steps.

## Why it does not help

Looked at afterwards. West Rome's game is decided by the Huns: over the 84 unseen games its objectives go with theirs at a correlation of -0.82. Where the Huns end with 20 or more, West Rome has 16.9 on average, else 31.1. They come by one door, Narona, and then Ravenna, Mediolanum and Genua; a few guards more in each of two dozen cities do not close it.
