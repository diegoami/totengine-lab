# Ancient Empires 3500 BC — Babylon, seat 2

**Failed, 0 wins in 24 games.** The [advance criterion](../../experiments/ae-babylon.md) required one deadline victory with at least five capitals on turn 352. The [hand game](https://github.com/diegoami/totengine/tree/main/docs/play/ae3500-hand) won with five on seed 20030. It preceded development and is excluded here.

Prince (2) and Roving Bands (1), separate Babylon copy with matching events, six original-units-1 rivals. Each arm used all 24 seeds from 782401 through 782424 exactly once. The [frozen program](https://github.com/diegoami/totengine/blob/828d221bc5c83950f501a00389de8241b99c13e6/tools/player/ae_babylon.py) adds only the player to the de153e9b engine build.

| Raw arm | Wins | 0 capitals | 1 | 2 | 3 | 4 | Early, no verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Program](program.jsonl) | 0/24 | 1 | 10 | 9 | 0 | 1 | 3 |
| [Idle](idle.jsonl) | 0/24 | 0 | 16 | 0 | 0 | 0 | 8 |
| [Original AI](original.jsonl) | 0/24 | 9 | 15 | 0 | 0 | 0 | 0 |

All 72 records are present. Early games count as losses. [Summary](summary.json) uses own for the two judge.py arms and end[2] for the arena arm, where all verdict[2] values were 4 and all gaps were zero. [Program](program/) and [idle](idle/) order files share the judge's player filename prefix. Their directories identify the arm.

The historical [experiment 04](../04-one-seat-wins/README.md) builtin-2 Babylon baseline remains 0/12, mean final capitals 0.2. It used Deity / Raging Hordes, seeds 1–12 and engine caf8dbe1. Keep this comparison separate from the matched controls.

## What happened

The program took a foreign capital in 14 games. It finished with one stalemate, nine marginal defeats and eleven decisive defeats. GameOver ended seeds 782401, 782402 and 782409 on turns 342, 317 and 289. The [attempt diary](https://github.com/diegoami/totengine/blob/main/docs/play/ae3500-hand/diary.md#frozen-program-on-fresh-seeds) gives the first capture turns.

On [782403](program/ae_babylon-782403.orders), the program reached 24 towns by turn 140, then took Ecbatana on 207, Memphis on 209 and Nineveh on 290. Replay confirmed 4/7 and a stalemate on board `3f2c0f3f37ae01ac`. It assigned 54 units toward Hattusas but recorded no move into the capital. Only 782415 recorded a direct move there. No game took it. The assignment counter cannot measure how many units reached the front.
