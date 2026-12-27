# A player program with a plan: the Falklands War as the British

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Can a program that follows a written plan win the Falklands War as the British against the original's AI?

**Answer.** Yes: 24 of 24 on the seeds it was judged on, all decisive, and 23 of 24 on a second set. A seat that only ends its turns loses all 48, each a decisive defeat.

**What counts as success.** Written down and committed before the judged games (engine commit `e1095642`): seeds 1001 to 1024, never run before; each game played straight through once, nothing taken back, the program as committed; a victory, decisive or marginal by the scenario's thresholds, in at least 20 of 24; a crash is a loss. The second set was chosen by another session after the first was in and had no criterion of its own.

**Limits.** One scenario, one side, one opponent. The plan was found by hand on seed 1 and the program made on seeds 2 to 21, so it knows what the scenario brings and when, as a person does who has played it before. The Argentinians' count alone decides here, so a city that is destroyed serves the British as well as one they hold: the program does not guard small cities, and by these thresholds it need not.

**Scenario.** The Falklands War, `Scenario/Falklands/falkland.scn`, the British in the player's seat. **Engine.** Branch `claude/play-to-win`, commit `bd7fcffe`; the engine itself is that of main `32284e61`

## Games

The British against the original's AI, ported. Points are those of the Argentinians, whose objectives decide: the fewer the better.

| Who plays | Seeds | Games | Won | Decisive | Lost | Points of the Argentinians, median | Seeds lost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| the program, judged | 1001-1024 | 24 | 24 | 24 | 0 | 0 |  |
| the program, a second set nobody had looked at | 7001-7024 | 24 | 23 | 23 | 1 | 0 | 7003 |
| a seat that only ends its turns | 1001-1024 | 24 | 0 | 0 | 24 | 9 | all |
| a seat that only ends its turns | 7001-7024 | 24 | 0 | 0 | 24 | 9 | all |

All 96 games were played by the lab session from the committed program; the 24 judged ones came out line for line as the player session had committed them. Both recorded games, the one by hand (seed 1) and the program's seed 1001, end on their boards when their orders are given again.

For comparison, the original's AI in both seats, seeds 1 to 24 of [the wins](../07-wins/README.md): there the Argentinians win 13 of 24 and lose 11.

- [The plan](../../strategies/falklands-british.md)
- [The diary of the game by hand](../../strategies/falklands-british-diary.md)
- [The program](https://github.com/diegoami/totengine/blob/bd7fcffe4271bd233530940f4177338e8581d593/tools/player/falklands.py) and [how it was judged](https://github.com/diegoami/totengine/blob/bd7fcffe4271bd233530940f4177338e8581d593/docs/play/falklands/judged.md)

Play the games again, in a checkout of the commit with `cargo build --release -p totui --example seat` done:

```bash
python3 tools/player/judge.py falklands 1001-1024 out.jsonl
python3 tools/player/judge.py falklands 1001-1024 idle.jsonl --idle
```
