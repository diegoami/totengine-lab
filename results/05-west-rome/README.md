# West Rome with Diplomats

The unchanged [Rome program](https://github.com/diegoami/totengine/blob/fbab9f1d/tools/player/rome.py)
won **16 of 19 completed games**. The owner asked to finalize early. The
[registered](../../experiments/05-west-rome.json) requirement of 18 in 24 remains unresolved.

| West Roman seat | Engine | Seeds | Wins | Mean | Best |
|---|---|---|---:|---:|---:|
| [General baseline, builtin-2](../03-one-seat-wins/README.md) | caf8dbe1 | 1–12 | 0/12 | 17.3 | 27 |
| [Specialized program](rome.jsonl) | fbab9f1d | 20001–20019 | 16/19 | 40.4 | 48 |

Different seeds and engines limit the comparison. Every opponent used original-units-1.
Default ToTPP rules, seat 1, turn 111. Eight decisive wins (42+), eight marginal (37–41),
two stalemates (20006 and 20015 at 36) and one marginal defeat (20009 at 30).
Median 40. The final total varies, so use the scenario verdict.

Four games were deliberately interrupted (20020–20023), 20024 never started.
No observed crashes or hangs. Retire the whole range. The matched original AI, idle
and builtin-2 controls and the proposed practice variation were not played.

The program sells buildings, buys back objectives locally and stages Diplomats at sea.
Seed 20001 went from 31 on turn 109 to 42 at the count. Its replay and that of
20006 reproduced the recorded boards. See the [review](https://github.com/diegoami/totengine/blob/7b7adb2e/docs/play/rome/diary.md#review-of-the-final-turn)
and [orders](https://github.com/diegoami/totengine/blob/7b7adb2e/docs/play/rome/program-seed20001.orders).
With those orders, the installed scenario and fbab9f1d binaries, watch with

```sh
target/release/totplay --replay=docs/play/rome/program-seed20001.orders --film
```
