# The same scenario in two applications

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Do the same sides come out ahead when a scenario is played by the original's AI ported to ToTEngine and by Multiplayer Gold's own AI in the OpenCiv2 lab?

**Answer.** As far as 24 games a side show it, yes: none of the seventeen sides comes out measurably different by the measure fixed before. In both applications West Rome loses more games than it wins, the Western Dyarchy wins 22 of 24, and Carthage never wins; nobody wins the Bronze Age or the Roman Civil Wars. It was not so at first. In an earlier set five sides differed, four of them in the Roman Civil Wars. That led to faults on both sides: ToTEngine had ordered the generals of that scenario by its own AI instead of the original's, and broken treaties with it, and the OpenCiv2 lab had let a square with an airbase yield what a city's does. Both were put right after the original's code and rules, not after this table, and all games played again.

**What counts as success.** Fixed before a game of the other application was seen by those who count here; ToTEngine's own games were known. Roman Civil Wars was added on 2026-12-27, also before, and the measure made stricter for it. (That project's own notes had reported seeds 1 and 7 of some of these scenarios by then; they were not read for this.) Five scenarios, seeds 1 to 24 in each application, one computer player in all seats. Seventeen sides are compared, those whose objectives decide: a side differs if chance alone is under 0.003 (0.05 shared among seventeen), else no difference is shown, which is not the same as none. Every later set of games is judged by the same measure. Chance was first estimated by 10,000 random draws and is counted exactly since these games came in, because the Greeks of an earlier set lay at the limit: the draws gave 0.0033, the count 0.0025.

**Limits.** No difference shown is not the same as none: the intervals say how large one could still be, for West Rome up to eight objectives, for an Assyrian or a Babylonian about four or five. West Rome comes closest among the large ones, 4.2 objectives more in ToTEngine with chance alone 0.054. The same seeds were used before and after the corrections, but seeds have nothing in common between applications, and no correction was chosen by its effect on these figures. ToTEngine plays by Test of Time's rules with the AI of Test of Time, the OpenCiv2 lab reads the same files into Multiplayer Gold's game: that they agree says that the two agree, not that the original game would play so. The Fall of Rome, the Bronze Age, Constantine and Hannibal ask for rules of the community patch ToTPP (`@COSMIC2`); ToTEngine follows every one of theirs that changes play, and the Roman Civil Wars ask for none. Earlier sets are kept and counted no more: `first/`, the OpenCiv2 lab's with a wrong reading of the citizens lost, and `second/`, both sides before the corrections. Where one side's objectives decide, only that side is counted, for the others' verdicts merely mirror it.

**Scenario.** The Fall of Rome (`FallRome/ROMFALL.scn`), Bronze Age 1200 BC, Constantine, Hannibal, Roman Civil Wars. **Engine.** ToTEngine commit `202235a2`, with ToTPP's rules where a scenario asks for them, and without them for the second table. [OpenCiv2 lab](https://github.com/diegoami/openciv2_lab/tree/claude/tot-support/docs/tot-games) commit `00c98477` for the Roman Civil Wars and Constantine and `4fa35f70` for the other three, which came out the same, game by game, on `00c98477`; played by that project

## Side by side

The two applications deal other games from the same seed, so nothing is paired: the distributions are compared. *Chance alone* counts every way of dealing the games out.

| Scenario | Civ | Median: ToTEngine, OpenCiv2 lab | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: ToTEngine | OpenCiv2 lab |
| --- | --- | --- | ---: | :---: | ---: | --- | --- |
| The Fall of Rome | West Romans | 31, 22.5 | -4.2 | -8.1 to -0.1 | 0.0542 | 1, 10, 13 | 1, 5, 18 |
| Bronze Age, Ancient Empires 1200 BC | Sea Peoples | 5.5, 4.5 | -1.8 | -5.2 to +1.4 | 0.2950 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Babylonians | 1.5, 4 | +0.6 | -2.5 to +3.7 | 0.7342 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Hittites | 0, 0 | +0.2 | -0.4 to +1.0 | 0.6085 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Assyrians | 13.5, 13 | +0.5 | -4.0 to +5.2 | 0.8335 | 0, 3, 21 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC | Egyptians | 18.5, 18 | +0.2 | -1.8 to +2.3 | 0.8715 | 0, 6, 18 | 0, 5, 19 |
| Bronze Age, Ancient Empires 1200 BC | Greeks | 6.5, 7 | -0.0 | -0.9 to +0.9 | 1.0000 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Minor Powers | 2, 2 | +0.0 | -0.6 to +0.6 | 1.0000 | 0, 0, 24 | 0, 0, 24 |
| Constantine | Western Dyarchy | 17, 17 | +0.3 | -1.0 to +1.6 | 0.6738 | 22, 2, 0 | 22, 2, 0 |
| Hannibal | Carthaginians | 18, 17 | -0.9 | -1.8 to -0.0 | 0.0638 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Roman Senate | 15, 14 | +0.1 | -0.6 to +0.8 | 0.9031 | 0, 24, 0 | 0, 24, 0 |
| Roman Civil Wars | Syrian Legions | 2, 1 | -0.5 | -0.9 to -0.1 | 0.0362 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Gauls | 5, 5 | -1.0 | -1.9 to -0.0 | 0.0699 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Egyptians | 11, 11 | +0.8 | -0.1 to +2.0 | 0.1781 | 0, 3, 21 | 0, 0, 24 |
| Roman Civil Wars | Parthians | 10, 10 | -0.3 | -1.5 to +0.8 | 0.6355 | 0, 4, 20 | 0, 2, 22 |
| Roman Civil Wars | Spanish Legions | 4, 4 | +0.6 | -0.1 to +1.4 | 0.1764 | 0, 0, 24 | 0, 0, 24 |
| Roman Civil Wars | Cisalpine Legions | 0, 0 | +0.1 | -0.0 to +0.2 | 0.6085 | 0, 0, 24 | 0, 0, 24 |

## What the patch's rules change in ToTEngine

The same scenarios in ToTEngine without the rules and with them. No measure was fixed for this table, so it is a look and no finding: the Western Dyarchy and the Egyptians may gain a little; nothing is certain.

| Scenario | Civ | Median: without, with the rules | Mean difference | 95 in 100 | Chance alone | Won, stalemate, lost: without | with the rules |
| --- | --- | --- | ---: | :---: | ---: | --- | --- |
| The Fall of Rome | West Romans | 28.5, 31 | +2.3 | -2.0 to +6.6 | 0.3154 | 2, 8, 14 | 1, 10, 13 |
| Bronze Age, Ancient Empires 1200 BC | Sea Peoples | 5.5, 5.5 | +1.6 | -1.4 to +4.8 | 0.3472 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Babylonians | 2.5, 1.5 | -0.6 | -3.7 to +2.5 | 0.7241 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Hittites | 0, 0 | +0.2 | -0.1 to +0.7 | 0.6142 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Assyrians | 12, 13.5 | +0.2 | -4.4 to +4.6 | 0.9294 | 0, 5, 19 | 0, 3, 21 |
| Bronze Age, Ancient Empires 1200 BC | Egyptians | 15, 18.5 | +2.0 | +0.1 to +4.0 | 0.0534 | 0, 0, 24 | 0, 6, 18 |
| Bronze Age, Ancient Empires 1200 BC | Greeks | 6, 6.5 | +0.0 | -0.9 to +0.9 | 1.0000 | 0, 0, 24 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC | Minor Powers | 3, 2 | -0.5 | -1.2 to +0.2 | 0.2091 | 0, 0, 24 | 0, 0, 24 |
| Constantine | Western Dyarchy | 15, 17 | +1.5 | +0.3 to +2.7 | 0.0232 | 22, 2, 0 | 22, 2, 0 |
| Hannibal | Carthaginians | 18, 18 | -0.5 | -1.3 to +0.3 | 0.3450 | 0, 0, 24 | 0, 0, 24 |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| The Fall of Rome: ToTEngine | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 31 | 9 to 37 | 1, 10, 13 |
| The Fall of Rome: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 28.5 | 12 to 39 | 2, 8, 14 |
| The Fall of Rome: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | West Romans | 35 | 22.5 | 14 to 39 | 1, 5, 18 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 5.5 | 1 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 1.5 | 0 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 13.5 | 0 to 26 | 0, 3, 21 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 18.5 | 9 to 22 | 0, 6, 18 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 6.5 | 4 to 10 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 5.5 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 2.5 | 0 to 18 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 12 | 0 to 27 | 0, 5, 19 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 15 | 9 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 6 | 4 to 10 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 3 | 1 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Sea Peoples | 1 | 4.5 | 1 to 20 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Babylonians | 7 | 4 | 0 to 18 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 7 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Assyrians | 6 | 13 | 0 to 29 | 0, 4, 20 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Egyptians | 13 | 18 | 11 to 21 | 0, 5, 19 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Greeks | 4 | 7 | 4 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Minor Powers | 7 | 2 | 1 to 4 | 0, 0, 24 |
| Constantine: ToTEngine | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 17 | 11 to 19 | 22, 2, 0 |
| Constantine: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Western Dyarchy | 21 | 15 | 9 to 18 | 22, 2, 0 |
| Constantine: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Western Dyarchy | 21 | 17 | 8 to 19 | 22, 2, 0 |
| Hannibal: ToTEngine | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 16 to 21 | 0, 0, 24 |
| Hannibal: ToTEngine without the rules | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 17 to 24 | 0, 0, 24 |
| Hannibal: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Carthaginians | 12 | 17 | 14 to 20 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 15 | 13 to 17 | 0, 24, 0 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 0 to 3 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 5 | 4 to 11 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 11 | 1 to 13 | 0, 3, 21 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 10 | 8 to 18 | 0, 4, 20 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 0 to 5 | 0, 0, 24 |
| Roman Civil Wars: ToTEngine | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 0 | 0 to 1 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Roman Senate | 13 | 14 | 13 to 18 | 0, 24, 0 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Syrian Legions | 2 | 1 | 0 to 2 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Gauls | 3 | 5 | 4 to 9 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Egyptians | 9 | 11 | 9 to 12 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Parthians | 7 | 10 | 8 to 13 | 0, 2, 22 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Spanish Legions | 4 | 4 | 0 to 4 | 0, 0, 24 |
| Roman Civil Wars: OpenCiv2 lab | `mge-ai` |  | 1-24 | 0 | Cisalpine Legions | 2 | 0 | 0 to 1 | 0, 0, 24 |

The OpenCiv2 lab's lines are kept as that project wrote them ([its own page](https://github.com/diegoami/openciv2_lab/blob/c89b794626c189132efb415519cb1cc7b17d1d41/docs/tot-games/README.md)). Every one of the 240 games reached the scenario's last turn, none is faulty, and both applications count the same objectives for every side at the start.
