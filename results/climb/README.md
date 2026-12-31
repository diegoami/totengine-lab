# Campaign development and opening diagnostics

Development only. All full runs here are exploratory. Use seeds 31501–31516 again only to compare the opening at Warlord with the existing Prince runs using the same policy 02e64d96. Stop at T11. Compare holdings of all three starting cities, Sardis and Ephesus at T10, as well as catapult counts, treasury and losses. No new full games or judged win rate. Do not select or exclude seeds by outcome.

## Short Prince intervention, planned after inspecting the paired openings

Keep the second phalanx (slot 53) at Thebes on T1 by removing only its initial trip to Athens. Run the same 16 development seeds at Prince until T11. At the start of T10 compare holding Thebes, Athens and all three original cities with the existing Prince runs. Also count original cities plus Ephesus and Sardis to expose any cost elsewhere. A candidate for further study should improve retention of all three without decreasing Athens retention. These are exploratory tests of a local change. No inference about deadline wins.

## Second Prince intervention

The extra phalanx improved T10 Thebes retention from 10 to 11 but left the five-city count at 1. Instead keep veteran gun 52 in Thebes until T11. Drop its own first six turns of orders, keeping the phalanx trip and all other orders. Compare on the same development seeds at T10, with the same measures. A better home defense that costs Sardis needs a separate acquisition plan.

## Third Prince intervention

The gun arm lost all three Sardis captures with no net improvement at Thebes. Thebes begins without City Walls. Keep the two-gun attack and the envoy purchase. Instead order and pay for walls in Thebes after the T5 orders. Record observed walls, treasury, all three home cities, Ephesus, Miletus and Sardis by T10 on the same seeds. Compare with the original Prince runs before trying to extend the horizon. Expect a cost to the revolt budget. No seed exclusions or additional deadline games.

## Prospective opening check on unused seeds 31601–31624

Testing the T5 walls action alone against 02e64d96 on Prince, Restless Tribes, stock seat ebcf3c06 and original-units-1 rivals. Run both arms to the start of T30 on each seed. The primary outcome is simultaneous retention of Pella, Athens, Thebes, Miletus and Ephesus at T30. Count missing, failed or eliminated runs as failures. Also report T10 and T30 Thebes, T30 Sardis, Halicarnassus and treasury. Compare matched wins and losses with a two-sided exact sign test on discordant pairs. Require positive change and p < .01 to call the primary comparison persuasive. Any other signal is exploratory. This is a short test, not a judgment of a program or full scenario. Retire these seeds from subsequent fresh tests.

## Full development record

[All 79 scripted results](runs.json) retain the original judge fields plus batch and player revision. Each has a [recording](games/) named `alexander_convoy-SEED.orders`. All used Alexander the Great, Macedonia 1, native Deity (5) with Restless Tribes (2), difficulty overrides as listed, ebcf3c06 stock seat, original-units-1 rivals. The policy came from the prior Chieftain hand win. The four Warlord hand games are recorded separately in the [software repository](https://github.com/diegoami/totengine/tree/b442cd40/docs/play/campaign-climb). No Warlord hand win. The program was tested up the ladder separately. The hand attempts, T10 checks and T30 pairs are outside these full program counts.

| Batch | Player commit | Level | Development seeds | Won | Best | Change |
|---|---|---|---|---:|---:|---|
| v1 | cedf02c8 | Chieftain | 31201–31203 | 0 | 18 | Transport and assault by live location |
| v2 | 380a82a3 | Chieftain | 31204–31207 | 0 | 18 | More ports, four-gun landings |
| v3 and v3b | 3a0cd126 | Chieftain | 31208–31221 | 2 | 21 | Reserve gold and retain port guards |
| v3w | 3a0cd126 | Warlord | 31401–31416 | 0 | 17 | Same player |
| v4 | 02e64d96 | Warlord | 31417–31426 | 1 | 21 | Coastal Egyptian route and relief via Gaza |
| v4p | 02e64d96 | Prince | 31501–31516 | 0 | 7 | Same player. Eight early exits |
| v5 | 6d5f85a5 | Prince | 31517–31524 | 0 | 7 | Peace, disorder and alternative Sardis approach. One early exit |
| v6 | eb993748 | Prince | 31525–31532 | 0 | 16 | Northern units, counterattacks, defensive spending |

These exploratory runs had neither frozen controls nor a predetermined evaluation threshold. They provide no judged win rate. Do not reuse the seeds for a judgment. Earlier [imitation checks](../assisted-walks/README.md) remain separate. Use the player revision in the table for each variant, not the current copy, and point SEAT at the matching release seat. Example from the software checkout at 02e64d96

```sh
python3 tools/player/judge.py alexander_convoy 31417-31426 out.jsonl --difficulty 1 --orders out
python3 tools/player/seat.py replay /path/to/games/alexander_convoy-31419.orders
```

For the short comparisons use an empty working directory, set PYTHONPATH to the absolute path of tools/player at 02e64d96 and run [opening.py](opening.py) and [hold.py](hold.py). To regenerate [comparison.json](comparison.json), run [compare.py](compare.py) with the recorded games and matched folders present. T10 is the state before issuing that turn's orders. The matched opening files include T10 orders and stop at T11. No partial recording claims a final hash. The extra phalanx, gun and walls tests were sequentially motivated by earlier findings, so the 16 seeds are diagnostic only.

## Exploratory timing follow-up on the now used 31601–31624

The T5 purchase cost 320 gold in median T6 treasury relative to the baseline. This protected Thebes but delayed Halicarnassus. Start City Walls at the same time but defer payment for one production cycle until after T6 orders. Check actual spending, completed walls, T30 Thebes, Miletus, Ephesus, Halicarnassus, Sardis and the original five-city measure. This follow-up reuses the 24 pairs and cannot replace their result. Stop at T30.
