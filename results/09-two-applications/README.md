# The same scenario in two applications

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the same sides come out ahead when a scenario is played by the original's AI ported to ToTEngine and by Multiplayer Gold's own AI in the OpenCiv2 lab?

**Answer.** Not played yet.

**What counts as success.** Fixed before a game of the other application was seen by those who count here; ToTEngine's own games were known. Roman Civil Wars was added on 2026-12-27, also before, and the measure made stricter for it. (That project's own notes had reported seeds 1 and 7 of some of these scenarios by then; they were not read for this.) Five scenarios, seeds 1 to 24 in each application, one computer player in all seats. Seventeen sides are compared, those whose objectives decide: a side differs if chance alone is under 0.003 (0.05 shared among seventeen), else no difference is shown, which is not the same as none.

**Limits.** Two things differ at once, the application and its rules on the one side and the AI on the other: ToTEngine plays by Test of Time's rules with the AI of Test of Time, the OpenCiv2 lab reads the same files into Multiplayer Gold's game. A difference does not say which of the two made it. Seeds have nothing in common between applications.

**Scenario.** The Fall of Rome (`FallRome/ROMFALL.scn`), Bronze Age 1200 BC, Constantine, Hannibal, Roman Civil Wars. **Engine.** ToTEngine as in [the wins](../07-wins/README.md); the OpenCiv2 lab: to come

## Side by side

The two applications deal other games from the same seed, so nothing is paired: the distributions are compared.

| Scenario | Civ | Median: ToTEngine, OpenCiv2 lab | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: ToTEngine | OpenCiv2 lab |
| --- | --- | --- | ---: | :---: | ---: | --- | --- |
| The Fall of Rome | not played in both yet | | | | | | |
| Bronze Age, Ancient Empires 1200 BC | not played in both yet | | | | | | |
| Constantine | not played in both yet | | | | | | |
| Hannibal | not played in both yet | | | | | | |
| Roman Civil Wars | not played in both yet | | | | | | |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| The Fall of Rome: ToTEngine | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 30.5 | 11 to 40 | 2, 8, 14 |
| The Fall of Rome: OpenCiv2 lab | `mge-ai` | | 1-24 |  | not played yet | | | | |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2.5 | 0 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 3 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 14 | 0 to 21 | 0, 2, 22 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 16.5 | 10 to 24 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 5 | 3 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 3 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` | | 1-24 |  | not played yet | | | | |
| Constantine: ToTEngine | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 16 | 11 to 19 | 23, 1, 0 |
| Constantine: OpenCiv2 lab | `mge-ai` | | 1-24 |  | not played yet | | | | |
| Hannibal: ToTEngine | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 15 to 23 | 0, 0, 24 |
| Hannibal: OpenCiv2 lab | `mge-ai` | | 1-24 |  | not played yet | | | | |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 13 | 11 to 16 | 0, 14, 10 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 1 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 6.5 | 3 to 8 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 14 | 0, 4, 20 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 10 | 8 to 14 | 0, 1, 23 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 0 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 1 to 4 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` | | 1-24 |  | not played yet | | | | |
