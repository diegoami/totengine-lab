# The bench: which computer player is stronger?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Which computer player is stronger in five scenarios, the original's AI or ToTEngine's own?

**Answer.** The original's. Alone among ToTEngine's own it does better in all 14 seats asked; the other way round ToTEngine's own never does surely better and in 8 of 14 seats surely worse.

**What counts as success.** A difference is called sure below 0.01 and likely below 0.05 in the exact test of the pairs. The 28 questions share their one-bot games, so they are not independent.

**Limits.** Some versions of the Fall of Rome play the same games seed for seed (the Vandals' and Visigoths' with the original's AI for all), so they must not be added up. Constantine was measured before the engine read two of its events apart (pull request 900) and plays differently since; its rows hold for the commit named here only.

**Scenario.** The seven versions of the Fall of Rome, AE 1200 BC, Hannibal, Roman Civil Wars, Constantine. **Engine.** Commit `6089c79f`; fixed before play: line-ups, seeds 1 to 12, what is compared.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### ToTEngine's own AI alone among the original's

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| Fall of Rome, West Romans' version: own alone, West Romans | Fall of Rome, West Romans' version: original's for all | West Romans | 12 | 31.5 to 6 | -23.9 | -27.6 to -19.8 | 0, 12 | under 0.001 | 0, 0, 12 (before: 0, 6, 6) |
| Fall of Rome, Anglo-Saxons' version: own alone, Anglo-Saxons | Fall of Rome, Anglo-Saxons' version: original's for all | Anglo-Saxons | 12 | 3 to 0 | -0.9 | -2.2 to +0.6 | 3, 6 | 0.285 | 0, 0, 12 (before: 0, 0, 12) |
| Fall of Rome, Francs' version: own alone, Francs | Fall of Rome, Francs' version: original's for all | Francs | 12 | 3 to 2 | -0.2 | -1.4 to +0.8 | 3, 3 | 0.781 | 0, 0, 12 (before: 0, 0, 12) |
| Fall of Rome, Vandals' version: own alone, Vandals | Fall of Rome, Vandals' version: original's for all | Vandals | 12 | 7 to 4.5 | -3.0 | -4.0 to -2.0 | 0, 11 | under 0.001 | 0, 0, 12 (before: 0, 0, 12) |
| Fall of Rome, Visigoths' version: own alone, Visigoths | Fall of Rome, Visigoths' version: original's for all | Visigoths | 12 | 4 to 3 | -0.8 | -1.6 to +0.0 | 1, 7 | 0.102 | 0, 0, 12 (before: 0, 0, 12) |
| Fall of Rome, Byzantines' version: own alone, Byzantines | Fall of Rome, Byzantines' version: original's for all | Byzantines | 12 | 34.5 to 2 | -31.3 | -34.4 to -28.0 | 0, 12 | under 0.001 | 0, 0, 12 (before: 0, 4, 8) |
| Fall of Rome, Huns' version: own alone, Huns | Fall of Rome, Huns' version: original's for all | Huns | 12 | 5.5 to 0 | -8.2 | -13.8 to -3.9 | 1, 11 | under 0.001 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Sea Peoples | AE 1200 BC: original's for all | Sea Peoples | 12 | 2.5 to 1 | -2.7 | -5.1 to -0.6 | 4, 7 | 0.043 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Babylonians | AE 1200 BC: original's for all | Babylonians | 12 | 3.5 to 0 | -4.7 | -7.9 to -2.0 | 0, 8 | 0.008 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Hittites | AE 1200 BC: original's for all | Hittites | 12 | 0 to 0 | -0.1 | -0.2 to +0.0 | 0, 1 | 1.000 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Assyrians | AE 1200 BC: original's for all | Assyrians | 12 | 13.5 to 0 | -12.0 | -14.9 to -8.8 | 0, 11 | under 0.001 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Egyptians | AE 1200 BC: original's for all | Egyptians | 12 | 17 to 0 | -16.6 | -17.9 to -15.0 | 0, 12 | under 0.001 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Greeks | AE 1200 BC: original's for all | Greeks | 12 | 5 to 1.5 | -3.2 | -4.4 to -2.1 | 0, 11 | under 0.001 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: own alone, Minor Powers | AE 1200 BC: original's for all | Minor Powers | 12 | 2.5 to 2 | -0.8 | -1.3 to -0.2 | 2, 8 | 0.062 | 0, 0, 12 (before: 0, 0, 12) |

### The original's AI alone among ToTEngine's own

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| Fall of Rome, West Romans' version: original's alone, West Romans | Fall of Rome, West Romans' version: own for all | West Romans | 12 | 21 to 51 | +29.5 | +26.2 to +32.8 | 12, 0 | under 0.001 | 12, 0, 0 (before: 0, 0, 12) |
| Fall of Rome, Anglo-Saxons' version: original's alone, Anglo-Saxons | Fall of Rome, Anglo-Saxons' version: own for all | Anglo-Saxons | 12 | 4 to 9.5 | +5.8 | +3.6 to +8.8 | 12, 0 | under 0.001 | 4, 2, 6 (before: 0, 0, 12) |
| Fall of Rome, Francs' version: original's alone, Francs | Fall of Rome, Francs' version: own for all | Francs | 12 | 3.5 to 16 | +13.2 | +9.8 to +16.9 | 12, 0 | under 0.001 | 7, 1, 4 (before: 0, 0, 12) |
| Fall of Rome, Vandals' version: original's alone, Vandals | Fall of Rome, Vandals' version: own for all | Vandals | 12 | 11 to 24.5 | +13.9 | +11.8 to +16.0 | 12, 0 | under 0.001 | 12, 0, 0 (before: 2, 3, 7) |
| Fall of Rome, Visigoths' version: original's alone, Visigoths | Fall of Rome, Visigoths' version: own for all | Visigoths | 12 | 5.5 to 12 | +6.8 | +4.2 to +9.3 | 11, 1 | 0.002 | 5, 4, 3 (before: 0, 1, 11) |
| Fall of Rome, Byzantines' version: original's alone, Byzantines | Fall of Rome, Byzantines' version: own for all | Byzantines | 12 | 31 to 56.5 | +24.0 | +21.7 to +26.5 | 12, 0 | under 0.001 | 12, 0, 0 (before: 0, 2, 10) |
| Fall of Rome, Huns' version: original's alone, Huns | Fall of Rome, Huns' version: own for all | Huns | 12 | 9 to 78 | +69.8 | +67.4 to +72.0 | 12, 0 | under 0.001 | 12, 0, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Sea Peoples | AE 1200 BC: own for all | Sea Peoples | 12 | 7 to 44.5 | +37.9 | +36.2 to +39.4 | 12, 0 | under 0.001 | 12, 0, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Babylonians | AE 1200 BC: own for all | Babylonians | 12 | 3.5 to 26.5 | +23.5 | +21.8 to +24.9 | 12, 0 | under 0.001 | 1, 11, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Hittites | AE 1200 BC: own for all | Hittites | 12 | 1 to 38 | +36.7 | +35.7 to +37.7 | 12, 0 | under 0.001 | 12, 0, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Assyrians | AE 1200 BC: own for all | Assyrians | 12 | 9 to 32.5 | +24.0 | +22.3 to +25.7 | 12, 0 | under 0.001 | 11, 1, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Egyptians | AE 1200 BC: own for all | Egyptians | 12 | 12 to 31 | +18.6 | +17.5 to +19.6 | 12, 0 | under 0.001 | 8, 4, 0 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Greeks | AE 1200 BC: own for all | Greeks | 12 | 4 to 6.5 | +3.7 | +1.8 to +5.8 | 10, 1 | 0.003 | 0, 0, 12 (before: 0, 0, 12) |
| AE 1200 BC: original's alone, Minor Powers | AE 1200 BC: own for all | Minor Powers | 12 | 5 to 31.5 | +26.9 | +23.8 to +29.8 | 12, 0 | under 0.001 | 9, 3, 0 (before: 0, 0, 12) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| Fall of Rome, West Romans' version: original's for all | `original-units-1` |  | 1-12 | 0 | West Romans | 35 | 31.5 | 15 to 36 | 0, 6, 6 |
| Fall of Rome, West Romans' version: own for all | `builtin-1` |  | 1-12 | 0 | West Romans | 35 | 21 | 16 to 29 | 0, 0, 12 |
| Fall of Rome, West Romans' version: own alone, West Romans | `original-units-1,1=builtin-1` |  | 1-12 | 0 | West Romans | 35 | 6 | 3 to 10 | 0, 0, 12 |
| Fall of Rome, West Romans' version: original's alone, West Romans | `builtin-1,1=original-units-1` |  | 1-12 | 0 | West Romans | 35 | 51 | 46 to 61 | 12, 0, 0 |
| Fall of Rome, Anglo-Saxons' version: original's for all | `original-units-1` |  | 1-12 | 0 | Anglo-Saxons | 0 | 3 | 0 to 4 | 0, 0, 12 |
| Fall of Rome, Anglo-Saxons' version: own for all | `builtin-1` |  | 1-12 | 0 | Anglo-Saxons | 0 | 4 | 3 to 7 | 0, 0, 12 |
| Fall of Rome, Anglo-Saxons' version: own alone, Anglo-Saxons | `original-units-1,2=builtin-1` |  | 1-12 | 0 | Anglo-Saxons | 0 | 0 | 0 to 4 | 0, 0, 12 |
| Fall of Rome, Anglo-Saxons' version: original's alone, Anglo-Saxons | `builtin-1,2=original-units-1` |  | 1-12 | 0 | Anglo-Saxons | 0 | 9.5 | 6 to 22 | 4, 2, 6 |
| Fall of Rome, Francs' version: original's for all | `original-units-1` |  | 1-12 | 0 | Francs | 5 | 3 | 0 to 6 | 0, 0, 12 |
| Fall of Rome, Francs' version: own for all | `builtin-1` |  | 1-12 | 0 | Francs | 5 | 3.5 | 0 to 6 | 0, 0, 12 |
| Fall of Rome, Francs' version: own alone, Francs | `original-units-1,3=builtin-1` |  | 1-12 | 0 | Francs | 5 | 2 | 0 to 4 | 0, 0, 12 |
| Fall of Rome, Francs' version: original's alone, Francs | `builtin-1,3=original-units-1` |  | 1-12 | 0 | Francs | 5 | 16 | 9 to 27 | 7, 1, 4 |
| Fall of Rome, Vandals' version: original's for all | `original-units-1` |  | 1-12 | 0 | Vandals | 6 | 7 | 6 to 10 | 0, 0, 12 |
| Fall of Rome, Vandals' version: own for all | `builtin-1` |  | 1-12 | 0 | Vandals | 6 | 11 | 7 to 14 | 2, 3, 7 |
| Fall of Rome, Vandals' version: own alone, Vandals | `original-units-1,4=builtin-1` |  | 1-12 | 0 | Vandals | 6 | 4.5 | 2 to 7 | 0, 0, 12 |
| Fall of Rome, Vandals' version: original's alone, Vandals | `builtin-1,4=original-units-1` |  | 1-12 | 0 | Vandals | 6 | 24.5 | 16 to 34 | 12, 0, 0 |
| Fall of Rome, Visigoths' version: original's for all | `original-units-1` |  | 1-12 | 0 | Visigoths | 5 | 4 | 2 to 5 | 0, 0, 12 |
| Fall of Rome, Visigoths' version: own for all | `builtin-1` |  | 1-12 | 0 | Visigoths | 5 | 5.5 | 2 to 10 | 0, 1, 11 |
| Fall of Rome, Visigoths' version: own alone, Visigoths | `original-units-1,5=builtin-1` |  | 1-12 | 0 | Visigoths | 5 | 3 | 1 to 5 | 0, 0, 12 |
| Fall of Rome, Visigoths' version: original's alone, Visigoths | `builtin-1,5=original-units-1` |  | 1-12 | 0 | Visigoths | 5 | 12 | 7 to 17 | 5, 4, 3 |
| Fall of Rome, Byzantines' version: original's for all | `original-units-1` |  | 1-12 | 0 | Byzantines | 31 | 34.5 | 23 to 42 | 0, 4, 8 |
| Fall of Rome, Byzantines' version: own for all | `builtin-1` |  | 1-12 | 0 | Byzantines | 31 | 31 | 29 to 37 | 0, 2, 10 |
| Fall of Rome, Byzantines' version: own alone, Byzantines | `original-units-1,6=builtin-1` |  | 1-12 | 0 | Byzantines | 31 | 2 | 2 to 2 | 0, 0, 12 |
| Fall of Rome, Byzantines' version: original's alone, Byzantines | `builtin-1,6=original-units-1` |  | 1-12 | 0 | Byzantines | 31 | 56.5 | 49 to 61 | 12, 0, 0 |
| Fall of Rome, Huns' version: original's for all | `original-units-1` |  | 1-12 | 0 | Huns | 8 | 5.5 | 0 to 35 | 0, 0, 12 |
| Fall of Rome, Huns' version: own for all | `builtin-1` |  | 1-12 | 0 | Huns | 8 | 9 | 6 to 12 | 0, 0, 12 |
| Fall of Rome, Huns' version: own alone, Huns | `original-units-1,7=builtin-1` |  | 1-12 | 0 | Huns | 8 | 0 | 0 to 1 | 0, 0, 12 |
| Fall of Rome, Huns' version: original's alone, Huns | `builtin-1,7=original-units-1` |  | 1-12 | 0 | Huns | 8 | 78 | 65 to 83 | 12, 0, 0 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Sea Peoples | 1 | 2.5 | 0 to 14 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Babylonians | 7 | 3.5 | 0 to 17 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Assyrians | 6 | 13.5 | 0 to 19 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Egyptians | 13 | 17 | 10 to 19 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Greeks | 4 | 5 | 3 to 6 | 0, 0, 12 |
| AE 1200 BC: original's for all | `original-units-1` |  | 1-12 | 0 | Minor Powers | 7 | 2.5 | 1 to 4 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Sea Peoples | 1 | 7 | 2 to 11 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Babylonians | 7 | 3.5 | 0 to 10 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Hittites | 9 | 1 | 0 to 3 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Assyrians | 6 | 9 | 2 to 13 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Egyptians | 13 | 12 | 10 to 16 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Greeks | 4 | 4 | 2 to 4 | 0, 0, 12 |
| AE 1200 BC: own for all | `builtin-1` |  | 1-12 | 0 | Minor Powers | 7 | 5 | 3 to 9 | 0, 0, 12 |
| AE 1200 BC: own alone, Sea Peoples | `original-units-1,1=builtin-1` |  | 1-12 | 0 | Sea Peoples | 1 | 1 | 0 to 2 | 0, 0, 12 |
| AE 1200 BC: original's alone, Sea Peoples | `builtin-1,1=original-units-1` |  | 1-12 | 0 | Sea Peoples | 1 | 44.5 | 43 to 49 | 12, 0, 0 |
| AE 1200 BC: own alone, Babylonians | `original-units-1,2=builtin-1` |  | 1-12 | 0 | Babylonians | 7 | 0 | 0 to 0 | 0, 0, 12 |
| AE 1200 BC: original's alone, Babylonians | `builtin-1,2=original-units-1` |  | 1-12 | 0 | Babylonians | 7 | 26.5 | 26 to 30 | 1, 11, 0 |
| AE 1200 BC: own alone, Hittites | `original-units-1,3=builtin-1` |  | 1-12 | 0 | Hittites | 9 | 0 | 0 to 0 | 0, 0, 12 |
| AE 1200 BC: original's alone, Hittites | `builtin-1,3=original-units-1` |  | 1-12 | 0 | Hittites | 9 | 38 | 33 to 41 | 12, 0, 0 |
| AE 1200 BC: own alone, Assyrians | `original-units-1,4=builtin-1` |  | 1-12 | 0 | Assyrians | 6 | 0 | 0 to 0 | 0, 0, 12 |
| AE 1200 BC: original's alone, Assyrians | `builtin-1,4=original-units-1` |  | 1-12 | 0 | Assyrians | 6 | 32.5 | 27 to 36 | 11, 1, 0 |
| AE 1200 BC: own alone, Egyptians | `original-units-1,5=builtin-1` |  | 1-12 | 0 | Egyptians | 13 | 0 | 0 to 0 | 0, 0, 12 |
| AE 1200 BC: original's alone, Egyptians | `builtin-1,5=original-units-1` |  | 1-12 | 0 | Egyptians | 13 | 31 | 25 to 34 | 8, 4, 0 |
| AE 1200 BC: own alone, Greeks | `original-units-1,6=builtin-1` |  | 1-12 | 0 | Greeks | 4 | 1.5 | 0 to 4 | 0, 0, 12 |
| AE 1200 BC: original's alone, Greeks | `builtin-1,6=original-units-1` |  | 1-12 | 0 | Greeks | 4 | 6.5 | 3 to 15 | 0, 0, 12 |
| AE 1200 BC: own alone, Minor Powers | `original-units-1,7=builtin-1` |  | 1-12 | 0 | Minor Powers | 7 | 2 | 1 to 2 | 0, 0, 12 |
| AE 1200 BC: original's alone, Minor Powers | `builtin-1,7=original-units-1` |  | 1-12 | 0 | Minor Powers | 7 | 31.5 | 23 to 41 | 9, 3, 0 |
| Hannibal: original's for all | `original-units-1` |  | 1-12 | 0 | Romans | 31 | 26 | 19 to 31 |  |
| Hannibal: original's for all | `original-units-1` |  | 1-12 | 0 | The Tribes | 3 | 0 | 0 to 0 |  |
| Hannibal: original's for all | `original-units-1` |  | 1-12 | 0 | Macedonians | 0 | 0 | 0 to 6 |  |
| Hannibal: original's for all | `original-units-1` |  | 1-12 | 0 | Carthaginians | 12 | 18 | 15 to 23 | 0, 0, 12 |
| Hannibal: own for all | `builtin-1` |  | 1-12 | 0 | Romans | 31 | 25.5 | 21 to 29 |  |
| Hannibal: own for all | `builtin-1` |  | 1-12 | 0 | The Tribes | 3 | 0 | 0 to 1 |  |
| Hannibal: own for all | `builtin-1` |  | 1-12 | 0 | Macedonians | 0 | 3.5 | 0 to 9 |  |
| Hannibal: own for all | `builtin-1` |  | 1-12 | 0 | Carthaginians | 12 | 15 | 14 to 17 | 0, 0, 12 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Roman Senate | 13 | 13.5 | 12 to 14 | 0, 8, 4 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Syrian Legions | 2 | 2 | 1 to 6 | 0, 0, 12 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Gauls | 3 | 6 | 2 to 8 | 0, 0, 12 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Egyptians | 9 | 10 | 10 to 13 | 0, 1, 11 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Parthians | 7 | 10 | 8 to 11 | 0, 0, 12 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Spanish Legions | 4 | 0 | 0 to 4 | 0, 0, 12 |
| Roman Civil Wars: original's for all | `original-units-1` |  | 1-12 | 0 | Cisalpine Legions | 2 | 2 | 1 to 3 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Roman Senate | 13 | 12.5 | 11 to 14 | 0, 6, 6 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Syrian Legions | 2 | 3 | 2 to 6 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Gauls | 3 | 3 | 2 to 3 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Egyptians | 9 | 10 | 9 to 11 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Parthians | 7 | 8 | 7 to 8 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Spanish Legions | 4 | 4 | 4 to 4 | 0, 0, 12 |
| Roman Civil Wars: own for all | `builtin-1` |  | 1-12 | 0 | Cisalpine Legions | 2 | 2 | 2 to 3 | 0, 0, 12 |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Romans | 0 | 0 | 0 to 1 |  |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Persians | 2 | 1.5 | 1 to 2 |  |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Germans | 5 | 9 | 7 to 16 |  |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Eastern Dyarchy | 23 | 23 | 21 to 24 |  |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Western Dyarchy | 21 | 15.5 | 10 to 18 | 11, 1, 0 |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Armenians | 1 | 1 | 0 to 3 |  |
| Constantine: original's for all | `original-units-1` |  | 1-12 | 0 | Huns | 0 | 0 | 0 to 0 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Romans | 0 | 0 | 0 to 1 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Persians | 2 | 1 | 1 to 1 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Germans | 5 | 6 | 3 to 7 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Eastern Dyarchy | 23 | 21.5 | 19 to 23 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Western Dyarchy | 21 | 19 | 18 to 20 | 12, 0, 0 |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Armenians | 1 | 0 | 0 to 0 |  |
| Constantine: own for all | `builtin-1` |  | 1-12 | 0 | Huns | 0 | 0 | 0 to 1 |  |
