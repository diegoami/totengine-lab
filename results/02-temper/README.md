# A warlike temper for the Visigoths

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the Visigoths do better with a warlike leader's traits (1, 1, 0) in place of the peaceful ones the file leaves them (0, 0, 0)?

**Answer.** No difference shown in 12 games: 0.2 objectives more on average.

**What counts as success.** None was fixed before play; this was a first trial.

**Limits.** Twelve seeds, not judged on others.

**Scenario.** The Fall of Rome, the Visigoths' version. **Engine.** The code of commit `98ca3582`.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### First trial

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| warlike temper | original's AI | Visigoths | 12 | 4 to 4 | +0.2 | -0.8 to +1.0 | 4, 3 | 0.859 | 0, 0, 12 (before: 0, 0, 12) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI | `original-units-1` |  | 1-12 | 0 | Visigoths | 5 | 4 | 2 to 5 | 0, 0, 12 |
| warlike temper | `original-units-1,5=character-1` | `sheets/temper-visigoths.txt` | 1-12 | 0 | Visigoths | 5 | 4 | 1 to 5 | 0, 0, 12 |
