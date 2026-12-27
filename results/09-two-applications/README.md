# The same scenario in two applications

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the same sides come out ahead when a scenario is played by the original's AI ported to ToTEngine and by Multiplayer Gold's own AI in the OpenCiv2 lab?

**Answer.** In four of the five scenarios no side comes out measurably different: West Rome loses most of its games in both applications, the Western Dyarchy wins most of its games in both, Carthage never wins, and in the Bronze Age nobody does. In the Roman Civil Wars four of the seven sides differ, by one to two objectives each: with Multiplayer Gold's AI the Roman Senate and the Parthians hold more, the Syrian and the Cisalpine Legions fewer, and nobody wins in either.

**What counts as success.** Fixed before a game of the other application was seen by those who count here; ToTEngine's own games were known. Roman Civil Wars was added on 2026-12-27, also before, and the measure made stricter for it. (That project's own notes had reported seeds 1 and 7 of some of these scenarios by then; they were not read for this.) Five scenarios, seeds 1 to 24 in each application, one computer player in all seats. Seventeen sides are compared, those whose objectives decide: a side differs if chance alone is under 0.003 (0.05 shared among seventeen), else no difference is shown, which is not the same as none.

**Limits.** Two things differ at once, the application and its rules on the one side and the AI on the other: ToTEngine plays by Test of Time's rules with the AI of Test of Time, the OpenCiv2 lab reads the same files into Multiplayer Gold's game. A difference does not say which of the two made it. Seeds have nothing in common between applications. The four sides that differ are of one scenario, where one side's gain is another's loss, so they are less than four separate findings. The Fall of Rome, the Bronze Age, Constantine and Hannibal ask for rules of the community patch ToTPP (`@COSMIC2`: no stack kills, citizens lost by attacks, movement multipliers and others). The OpenCiv2 lab follows several of these rows (what it leaves out stands in each raw line, `rules_left_out`), ToTEngine none, so a difference in these four may come from there, and one may be hidden by it. The Roman Civil Wars, where the sides differ, ask for none of them. At the commit played here the OpenCiv2 lab also counted the citizens lost by attacks wrongly in the Fall of Rome, the Bronze Age and Constantine; its games of these are being played again, and what is said of them holds for these games only. Where one side's objectives decide, only that side is counted, for the others' verdicts merely mirror it. Where no difference is shown the interval says how large one could still be: for West Rome about five objectives either way.

**Scenario.** The Fall of Rome (`FallRome/ROMFALL.scn`), Bronze Age 1200 BC, Constantine, Hannibal, Roman Civil Wars. **Engine.** ToTEngine commit `6342e1e5`, with the original's AI as it has been since engine pull request 912, played for this comparison. [OpenCiv2 lab](https://github.com/diegoami/openciv2_lab/tree/claude/tot-support/docs/tot-games) commit `46c94e25`, played by that project

## Side by side

The two applications deal other games from the same seed, so nothing is paired: the distributions are compared.

| Scenario | Civ | Median: ToTEngine, OpenCiv2 lab | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: ToTEngine | OpenCiv2 lab |
| --- | --- | --- | ---: | :---: | ---: | --- | --- |
| The Fall of Rome | West Romans | 29, 27.5 | +0.4 | -4.5 to +5.0 | 0.897 | 3, 6, 15 | 0, 8, 16 |
| Bronze Age, Ancient Empires 1200 BC | Sea Peoples | 2, 2 | +0.7 | -1.8 to +3.4 | 0.587 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Babylonians | 0, 3 | -1.7 | -4.8 to +1.4 | 0.319 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Hittites | 0, 0 | +0.8 | -0.5 to +2.4 | 0.427 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Assyrians | 15, 14.5 | +0.8 | -3.2 to +4.9 | 0.703 | 0, 2, 22 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC | Egyptians | 16, 14 | -1.8 | -3.0 to -0.5 | 0.019 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Greeks | 5, 5 | +0.3 | -0.4 to +1.0 | 0.475 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Minor Powers | 2, 2 | -0.3 | -0.8 to +0.2 | 0.378 | 0, 0, 24 | 0, 0, 24 |
| Constantine | Western Dyarchy | 16, 17 | +0.0 | -1.9 to +1.8 | 1.000 | 22, 2, 0 | 19, 4, 1 |
| Hannibal | Carthaginians | 18, 17 | -1.3 | -2.5 to +0.0 | 0.065 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Roman Senate | 13, 15 | +1.9 | +1.3 to +2.5 | under 0.001 | 0, 13, 11 | 0, 24, 0 |
| Roman Civil Wars | Syrian Legions | 2, 1 | -1.4 | -2.0 to -0.8 | under 0.001 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Gauls | 5, 5 | +1.0 | +0.0 to +2.1 | 0.075 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Egyptians | 11, 11 | -0.6 | -1.4 to +0.1 | 0.127 | 0, 2, 22 | 0, 0, 24 |
| Roman Civil Wars | Parthians | 9, 11 | +1.8 | +0.9 to +2.7 | under 0.001 | 0, 0, 24 | 0, 6, 18 |
| Roman Civil Wars | Spanish Legions | 0.5, 4 | +1.1 | +0.1 to +2.0 | 0.054 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Cisalpine Legions | 2, 0 | -1.9 | -2.3 to -1.6 | under 0.001 | 0, 0, 24 | 0, 0, 24 |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| The Fall of Rome: ToTEngine | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 29 | 11 to 47 | 3, 6, 15 |
| The Fall of Rome: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | West Romans | 35 | 27.5 | 12 to 36 | 0, 8, 16 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 0 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 6 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 15 | 0 to 23 | 0, 2, 22 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 16 | 11 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 5 | 4 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 1 to 18 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Babylonians | 7 | 3 | 0 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Assyrians | 6 | 14.5 | 0 to 21 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Egyptians | 13 | 14 | 10 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Greeks | 4 | 5 | 3 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 4 | 0, 0, 24 |
| Constantine: ToTEngine | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 16 | 9 to 19 | 22, 2, 0 |
| Constantine: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Western Dyarchy | 21 | 17 | 6 to 21 | 19, 4, 1 |
| Hannibal: ToTEngine | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 17 to 24 | 0, 0, 24 |
| Hannibal: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Carthaginians | 12 | 17 | 13 to 23 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 13 | 11 to 14 | 0, 13, 11 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 0 to 7 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 5 | 3 to 8 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 13 | 0, 2, 22 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 9 | 8 to 12 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 0.5 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 1 to 5 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Roman Senate | 13 | 15 | 13 to 18 | 0, 24, 0 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Syrian Legions | 2 | 1 | 0 to 2 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Gauls | 3 | 5 | 4 to 10 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Egyptians | 9 | 11 | 6 to 12 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Parthians | 7 | 11 | 9 to 16 | 0, 6, 18 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Cisalpine Legions | 2 | 0 | 0 to 1 | 0, 0, 24 |

The OpenCiv2 lab's lines are kept as that project wrote them ([its own page](https://github.com/diegoami/openciv2_lab/blob/179a2650096106aab2871a38ff9830ed18cf8dce/docs/tot-games/README.md)). Every one of the 240 games reached the scenario's last turn, none is faulty, and both applications count the same objectives for every side at the start.
