# Macedonian King AI transfer tests

Four successive development revisions, each tested once from turn one on its
own unused seed. Stock seat `ebcf3c06`, Alexander the Great, Macedonian Greeks
(1), King (3), Restless Tribes (2), and `original-units-1` for all six rivals.
The scenario's native settings are Deity (5) with Restless Tribes (2). The
registered outcome was a victory with at least 21/30 by the turn-150 deadline.
No controls were run. These trials do not estimate the win rate of one player.

| Revision | Seed | Peak | Turn 150 | What transferred |
| --- | ---: | ---: | --- | --- |
| v5 | 32101 | 16/30 | Marginal Defeat, 16/30 | Held Tyre from T107 after the Anatolian conquests. |
| v6 | 32102 | 8/30 | Decisive Defeat, 7/30 | Bought Ephesus. Missed Sardis and later lost Ephesus. |
| v7 | 32103 | 17/30 | Marginal Defeat, 16/30 | Held Tyre from T53 and Gaza from T63. Held Pelusium briefly at T102, then lost Pelusium and Gaza. |
| v8 | 32104 | 17/30 | Marginal Defeat, 16/30 | Took Ancyra on T129, then lost it and retook Tyre. |

The hand route on seed 31801 won with 21/30. The AI could reproduce the
opening purchases, the Anatolian advance, and the siege crossing. The furthest
Egyptian advance reached Pelusium. None of these trials captured Memphis.
Egyptian and Persian positions required more protection against retaliation.

The desktop launcher shipped v7 during these trials. Seed 32103 reached the most milestones of
the hand route, and the native launch from the title menu ran it from turn one
and replayed to the same 16/30 result. The terminal board is
`b759d9bf8880d553`. The client shows the last played turn (149) in the map
header when the scenario scores at the turn-150 deadline.

[Later trials, development victory, and desktop script](follow-up/README.md)

[Registration](../../experiments/alexander-king-ai.md) · [Results](runs.json) · [Orders](games/) · [Player and desktop launcher](https://github.com/diegoami/totengine-walkthroughs/tree/ac3f440/campaigns/alexander-prince/king-ai)
