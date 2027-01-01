# King AI winning-version follow-up

Stock seat `ebcf3c06`, Alexander the Great, Macedonian Greeks, King (3),
Restless Tribes (2), and `original-units-1` for all six rivals. The scenario's
native settings are Deity (5) with Restless Tribes (2). All games began on
turn one. A pass requires the engine to report a victory and at least 21/30
objectives at the turn-150 deadline. None of the 14 fresh-seed runs
passed. The best fresh score at the deadline was 17/30.

The revised AI won on the previously used development seed 32103. It held
Ancyra from T97 and Memphis from T101, then retained 21/30 through T150.
The terminal board for the siege-scout revision was `b17528e9cf007f91`.
The same policy retested the former transfer seed 32106 as a development
game and finished at 20/30. It took Memphis but never took Ancyra.

| Unused Alexander seed | Peak | Turn 150 | Engine outcome |
| ---: | ---: | ---: | --- |
| 32105 | 8 | 7 | Decisive Defeat |
| 32106 | 16 | 13 | Marginal Defeat |
| 32107 | 10 | 8 | Decisive Defeat |
| 32108 | 17 | 12 | Marginal Defeat |
| 32109 | 9 | 9 | Decisive Defeat |
| 32110 | 17 | 12 | Marginal Defeat |
| 32111 | 15 | 12 | Marginal Defeat |
| 32112 | 18 | 17 | Stalemate |
| 32113 | 17 | 16 | Marginal Defeat |
| 32114 | 16 | 12 | Marginal Defeat |
| 32115 | 17 | 16 | Marginal Defeat |
| 32116 | 16 | 14 | Marginal Defeat |
| 32117 | 8 | 7 | Decisive Defeat |
| 32118 | 17 | 14 | Marginal Defeat |

Seeds 32105–32107 used successive revisions. Seeds 32108–32111,
32113–32115, and 32116–32118 were three frozen batches. The siege-scout revision tested on seed
32112 reached 18/30 with both Gaza and Ancyra, stalled before Pelusium,
then lost Gaza. The port support revision tested on seeds 32113–32115
did not take Gaza. In each of those games Tyre first held after T78.

An alternate landing let the Sardis expedition recover a blocked opening.
Reassigning troop support made Gaza productive enough to supply the march
toward Pelusium on development seed 32103. The final consolidation moved
siege units inside Memphis and used city-based counterfire around Tyre
and Ancyra. Against the longer Anatolian sieges on the fresh seeds, the
southern timetable remained too slow. The final batch tested immediate
unloading and the southern road landing if Tyre was still contested from
T60. Two games occupied Tyre, neither advanced to Gaza, and the third lost
its Anatolian bridgehead.

To reproduce the development win on the Cloud desktop, open ToTEngine and
choose **Watch Alexander AI (King)** on the title screen or under **Game**.
The launcher uses the archived
development player and prefills seed 32103. A separate stock seat replay
reproduced the 21/30 victory and the same terminal board.

[ToTEngine launcher guide](https://github.com/diegoami/totengine-walkthroughs/tree/c926036/campaigns/alexander-prince/king-ai)

The archived desktop script can also start the game from Terminal.

```sh
/workspace/lab/results/alexander-king-ai/follow-up/development/run-king-development.sh
```

[Development player](development/alexander_king.py) · [Desktop script](development/run-king-development.sh) · [Verified development recording](development/32103.orders)

[Registration](../../../experiments/alexander-king-ai.md) · [Results and player digests](runs.json) · [Replayable orders](games/)
