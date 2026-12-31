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

## What the tests show

In the [16-seed comparison](comparison.json), the original Prince opening held Thebes in 10 games by T10. Keeping one extra phalanx raised that to 11. Keeping a veteran gun instead yielded 10 and eliminated all three Sardis captures. Ordering walls and paying on T5 held Thebes in all 16. The wall policy still held Sardis in only three games. The comparable Warlord opening held Thebes in 16 and Sardis in four. Pella, Athens, Ephesus and Miletus were held at T10 across these arms.

[Registration](https://github.com/diegoami/totengine-lab/commit/aecefde) · [24-pair results](hold.json) · [Stock orders](hold/) · [Protocol](hold.py)

| Measure | Baseline | Pay T5 |
|---|---:|---:|
| Walls present at Thebes T6 | 0 | 24 |
| Median gold T6 | 760.5 | 440.5 |
| Thebes T10 | 14 | 23 |
| Thebes T30 | 13 | 23 |
| Athens and Pella T30 | 24 | 24 |
| Ephesus T30 | 15 | 14 |
| Miletus T30 | 21 | 19 |
| **All five T30** | **8** | **13** |
| Sardis T30 | 3 | 3 |
| Halicarnassus T30 | 16 | 6 |
| Median gold T30 | 481.5 | 340.5 |

Nine pairs improved and four worsened on the primary outcome. The two-sided sign test gave p = 0.26685, above the prespecified 0.01 cutoff. Thebes alone improved substantially, but the original comparison did not establish a reliable improvement across the five cities. Halicarnassus is worth three points, Thebes one. A defense that loses the revolt budget can be expensive in victory points. This test ends at T30 and says nothing direct about deadline success.

All 70 scored script boards matched on replay. The nine eliminations without a board hash returned GameOver at their recorded turns. The four Warlord hand boards matched too. The six [Ancient Empires openings](https://github.com/diegoami/totengine/tree/b442cd40/docs/play/ae-openings) matched T40 gold, city and unit counts.

[Waiting until T6](delay.json) reduced payment to 146 in all 24 cases. All showed walls at T7, but only 18 held Thebes by T30. The original five-city count dropped back to eight. Only five held Halicarnassus. Timing alone did not recover the advantage.

## Financing diagnostic on the same development pairs

Keep the T5 payment and try to replace the 320 spent by selling four markets, in Thebes, Ephesus, Pella and Miletus. Sell each at most once on T6–10, conditional on ownership. Preserve the Athenian market. Compare the five-city measure, Halicarnassus, Sardis and T30 treasury against the same three arms. Examine lost income before taking the policy beyond the opening. This is the last exploratory arm, with no deadline games.

[Financing results](finance.json) · [Decision before play](https://github.com/diegoami/totengine-lab/commit/52b83d9)

All 24 runs spent 320 and raised 320 from the four markets. At T30, 23 held Thebes, 23 Pella, 24 Athens, 20 Miletus and 16 Ephesus. Sixteen held all five. Halicarnassus recovered to 14, Sardis fell to two and median gold was 386.5. Losing markets can reduce future trade income and happiness. A T30 treasury comparison alone cannot isolate that cost. Use [delay.py](delay.py) and [finance.py](finance.py) with the same environment as hold.py to reproduce these follow-ups.

## Decision for the next session

Keep both veteran guns in the Sardis force. Treat the financed wall as a candidate. The earlier intervention with immediate payment had considerable opportunity cost. On previously unused pairs compare the candidate against the unchanged policy to T60. Register all criteria first. Include net tax after upkeep over T10–60, disorder turns, points still held, and healthy guns and loaded ships that actually reach the Tyre coast. Fix a minimum acceptable cash reserve based on observed revolt prices and what one emergency defender costs. Report any seed that loses a home city. A position with a large treasury but no operational fleet fails the transport test.

Separately, inspect the T3 landing at 12,16, counts of surviving attackers on T4 and T5, and an affordable diplomatic alternative before committing the next assault. A single opening does not prove a landing is safe. Resume deadline trials only after the economy, holding force and transport all work in the same openings. Keep the four levels of evidence separate — hand observations, exploratory comparisons, predefined opening checks and a later independent deadline judgment.
