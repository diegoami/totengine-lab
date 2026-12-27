# Targets for the Huns

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the Huns take more objectives when their armies are drawn to the nearest objective cities of their enemies?

**Answer.** No: 0.0 on seeds 101 to 124 and -0.2 on 201 to 260, though all eight forms looked better on the tuning seeds.

**What counts as success.** Fixed before the judged games: `target 3 30` alone, on both sets of seeds whatever the first shows; kept only if likely on 101 to 124 and on 201 to 260 in the same direction below 0.05.

**Limits.** The original's Huns have 8.6 objectives on average on seeds 1 to 12 and about 14 on the others. That is why every form looked better there: twelve seeds are too few to tune on.

**Scenario.** The Fall of Rome, the Huns' version. **Engine.** The code of commit `e8bea618`, the only one that has the setting. The original's AI of the tuning is that of the bench, `6089c79f`.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### Fresh seeds 201 to 260

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| target 3 30, fresh | original's AI, fresh | Huns | 60 | 10.5 to 4.5 | -0.2 | -4.4 to +4.2 | 29, 30 | 0.938 | 1, 3, 56 (before: 0, 1, 59) |

### Judged, seeds 101 to 124

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| target 3 30, judged | original's AI, judged | Huns | 24 | 17 to 11.5 | +0.0 | -5.5 to +5.2 | 10, 12 | 1.000 | 0, 2, 22 (before: 0, 0, 24) |

### Tuning, seeds 1 to 12

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| target 1 12 | original's AI, tuning | Huns | 12 | 5.5 to 12 | +7.0 | -0.8 to +15.1 | 7, 5 | 0.139 | 0, 2, 10 (before: 0, 0, 12) |
| target 1 30 | original's AI, tuning | Huns | 12 | 5.5 to 19.5 | +7.6 | +1.5 to +13.6 | 8, 4 | 0.046 | 0, 1, 11 (before: 0, 0, 12) |
| target 1 99 | original's AI, tuning | Huns | 12 | 5.5 to 13 | +3.8 | -3.5 to +10.3 | 7, 4 | 0.335 | 0, 0, 12 (before: 0, 0, 12) |
| target 2 30 | original's AI, tuning | Huns | 12 | 5.5 to 10.5 | +2.9 | -4.0 to +8.9 | 7, 3 | 0.434 | 0, 0, 12 (before: 0, 0, 12) |
| target 3 12 | original's AI, tuning | Huns | 12 | 5.5 to 7.5 | +1.8 | -2.4 to +6.4 | 7, 5 | 0.496 | 0, 0, 12 (before: 0, 0, 12) |
| target 3 30 | original's AI, tuning | Huns | 12 | 5.5 to 18.5 | +11.2 | +1.8 to +21.6 | 8, 4 | 0.065 | 0, 2, 10 (before: 0, 0, 12) |
| target 3 4 | original's AI, tuning | Huns | 12 | 5.5 to 12.5 | +5.9 | -3.2 to +15.2 | 7, 5 | 0.269 | 1, 0, 11 (before: 0, 0, 12) |
| target 8 12 | original's AI, tuning | Huns | 12 | 5.5 to 7.5 | +5.3 | +0.3 to +11.8 | 8, 4 | 0.085 | 0, 1, 11 (before: 0, 0, 12) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI, tuning | `original-units-1` |  | 1-12 | 0 | Huns | 8 | 5.5 | 0 to 35 | 0, 0, 12 |
| target 1 12 | `original-units-1,7=character-1` | `sheets/target-huns-1-12.txt` | 1-12 | 0 | Huns | 8 | 12 | 1 to 44 | 0, 2, 10 |
| target 1 30 | `original-units-1,7=character-1` | `sheets/target-huns-1-30.txt` | 1-12 | 0 | Huns | 8 | 19.5 | 1 to 37 | 0, 1, 11 |
| target 1 99 | `original-units-1,7=character-1` | `sheets/target-huns-1-99.txt` | 1-12 | 0 | Huns | 8 | 13 | 1 to 32 | 0, 0, 12 |
| target 2 30 | `original-units-1,7=character-1` | `sheets/target-huns-2-30.txt` | 1-12 | 0 | Huns | 8 | 10.5 | 3 to 27 | 0, 0, 12 |
| target 3 12 | `original-units-1,7=character-1` | `sheets/target-huns-3-12.txt` | 1-12 | 0 | Huns | 8 | 7.5 | 0 to 23 | 0, 0, 12 |
| target 3 30 | `original-units-1,7=character-1` | `sheets/target-huns-3-30.txt` | 1-12 | 0 | Huns | 8 | 18.5 | 2 to 45 | 0, 2, 10 |
| target 3 4 | `original-units-1,7=character-1` | `sheets/target-huns-3-4.txt` | 1-12 | 0 | Huns | 8 | 12.5 | 0 to 49 | 1, 0, 11 |
| target 8 12 | `original-units-1,7=character-1` | `sheets/target-huns-8-12.txt` | 1-12 | 0 | Huns | 8 | 7.5 | 3 to 39 | 0, 1, 11 |
| original's AI, judged | `original-units-1` |  | 101-124 | 0 | Huns | 8 | 17 | 0 to 31 | 0, 0, 24 |
| target 3 30, judged | `original-units-1,7=character-1` | `sheets/target-huns-3-30.txt` | 101-124 | 0 | Huns | 8 | 11.5 | 1 to 40 | 0, 2, 22 |
| original's AI, fresh | `original-units-1` |  | 201-260 | 0 | Huns | 8 | 10.5 | 0 to 38 | 0, 1, 59 |
| target 3 30, fresh | `original-units-1,7=character-1` | `sheets/target-huns-3-30.txt` | 201-260 | 0 | Huns | 8 | 4.5 | 1 to 51 | 1, 3, 56 |

## The setting

`target K V`: after the civ's own strategy pass, a note to attack worth V for each of the K objective cities of its enemies nearest to its own. The original's pass writes such notes itself, worth 2 to 4.
