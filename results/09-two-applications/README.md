# The same scenario in two applications

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the same sides come out ahead when a scenario is played by the original's AI ported to ToTEngine and by Multiplayer Gold's own AI in the OpenCiv2 lab?

**Answer.** In three of the five scenarios no side comes out measurably different: West Rome loses most of its games in both applications, the Western Dyarchy wins 22 of 24 in both, and Carthage never wins. Five sides differ, four of the seven in the Roman Civil Wars and the Greeks in the Bronze Age, by one to two objectives each, and in those two scenarios nobody wins in either application.

**What counts as success.** Fixed before a game of the other application was seen by those who count here; ToTEngine's own games were known. Roman Civil Wars was added on 2026-12-27, also before, and the measure made stricter for it. (That project's own notes had reported seeds 1 and 7 of some of these scenarios by then; they were not read for this.) Five scenarios, seeds 1 to 24 in each application, one computer player in all seats. Seventeen sides are compared, those whose objectives decide: a side differs if chance alone is under 0.003 (0.05 shared among seventeen), else no difference is shown, which is not the same as none. The OpenCiv2 lab's second set of games is judged by the same measure.

**Limits.** Two things differ at once, the application and its rules on the one side and the AI on the other: ToTEngine plays by Test of Time's rules with the AI of Test of Time, the OpenCiv2 lab reads the same files into Multiplayer Gold's game. A difference does not say which of the two made it. Seeds have nothing in common between applications. Four of the sides that differ are of one scenario, where one side's gain is another's loss, so they are less than four separate findings. The Fall of Rome, the Bronze Age, Constantine and Hannibal ask for rules of the community patch ToTPP (`@COSMIC2`: no stack kills, citizens lost by attacks, movement multipliers and others). The OpenCiv2 lab plays these four with them and ToTEngine without; ToTEngine's games are played again when it has them. So a difference in these four may come from there, the Greeks' above all, and one may be hidden by it. The Roman Civil Wars ask for none of them. The OpenCiv2 lab had first played four of the scenarios with a wrong reading of the citizens lost; those games are kept in `first/`, counted no more, and with them only the four sides of the Roman Civil Wars differed. Where one side's objectives decide, only that side is counted, for the others' verdicts merely mirror it. Where no difference is shown the interval says how large one could still be: for West Rome about six objectives one way and three the other.

**Scenario.** The Fall of Rome (`FallRome/ROMFALL.scn`), Bronze Age 1200 BC, Constantine, Hannibal, Roman Civil Wars. **Engine.** ToTEngine commit `6342e1e5`, with the original's AI as it has been since engine pull request 912, played for this comparison. [OpenCiv2 lab](https://github.com/diegoami/openciv2_lab/tree/claude/tot-support/docs/tot-games) commit `4fa35f70`, played by that project

## Side by side

The two applications deal other games from the same seed, so nothing is paired: the distributions are compared.

| Scenario | Civ | Median: ToTEngine, OpenCiv2 lab | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: ToTEngine | OpenCiv2 lab |
| --- | --- | --- | ---: | :---: | ---: | --- | --- |
| The Fall of Rome | West Romans | 29, 22.5 | -1.5 | -6.3 to +3.0 | 0.556 | 3, 6, 15 | 1, 5, 18 |
| Bronze Age, Ancient Empires 1200 BC | Sea Peoples | 2, 4.5 | +2.0 | -0.6 to +4.6 | 0.158 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Babylonians | 0, 4 | -0.2 | -3.7 to +3.2 | 0.908 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Hittites | 0, 0 | +0.2 | -0.6 to +1.0 | 0.801 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Assyrians | 15, 13 | +1.0 | -3.5 to +5.8 | 0.683 | 0, 2, 22 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC | Egyptians | 16, 18 | +1.5 | -0.1 to +3.1 | 0.090 | 0, 0, 24 | 0, 5, 19 |
| Bronze Age, Ancient Empires 1200 BC | Greeks | 5, 7 | +1.4 | +0.6 to +2.1 | 0.002 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Minor Powers | 2, 2 | -0.2 | -0.8 to +0.4 | 0.582 | 0, 0, 24 | 0, 0, 24 |
| Constantine | Western Dyarchy | 16, 17 | +0.7 | -0.9 to +2.2 | 0.415 | 22, 2, 0 | 22, 1, 1 |
| Hannibal | Carthaginians | 18, 17 | -1.3 | -2.3 to -0.4 | 0.013 | 0, 0, 24 | 0, 0, 24 |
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
| The Fall of Rome: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | West Romans | 35 | 22.5 | 14 to 39 | 1, 5, 18 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2 | 0 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 0 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 6 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 15 | 0 to 23 | 0, 2, 22 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 16 | 11 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 5 | 4 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Sea Peoples | 1 | 4.5 | 1 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Babylonians | 7 | 4 | 0 to 18 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 7 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Assyrians | 6 | 13 | 0 to 29 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Egyptians | 13 | 18 | 11 to 21 | 0, 5, 19 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Greeks | 4 | 7 | 4 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 4 | 0, 0, 24 |
| Constantine: ToTEngine | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 16 | 9 to 19 | 22, 2, 0 |
| Constantine: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Western Dyarchy | 21 | 17 | 7 to 19 | 22, 1, 1 |
| Hannibal: ToTEngine | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 17 to 24 | 0, 0, 24 |
| Hannibal: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Carthaginians | 12 | 17 | 14 to 20 | 0, 0, 24 |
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

The OpenCiv2 lab's lines are kept as that project wrote them ([its own page](https://github.com/diegoami/openciv2_lab/blob/3ec633c6c96bd1ac8dd97666290004c3505d61d2/docs/tot-games/README.md)). Every one of the 240 games reached the scenario's last turn, none is faulty, and both applications count the same objectives for every side at the start.
