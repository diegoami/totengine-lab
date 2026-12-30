# Babylon checkpoint development run

One diagnostic rerun of an already studied seed, **no judged games**. The [player](https://github.com/diegoami/totengine/blob/c787a7d9b9d8f454582b741e5fe1cbbb664a537a/tools/player/ae_babylon_dev.py) ran with seat build 7c03ec61 against six original-units-1 rivals in the separate Prince (2) / Roving Bands (1) Babylonian copy with matching events. Its source file was originally Deity (5) / Raging Hordes (3). Use the same staged installation as [the frozen experiment](../ae-babylon/README.md).

Seed 782403 ended on turn 352 with 4/7 objectives and a stalemate, board `940c3c036fa5cb54`. Nineveh fell on T271 versus T290 in the frozen game. The column logged 54 assignments, three opening observations inside the exact muster square, three releases and no observations inside the next checkpoint radius. The logger samples once per turn. The frozen audit also saw intermediate positions after individual orders. These arrival counts cannot be compared directly. Test protection of the road to Nineveh before judging the new policy. An earlier capture alone did not secure the fifth capital.

[Raw judge output](dev.jsonl) and [orders](ae_babylon_dev-782403.orders). Run `python3 tools/player/judge.py ae_babylon_dev 782403 dev.jsonl --orders dev` with the matching seat. Keep this seed out of fresh evaluations.
