# Who wins which scenario?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Who wins which scenario, with which computer players?

**Answer.** Mostly the side whose objectives decide, when it alone has the original's AI among ToTEngine's own. In the 25 scenarios searched that have such a side it then wins 468 of 600 games, against 136 with the original's AI for all and 130 with ToTEngine's own for all. It is the best line-up in 21 of them and as good as another in two. In War of 1812 ToTEngine's own for all does better, and in Hannibal nobody wins. In Roman Civil Wars, where each side is judged for itself, nobody wins either.

**What counts as success.** A marginal or decisive victory by the scenario's own thresholds, a major objective counting three points as ToTPP counts it. Fixed before play: 24 seeds a line-up, in the order original's AI for all, ToTEngine's own for all, the side whose objectives decide alone with the original's AI (without such a side each in turn).

**Limits.** The game named for a win is the first seed with the best verdict, not a typical one; the share of wins says how likely it is. Scenarios without objectives cannot be won and are not here. Computer play changes after this commit, so a newer version of the engine gives other games for the same seeds. In the Fall of Rome (all its versions), the Bronze Age, Constantine and Hannibal the scenario's author also asks for rules of the community patch ToTPP (`@COSMIC2`: no stack kills, citizens lost by attacks, movement multipliers and others). These games were played by the original's rules, before ToTEngine followed any of these.

**Scenario.** The scenarios searched that set objectives: those installed with the two editions, and of the Scenario League. **Engine.** The games were played on several commits between engine pull requests 902 and 909, and some seeds of each line-up again after every change of play. Every game that [the victories](../../VICTORIES.md) name was played again on `32284e61` and is the same there; another game of a line-up may not be.

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2.5 | 0 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 3 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 14 | 0 to 21 | 0, 2, 22 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 16.5 | 10 to 24 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 5 | 3 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 3 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Sea Peoples | 1 | 8 | 1 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Babylonians | 7 | 5 | 0 to 11 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Hittites | 9 | 1 | 0 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Assyrians | 6 | 6.5 | 0 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Egyptians | 13 | 12 | 6 to 16 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Minor Powers | 7 | 4 | 3 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 44.5 | 42 to 51 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 27.5 | 22 to 33 | 3, 21, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 38 | 33 to 42 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 33 | 26 to 37 | 20, 4, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 31 | 25 to 36 | 17, 7, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 3 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 32 | 23 to 41 | 17, 7, 0 |
| Alexander the Great: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 8 | 7 to 13 | 0, 0, 24 |
| Alexander the Great: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 0 | 0 to 8 | 0, 0, 24 |
| Alexander the Great: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 22 | 13 to 29 | 16, 7, 1 |
| Hannibal: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 15 to 23 | 0, 0, 24 |
| Hannibal: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Carthaginians | 12 | 15 | 14 to 17 | 0, 0, 24 |
| Hannibal: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 20 | 15 to 29 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 13 | 11 to 16 | 0, 14, 10 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 1 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 6.5 | 3 to 8 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 14 | 0, 4, 20 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 10 | 8 to 14 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 0 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 1 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 11 to 15 | 0, 10, 14 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Syrian Legions | 2 | 4 | 2 to 6 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 2 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Egyptians | 9 | 10 | 9 to 11 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 7 to 8 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 2 to 3 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 14 | 13 to 15 | 0, 24, 0 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 12 | 4 to 21 | 0, 8, 16 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 8.5 | 3 to 14 | 0, 6, 18 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 13 | 0, 2, 22 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 11 | 8 to 19 | 0, 7, 17 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 5 | 4 to 12 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 1 to 4 | 0, 0, 24 |
| Constantine: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 16 | 11 to 19 | 23, 1, 0 |
| Constantine: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 19 | 16 to 20 | 24, 0, 0 |
| Constantine: the original's for the Western Dyarchy, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 23 | 19 to 30 | 24, 0, 0 |
| The Fall of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 30.5 | 11 to 40 | 2, 8, 14 |
| The Fall of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | West Romans | 35 | 20.5 | 11 to 29 | 0, 0, 24 |
| The Fall of Rome: the original's for the West Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | West Romans | 35 | 52 | 45 to 61 | 24, 0, 0 |
| The Fall of Rome, the West Romans' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 30.5 | 11 to 40 | 2, 8, 14 |
| The Fall of Rome, the West Romans' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | West Romans | 35 | 20.5 | 11 to 29 | 0, 0, 24 |
| The Fall of Rome, the West Romans' version: the original's for the West Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | West Romans | 35 | 52 | 45 to 61 | 24, 0, 0 |
| The Fall of Rome, the Byzantines' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Byzantines | 31 | 32 | 2 to 42 | 0, 7, 17 |
| The Fall of Rome, the Byzantines' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Byzantines | 31 | 32 | 28 to 45 | 0, 5, 19 |
| The Fall of Rome, the Byzantines' version: the original's for the Byzantines, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Byzantines | 31 | 56 | 49 to 61 | 24, 0, 0 |
| The Fall of Rome, the Huns' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Huns | 8 | 10.5 | 0 to 35 | 0, 0, 24 |
| The Fall of Rome, the Huns' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Huns | 8 | 8.5 | 4 to 12 | 0, 0, 24 |
| The Fall of Rome, the Huns' version: the original's for the Huns, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Huns | 8 | 77.5 | 65 to 84 | 24, 0, 0 |
| The Fall of Rome, the Vandals' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Vandals | 6 | 8 | 6 to 11 | 0, 0, 24 |
| The Fall of Rome, the Vandals' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Vandals | 6 | 11 | 7 to 19 | 5, 5, 14 |
| The Fall of Rome, the Vandals' version: the original's for the Vandals, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Vandals | 6 | 25 | 16 to 39 | 24, 0, 0 |
| The Fall of Rome, the Visigoths' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Visigoths | 5 | 4 | 2 to 7 | 0, 0, 24 |
| The Fall of Rome, the Visigoths' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Visigoths | 5 | 5.5 | 2 to 10 | 0, 1, 23 |
| The Fall of Rome, the Visigoths' version: the original's for the Visigoths, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Visigoths | 5 | 12 | 7 to 19 | 10, 8, 6 |
| The Fall of Rome, the Francs' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Francs | 5 | 3 | 0 to 8 | 0, 0, 24 |
| The Fall of Rome, the Francs' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Francs | 5 | 4 | 0 to 7 | 0, 0, 24 |
| The Fall of Rome, the Francs' version: the original's for the Francs, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Francs | 5 | 16 | 9 to 27 | 13, 3, 8 |
| The Fall of Rome, the Anglo-Saxons' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 3 | 0 to 4 | 0, 0, 24 |
| The Fall of Rome, the Anglo-Saxons' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 4.5 | 3 to 11 | 0, 1, 23 |
| The Fall of Rome, the Anglo-Saxons' version: the original's for the Anglo-Saxons, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 10.5 | 3 to 23 | 8, 5, 11 |
| Jihad, the Rise of Islam: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Byzantines | 19 | 26 | 17 to 36 | 23, 0, 1 |
| Jihad, the Rise of Islam: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Byzantines | 19 | 21 | 12 to 28 | 16, 2, 6 |
| Jihad, the Rise of Islam: the original's for the Byzantines, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Byzantines | 19 | 53 | 49 to 55 | 24, 0, 0 |
| The Crusades: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 0 | 0 to 31 | 0, 1, 23 |
| The Crusades: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 27 | 0 to 38 | 3, 5, 16 |
| The Crusades: the original's for the Seljuk Turks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 50 | 46 to 52 | 24, 0, 0 |
| The Spanish Armada: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish | 6 | 10 | 2 to 18 | 6, 3, 15 |
| The Spanish Armada: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish | 6 | 7 | 5 to 8 | 0, 0, 24 |
| The Spanish Armada: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Spanish | 6 | 19 | 13 to 24 | 24, 0, 0 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Imperials | 33 | 28.5 | 17 to 42 | 0, 2, 22 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Danish | 22 | 18.5 | 0 to 27 | 0, 0, 24 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 6 | 18.5 | 14 to 31 | 0, 0, 24 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish | 46 | 39 | 31 to 51 | 5, 16, 3 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Swedish | 24 | 43 | 30 to 71 | 11, 7, 6 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Polish | 40 | 34 | 24 to 40 | 0, 9, 15 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Protestants | 36 | 33 | 12 to 47 | 1, 4, 19 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Imperials | 33 | 17.5 | 11 to 27 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Danish | 22 | 31 | 24 to 41 | 0, 6, 18 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 6 | 13.5 | 5 to 24 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish | 46 | 31 | 21 to 39 | 0, 5, 19 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Swedish | 24 | 9 | 3 to 15 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Polish | 40 | 41 | 32 to 56 | 4, 15, 5 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 9 to 18 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 17 | 14 to 25 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Danish | 22 | 24.5 | 16 to 35 | 0, 0, 24 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 6 | 19.5 | 10 to 27 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 33 | 27 to 42 | 0, 7, 17 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 20 | 12 to 37 | 0, 1, 23 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Polish | 40 | 34 | 27 to 40 | 0, 8, 16 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 3 | 3 to 9 | 0, 0, 24 |
| The American Revolution: the original's AI for all | `original-units-1` |  | 1-24 | 0 | British | 6 | 15 | 11 to 23 | 0, 8, 16 |
| The American Revolution: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | British | 6 | 9.5 | 8 to 12 | 0, 0, 24 |
| The American Revolution: the original's for the British, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | British | 6 | 31 | 25 to 34 | 24, 0, 0 |
| The Age of Napoleon: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 11 | 12 | 10 to 17 | 0, 3, 21 |
| The Age of Napoleon: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 11 | 19 | 6 to 32 | 2, 18, 4 |
| The Age of Napoleon: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 11 | 34.5 | 27 to 39 | 24, 0, 0 |
| Bonaparte II: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 36 | 55.5 | 45 to 69 | 22, 2, 0 |
| Bonaparte II: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 36 | 53 | 40 to 60 | 17, 7, 0 |
| Bonaparte II: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 36 | 82 | 74 to 95 | 24, 0, 0 |
| War of 1812: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Americans | 20 | 0 | 0 to 28 | 4, 0, 20 |
| War of 1812: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Americans | 20 | 25 | 20 to 28 | 15, 8, 1 |
| War of 1812: the original's for the Americans, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Americans | 20 | 0 | 0 to 28 | 7, 0, 17 |
| The American Civil War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Federals | 30 | 30 | 27 to 32 | 0, 0, 24 |
| The American Civil War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Federals | 30 | 32.5 | 29 to 40 | 0, 0, 24 |
| The American Civil War: the original's for the Federals, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Federals | 30 | 47.5 | 44 to 52 | 18, 6, 0 |
| The Boer War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Boers | 14 | 19 | 14 to 23 | 18, 6, 0 |
| The Boer War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Boers | 14 | 15 | 14 to 18 | 1, 23, 0 |
| The Boer War: the original's for the Boers, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Boers | 14 | 26.5 | 21 to 33 | 24, 0, 0 |
| The Great War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 34 | 2 to 41 | 0, 6, 18 |
| The Great War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Central Powers | 23 | 13.5 | 5 to 37 | 0, 0, 24 |
| The Great War: the original's for the Central Powers, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 54 | 44 to 62 | 9, 15, 0 |
| World War II, Europe: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Axis | 16 | 22 | 19 to 23 | 0, 24, 0 |
| World War II, Europe: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Axis | 16 | 22 | 20 to 26 | 0, 24, 0 |
| World War II, Europe: the original's for the Axis, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Axis | 16 | 39.5 | 28 to 46 | 23, 1, 0 |
| The First World War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Germans | 28 | 39 | 29 to 52 | 0, 0, 24 |
| The First World War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Germans | 28 | 30 | 21 to 36 | 0, 0, 24 |
| The First World War: the original's for the Germans, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Germans | 28 | 69 | 60 to 79 | 4, 19, 1 |
| The Falklands War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Argentinians | 0 | 6 | 0 to 9 | 13, 0, 11 |
| The Falklands War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Argentinians | 0 | 9 | 3 to 9 | 23, 0, 1 |
| The Falklands War: the original's for the Argentinians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Argentinians | 0 | 9 | 6 to 9 | 24, 0, 0 |
| Yom Kipur, Day of Treason: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Israelis | 28 | 18.5 | 11 to 25 | 23, 0, 1 |
| Yom Kipur, Day of Treason: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Israelis | 28 | 27 | 21 to 28 | 24, 0, 0 |
| Yom Kipur, Day of Treason: the original's for the Israelis, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Israelis | 28 | 35 | 32 to 35 | 24, 0, 0 |

## See them

[The victories](../../VICTORIES.md) name a game and its command for each. The engine has [a guide by age](https://github.com/diegoami/totengine/blob/main/docs/scenario-guide.md) with a section a scenario.

## Not played enough to say

The Rise of Rome; The Fall of Great Kesh; The Conquest of Britain; The Mongol Horde; The Habsburg Bid for Mastery; Blood and Iron; The Great Game, Russia and England in Central Asia; East Wind, Rain; World War One; Total War; The Alien Invasion; Iron Curtain; Atolon; Zeus; Hidden.
