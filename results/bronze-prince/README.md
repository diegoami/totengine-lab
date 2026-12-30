# Ancient Empires 1200 BC • Prince hand games

The best result was **28 of 52 objectives**, two short of marginal victory at turn 150. All other seats used `original-units-1`. Reserve these five development seeds from future judging.

| Seed | Human seat | End turn | Result | Replay board |
| ---: | --- | ---: | --- | --- |
| 20025 | Egyptians (5) | 8 | Resigned | — |
| 20026 | Sea Peoples (1) | 22 | Resigned | — |
| 20027 | Babylonians (2) | 51 | Resigned | — |
| 20101 | Egyptians (5) | 150 | Stalemate, 28/52 | `5facf8210a5e2a5b` |
| 20102 | Egyptians (5) | 150 | Decisive defeat, 8/52 | `63a5d79a8f9ea667` |

On 20101 Egypt kept Rameses home and assembled 15 Chariot IV units at Gaza by turn 61. The push through the Levant left too little time to take two more objectives. On 20102 Egypt attacked on turn 34 and lost Rameses the next turn. Recapturing the Nile cities consumed much of the remaining campaign. The seeds differed, so these games cannot isolate the effect of attack timing.

## Evidence and replay

[Diaries and orders](https://github.com/diegoami/totengine/tree/7f61050bd96b85ad216f5168979d8c4c648434b8/docs/play/bronze-prince) include all five attempts. The first three used engine `2c561d38` and a private copy set to Prince (2) and Villages Only (0). The two completed games used the same levels via seat overrides on engine `c65b3a58de2bfcbdd4664b57ef56ede340f64bb1`. Both replays matched their final boards.

From the ToTEngine checkout with these records, the matching seat built and CIVTOT_HOME pointing to the private installation, run

```sh
python3 tools/player/seat.py replay docs/play/bronze-prince/egypt-20101.orders
python3 tools/player/seat.py replay docs/play/bronze-prince/egypt-20102.orders
```

[Experiment 03](../03-one-seat-wins/README.md) recorded one Egyptian win in 12 for `builtin-2` at Deity with Raging Hordes. The settings differ. No hand game reached 30, so no specialist or matched controls were run.
