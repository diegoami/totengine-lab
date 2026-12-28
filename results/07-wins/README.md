# Who wins which scenario?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Who wins which scenario, with which computer players?

**Answer.** Mostly the side whose objectives decide, when it alone has the original's AI among ToTEngine's own. In the 26 scenarios searched that have such a side it then wins 477 of 624 games, against 146 with the original's AI for all and 128 with ToTEngine's own for all. It is the best line-up in 21 of them. In Constantine and Yom Kipur another line-up does as well, in War of 1812 ToTEngine's own for all does better, and in Hannibal and World War One nobody wins. Four scenarios judge each side for itself; in one of them, Roman Civil Wars, nobody wins either.

**What counts as success.** A marginal or decisive victory by the scenario's own thresholds, a major objective counting three points as ToTPP counts it. Fixed before play: 24 seeds a line-up, in the order original's AI for all, ToTEngine's own for all, the side whose objectives decide alone with the original's AI (without such a side each in turn).

**Limits.** The game named for a win is the first seed with the best verdict, not a typical one; the share of wins says how likely it is. Scenarios without objectives cannot be won and are not here. In the Fall of Rome (all its versions), the Bronze Age, Constantine and Hannibal the scenario's author also asks for rules of the community patch ToTPP (`@COSMIC2`: no stack kills, citizens lost by attacks, movement multipliers and others), and these games follow them. In Hannibal an event of the author ends the game as lost when Hannibal falls: 9 of 24 games with the original's AI for all and 1 of 24 where it plays Carthage alone. Such a game has no verdict of its own and counts as a decisive defeat.

**Scenario.** The scenarios searched that set objectives: those installed with the two editions, and of the Scenario League. **Engine.** Counted on engine commit `4d5b8244`. Hannibal, the Bronze Age, the Crusades and Roman Civil Wars were counted on `a3dc3a50`, because a later correction changes their games; of each line-up of the other 26 scenarios three seeds were played on both commits, 270 games, and all are the same. Every game that [the victories](../../VICTORIES.md) name was played again on `ed19ae1f` and is the same there. The games kept here before were played on `32284e61`, on older rules; they are in this repository's history

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 5.5 | 0 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 14.5 | 0 to 24 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 17 | 11 to 23 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 6.5 | 4 to 10 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Sea Peoples | 1 | 7 | 1 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Babylonians | 7 | 3.5 | 0 to 12 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Hittites | 9 | 6 | 2 to 12 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Assyrians | 6 | 8.5 | 0 to 11 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Egyptians | 13 | 12 | 10 to 22 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Minor Powers | 7 | 5.5 | 4 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 46 | 42 to 50 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 3 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 3 | 0 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 1 | 1 to 2 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 1 to 7 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 28 | 23 to 31 | 7, 17, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 2 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 12 | 9 to 16 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 3 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 2 to 3 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 1 | 1 to 3 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 2 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 40 | 33 to 42 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 1 | 0 to 6 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 3 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 0 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 33 | 30 to 41 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 8.5 | 2 to 11 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 3 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 2 to 3 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 0 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 2 | 0 to 10 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 3 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 1 | 0 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 31 | 24 to 41 | 20, 4, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 6 | 4 to 10 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 4.5 | 0 to 12 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 5.5 | 0 to 12 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 8.5 | 1 to 12 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 15 | 9 to 21 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 10.5 | 5 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 4 | 3 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2.5 | 1 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 3 | 0 to 11 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 0 | 0 to 6 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 5.5 | 0 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 3 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 31 | 18 to 42 | 13, 10, 1 |
| Alexander the Great: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 8 | 7 to 14 | 0, 0, 24 |
| Alexander the Great: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 0 | 0 to 8 | 0, 0, 24 |
| Alexander the Great: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 22 | 17 to 29 | 15, 9, 0 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Romans | 3 | 3 | 2 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 2 | 1 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 2 | 0 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 5 | 4 to 7 | 0, 24, 0 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 4 | 3 to 5 | 0, 22, 2 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 3 | 2 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Celts | 2 | 2 | 2 to 6 | 0, 1, 23 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Romans | 3 | 0 | 0 to 8 | 0, 4, 20 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Carthaginians | 2 | 5 | 0 to 9 | 2, 13, 9 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 1 | 0, 0, 24 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 0.5 | 0 to 11 | 1, 2, 21 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 0 | 0 to 6 | 0, 4, 20 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1 | 0 to 4 | 0, 2, 22 |
| The Rise of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Celts | 2 | 2 | 0 to 8 | 0, 8, 16 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Romans | 3 | 5 | 2 to 8 | 0, 22, 2 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 3 | 0 to 9 | 1, 9, 14 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 1 | 0, 0, 24 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 2 | 0 to 9 | 1, 4, 19 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 1 | 0 to 5 | 0, 4, 20 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1 | 1 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's for the Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Celts | 2 | 1 | 0 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Romans | 3 | 0 | 0 to 5 | 0, 3, 21 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 9 | 4 to 13 | 15, 9, 0 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 0 | 0 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 2 | 0 to 7 | 0, 3, 21 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1 | 0 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Celts | 2 | 1 | 0 to 5 | 0, 2, 22 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Romans | 3 | 2 | 0 to 6 | 0, 8, 16 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 3 | 0 to 8 | 0, 7, 17 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 4.5 | 1 to 12 | 2, 13, 9 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 1 | 0 to 8 | 0, 4, 20 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 0 | 0 to 4 | 0, 1, 23 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 2 | 1 to 5 | 0, 7, 17 |
| The Rise of Rome: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Celts | 2 | 0 | 0 to 5 | 0, 1, 23 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Romans | 3 | 0 | 0 to 5 | 0, 2, 22 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 1 | 0 to 5 | 0, 4, 20 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 1 | 0, 0, 24 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 12 | 8 to 18 | 22, 2, 0 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 0 | 0 to 1 | 0, 0, 24 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1 | 0 to 5 | 0, 2, 22 |
| The Rise of Rome: the original's for the Ptolemaic Greeks, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Celts | 2 | 0 | 0 to 4 | 0, 1, 23 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Romans | 3 | 2 | 0 to 6 | 0, 6, 18 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 3 | 1 to 5 | 0, 7, 17 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 0 | 0, 0, 24 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 0 | 0 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 7 | 4 to 11 | 5, 19, 0 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1.5 | 0 to 4 | 0, 2, 22 |
| The Rise of Rome: the original's for the Seleucid Greeks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Celts | 2 | 1 | 0 to 3 | 0, 0, 24 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Romans | 3 | 2 | 0 to 4 | 0, 1, 23 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 2 | 1 to 6 | 0, 5, 19 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 0 | 0, 0, 24 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 1.5 | 0 to 5 | 0, 2, 22 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 0 | 0 to 4 | 0, 1, 23 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 8 | 5 to 14 | 7, 17, 0 |
| The Rise of Rome: the original's for the Ind. Greeks and Allies, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Celts | 2 | 0 | 0 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Romans | 3 | 0 | 0 to 5 | 0, 1, 23 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Carthaginians | 2 | 2 | 0 to 5 | 0, 6, 18 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 2 | 0 | 0 to 2 | 0, 0, 24 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Ptolemaic Greeks | 4 | 0 | 0 to 7 | 0, 4, 20 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Seleucid Greeks | 3 | 0 | 0 to 1 | 0, 0, 24 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Ind. Greeks and Allies | 3 | 1 | 0 to 5 | 0, 3, 21 |
| The Rise of Rome: the original's for the Celts, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Celts | 2 | 11.5 | 4 to 17 | 17, 7, 0 |
| Hannibal: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 15 to 20 | 0, 0, 24 |
| Hannibal: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Carthaginians | 12 | 15 | 13 to 17 | 0, 0, 24 |
| Hannibal: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 15 to 22 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 15 | 14 to 16 | 0, 24, 0 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 1 to 3 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 5 | 4 to 11 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 13 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 9 | 8 to 13 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 0 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 0 | 0 to 1 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 11 to 13 | 0, 11, 13 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Syrian Legions | 2 | 3 | 2 to 5 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Egyptians | 9 | 9 | 9 to 11 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 7 to 9 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 2 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 15 | 13 to 18 | 0, 24, 0 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 3 | 2 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 9 | 6 to 10 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 7 to 9 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 4 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Roman Senate, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 1 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 13 | 10 to 14 | 0, 17, 7 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 16 | 8 to 21 | 0, 14, 10 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 3 | 0 to 9 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 0 | 0 to 3 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Syrian Legions, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 2 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 5 to 13 | 0, 6, 18 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 3 | 2 to 6 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 9 | 3 to 15 | 0, 9, 15 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 9.5 | 9 to 11 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 7 to 8 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 0 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Gauls, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 0 | 0 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 12.5 | 10 to 13 | 0, 12, 12 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2.5 | 2 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 3 to 3 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 15 | 0, 5, 19 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 5 to 8 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 4 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 2 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 11 to 15 | 0, 10, 14 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 9 | 3 to 10 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 11 | 8 to 17 | 0, 8, 16 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 3 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Parthians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 2 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 10 to 13 | 0, 6, 18 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 3 | 2 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 2 to 3 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 9 | 9 to 11 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 6 to 9 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 5 | 4 to 7 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Spanish Legions, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 1 | 0 to 2 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 12 | 11 to 13 | 0, 11, 13 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 3 | 2 to 4 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Gauls | 3 | 3 | 1 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 9 | 9 to 11 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Parthians | 7 | 8 | 7 to 8 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 0 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's for the Cisalpine Legions, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 0 to 7 | 0, 0, 24 |
| Constantine: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 17 | 11 to 19 | 22, 2, 0 |
| Constantine: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 21 | 18 to 22 | 24, 0, 0 |
| Constantine: the original's for the Western Dyarchy, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 21 | 18 to 23 | 24, 0, 0 |
| The Fall of Rome: the original's AI for all | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 31 | 11 to 38 | 3, 8, 13 |
| The Fall of Rome: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | West Romans | 35 | 22.5 | 16 to 29 | 0, 0, 24 |
| The Fall of Rome: the original's for the West Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | West Romans | 35 | 46 | 39 to 62 | 24, 0, 0 |
| The Fall of Rome, the West Romans' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 31 | 11 to 38 | 3, 8, 13 |
| The Fall of Rome, the West Romans' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | West Romans | 35 | 22.5 | 16 to 29 | 0, 0, 24 |
| The Fall of Rome, the West Romans' version: the original's for the West Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | West Romans | 35 | 46 | 39 to 62 | 24, 0, 0 |
| The Fall of Rome, the Byzantines' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Byzantines | 31 | 40 | 19 to 46 | 1, 16, 7 |
| The Fall of Rome, the Byzantines' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Byzantines | 31 | 34 | 28 to 39 | 0, 8, 16 |
| The Fall of Rome, the Byzantines' version: the original's for the Byzantines, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Byzantines | 31 | 61.5 | 53 to 68 | 24, 0, 0 |
| The Fall of Rome, the Huns' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Huns | 8 | 2.5 | 0 to 29 | 0, 0, 24 |
| The Fall of Rome, the Huns' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Huns | 8 | 10 | 4 to 16 | 0, 0, 24 |
| The Fall of Rome, the Huns' version: the original's for the Huns, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Huns | 8 | 77 | 53 to 85 | 24, 0, 0 |
| The Fall of Rome, the Vandals' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Vandals | 6 | 9 | 7 to 15 | 3, 1, 20 |
| The Fall of Rome, the Vandals' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Vandals | 6 | 12.5 | 8 to 19 | 10, 3, 11 |
| The Fall of Rome, the Vandals' version: the original's for the Vandals, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Vandals | 6 | 25 | 17 to 39 | 24, 0, 0 |
| The Fall of Rome, the Visigoths' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Visigoths | 5 | 4 | 1 to 8 | 0, 0, 24 |
| The Fall of Rome, the Visigoths' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Visigoths | 5 | 7 | 3 to 11 | 0, 1, 23 |
| The Fall of Rome, the Visigoths' version: the original's for the Visigoths, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Visigoths | 5 | 12 | 7 to 21 | 11, 7, 6 |
| The Fall of Rome, the Francs' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Francs | 5 | 3 | 0 to 7 | 0, 0, 24 |
| The Fall of Rome, the Francs' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Francs | 5 | 4 | 1 to 9 | 0, 0, 24 |
| The Fall of Rome, the Francs' version: the original's for the Francs, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Francs | 5 | 17.5 | 10 to 29 | 15, 7, 2 |
| The Fall of Rome, the Anglo-Saxons' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 3 | 0 to 9 | 0, 0, 24 |
| The Fall of Rome, the Anglo-Saxons' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 4 | 3 to 8 | 0, 0, 24 |
| The Fall of Rome, the Anglo-Saxons' version: the original's for the Anglo-Saxons, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Anglo-Saxons | 0 | 12.5 | 6 to 19 | 13, 6, 5 |
| Jihad, the Rise of Islam: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Byzantines | 19 | 23.5 | 17 to 37 | 21, 2, 1 |
| Jihad, the Rise of Islam: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Byzantines | 19 | 21 | 12 to 28 | 16, 2, 6 |
| Jihad, the Rise of Islam: the original's for the Byzantines, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Byzantines | 19 | 51.5 | 44 to 55 | 24, 0, 0 |
| The Crusades: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 4 | 0 to 31 | 0, 1, 23 |
| The Crusades: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 27 | 0 to 38 | 3, 5, 16 |
| The Crusades: the original's for the Seljuk Turks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 50 | 12 to 52 | 22, 0, 2 |
| The Spanish Armada: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish | 6 | 12.5 | 5 to 19 | 15, 1, 8 |
| The Spanish Armada: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish | 6 | 7 | 5 to 8 | 0, 0, 24 |
| The Spanish Armada: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Spanish | 6 | 19 | 16 to 24 | 24, 0, 0 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Imperials | 33 | 32 | 22 to 42 | 0, 3, 21 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Danish | 22 | 18 | 12 to 27 | 0, 0, 24 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 6 | 19.5 | 10 to 26 | 0, 0, 24 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish | 46 | 39 | 30 to 48 | 3, 17, 4 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Swedish | 24 | 37 | 28 to 55 | 3, 14, 7 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Polish | 40 | 37 | 27 to 46 | 2, 14, 8 |
| The Thirty Years' War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Protestants | 36 | 28 | 21 to 46 | 1, 3, 20 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Imperials | 33 | 19 | 10 to 25 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Danish | 22 | 32 | 23 to 45 | 1, 7, 16 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 6 | 10 | 1 to 29 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Spanish | 46 | 32 | 18 to 49 | 1, 9, 14 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Swedish | 24 | 9 | 2 to 20 | 0, 0, 24 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Polish | 40 | 40.5 | 27 to 60 | 6, 10, 8 |
| The Thirty Years' War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 12 to 21 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 17.5 | 14 to 25 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Danish | 22 | 30.5 | 22 to 47 | 1, 7, 16 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | French | 6 | 16.5 | 8 to 34 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 33 | 25 to 43 | 0, 8, 16 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 8.5 | 3 to 13 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Polish | 40 | 46 | 32 to 57 | 15, 8, 1 |
| The Thirty Years' War: the original's for the Imperials, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 9 to 18 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 17 | 4 to 25 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Danish | 22 | 25.5 | 16 to 38 | 0, 3, 21 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | French | 6 | 11.5 | 2 to 23 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 33 | 25 to 42 | 0, 8, 16 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 18.5 | 3 to 32 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Polish | 40 | 45 | 34 to 56 | 15, 7, 2 |
| The Thirty Years' War: the original's for the Danish, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 9 to 18 | 0, 0, 24 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 23.5 | 14 to 32 | 0, 0, 24 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Danish | 22 | 33 | 22 to 42 | 0, 8, 16 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 6 | 17 | 6 to 28 | 0, 0, 24 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 28.5 | 15 to 41 | 0, 3, 21 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 9 | 4 to 18 | 0, 0, 24 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Polish | 40 | 39 | 28 to 48 | 2, 16, 6 |
| The Thirty Years' War: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 12 to 21 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 20 | 11 to 26 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Danish | 22 | 32.5 | 23 to 47 | 2, 3, 19 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | French | 6 | 23 | 14 to 32 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 33 | 26 to 39 | 0, 8, 16 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 9 | 4 to 14 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Polish | 40 | 42.5 | 23 to 56 | 8, 11, 5 |
| The Thirty Years' War: the original's for the Spanish, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 12 to 15 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 18 | 12 to 27 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Danish | 22 | 23.5 | 15 to 34 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | French | 6 | 11 | 4 to 26 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 33.5 | 20 to 44 | 0, 9, 15 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 24 | 3 to 32 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Polish | 40 | 39.5 | 24 to 53 | 5, 11, 8 |
| The Thirty Years' War: the original's for the Swedish, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 15 | 9 to 18 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 25 | 18 to 34 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Danish | 22 | 37 | 23 to 48 | 4, 9, 11 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | French | 6 | 12.5 | 4 to 29 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 28.5 | 18 to 35 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 10 | 1 to 25 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Polish | 40 | 36 | 31 to 40 | 0, 13, 11 |
| The Thirty Years' War: the original's for the Polish, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 18 | 12 to 24 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Imperials | 33 | 17.5 | 9 to 32 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Danish | 22 | 32.5 | 23 to 43 | 0, 7, 17 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | French | 6 | 22 | 4 to 36 | 0, 2, 22 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Spanish | 46 | 28 | 15 to 45 | 1, 3, 20 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Swedish | 24 | 8 | 1 to 15 | 0, 0, 24 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Polish | 40 | 39 | 32 to 49 | 5, 14, 5 |
| The Thirty Years' War: the original's for the Protestants, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Protestants | 36 | 6 | 3 to 15 | 0, 0, 24 |
| The American Revolution: the original's AI for all | `original-units-1` |  | 1-24 | 0 | British | 6 | 16 | 6 to 29 | 1, 11, 12 |
| The American Revolution: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | British | 6 | 9.5 | 8 to 12 | 0, 0, 24 |
| The American Revolution: the original's for the British, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | British | 6 | 29 | 25 to 34 | 24, 0, 0 |
| The Age of Napoleon: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 11 | 12.5 | 10 to 16 | 0, 2, 22 |
| The Age of Napoleon: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 11 | 19 | 6 to 32 | 2, 18, 4 |
| The Age of Napoleon: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 11 | 33 | 27 to 38 | 24, 0, 0 |
| Bonaparte II: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 36 | 53 | 41 to 66 | 17, 7, 0 |
| Bonaparte II: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 36 | 48 | 37 to 60 | 10, 14, 0 |
| Bonaparte II: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 36 | 87 | 72 to 97 | 24, 0, 0 |
| War of 1812: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Americans | 20 | 0 | 0 to 28 | 6, 1, 17 |
| War of 1812: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Americans | 20 | 25 | 20 to 28 | 15, 8, 1 |
| War of 1812: the original's for the Americans, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Americans | 20 | 0 | 0 to 28 | 5, 0, 19 |
| The American Civil War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Federals | 30 | 30 | 30 to 34 | 0, 0, 24 |
| The American Civil War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Federals | 30 | 32.5 | 29 to 40 | 0, 0, 24 |
| The American Civil War: the original's for the Federals, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Federals | 30 | 48 | 43 to 51 | 19, 5, 0 |
| The Boer War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Boers | 14 | 20 | 14 to 23 | 19, 5, 0 |
| The Boer War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Boers | 14 | 15 | 14 to 18 | 1, 23, 0 |
| The Boer War: the original's for the Boers, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Boers | 14 | 30 | 21 to 33 | 24, 0, 0 |
| The Great War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 33 | 1 to 40 | 0, 3, 21 |
| The Great War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Central Powers | 23 | 13.5 | 5 to 37 | 0, 0, 24 |
| The Great War: the original's for the Central Powers, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 55.5 | 50 to 62 | 17, 7, 0 |
| World War II, Europe: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Axis | 16 | 21 | 19 to 24 | 0, 24, 0 |
| World War II, Europe: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Axis | 16 | 22 | 20 to 26 | 0, 24, 0 |
| World War II, Europe: the original's for the Axis, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Axis | 16 | 39 | 25 to 45 | 20, 4, 0 |
| The First World War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Germans | 28 | 33 | 29 to 44 | 0, 0, 24 |
| The First World War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Germans | 28 | 34 | 22 to 42 | 0, 0, 24 |
| The First World War: the original's for the Germans, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Germans | 28 | 68 | 61 to 83 | 4, 20, 0 |
| World War One: the original's AI for all | `original-units-1` |  | 1-24 | 0 | German Empire | 22 | 26 | 22 to 30 | 0, 0, 24 |
| World War One: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | German Empire | 22 | 22 | 17 to 29 | 0, 0, 24 |
| World War One: the original's for the German Empire, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | German Empire | 22 | 58.5 | 42 to 71 | 0, 9, 15 |
| The Falklands War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Argentinians | 0 | 4.5 | 0 to 9 | 12, 0, 12 |
| The Falklands War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Argentinians | 0 | 9 | 3 to 9 | 23, 0, 1 |
| The Falklands War: the original's for the Argentinians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Argentinians | 0 | 9 | 6 to 9 | 24, 0, 0 |
| Yom Kipur, Day of Treason: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Israelis | 28 | 20 | 13 to 25 | 23, 0, 1 |
| Yom Kipur, Day of Treason: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Israelis | 28 | 27 | 21 to 28 | 24, 0, 0 |
| Yom Kipur, Day of Treason: the original's for the Israelis, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Israelis | 28 | 35 | 28 to 35 | 24, 0, 0 |

## See them

[The victories](../../VICTORIES.md) name a game and its command for each. The engine has [a guide by age](https://github.com/diegoami/totengine/blob/main/docs/scenario-guide.md) with a section a scenario.

## Not played enough to say

The Fall of Great Kesh; The Conquest of Britain; The Mongol Horde; The Habsburg Bid for Mastery; Blood and Iron; The Great Game, Russia and England in Central Asia; East Wind, Rain; Total War; The Alien Invasion; Iron Curtain; Atolon; Zeus; Hidden.
