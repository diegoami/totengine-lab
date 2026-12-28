# A player program with a plan: the Falklands War as the British

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Can a program that follows a written plan win the Falklands War as the British against the original's AI?

**Answer.** Yes: 24 of 24 on the seeds it was judged on, all decisive, and 23 of 24 on a second set. The original's AI was then corrected and plays other games; the same program wins 24 of 24 and 23 of 24 against it as well, on the judged seeds and on fresh ones. A seat that only ends its turns loses all 96, each a decisive defeat.

**What counts as success.** Written down and committed before the judged games (engine commit `e1095642`): seeds 1001 to 1024, never run before; each game played straight through once, nothing taken back, the program as committed; a victory, decisive or marginal by the scenario's thresholds, in at least 20 of 24; a crash is a loss. The later sets were chosen by others after the first was in and had no criterion of their own; the program is the same in all.

**Limits.** One scenario, one side, one opponent. The plan was found by hand on seed 1 and the program made on seeds 2 to 21, so it knows what the scenario brings and when, as a person does who has played it before. The Argentinians' count alone decides here, so a city that is destroyed serves the British as well as one they hold: the program does not guard small cities, and by these thresholds it need not.

**Scenario.** The Falklands War, `Scenario/Falklands/falkland.scn`, the British in the player's seat. **Engine.** Judged on commit `bd7fcffe`, with the original's AI as it was then. The games against the corrected AI: `8841f767`

## Games

The British against the original's AI, ported. Points are those of the Argentinians, whose objectives decide: the fewer the better.

| Who plays | Rules and opponent | Seeds | Games | Won | Decisive | Stalemate | Lost | Points of the Argentinians, median | Lowest to highest | Seeds not won |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| the program, the judged seeds again | the corrected AI | 1001-1024 | 24 | 24 | 23 | 0 | 0 | 0 | 0 to 3 |  |
| the program, a third set nobody had looked at | the corrected AI | 8001-8024 | 24 | 23 | 21 | 0 | 1 | 0 | 0 to 9 | 8014 |
| the program, judged | the AI before its correction | 1001-1024 | 24 | 24 | 24 | 0 | 0 | 0 | 0 to 0 |  |
| the program, a second set nobody had looked at | the AI before its correction | 7001-7024 | 24 | 23 | 23 | 0 | 1 | 0 | 0 to 6 | 7003 |
| the original's AI | the corrected AI | 1001-1024 | 24 | 11 | 11 | 0 | 13 | 6 | 0 to 9 | the others |
| the original's AI | the corrected AI | 8001-8024 | 24 | 10 | 8 | 0 | 14 | 6 | 0 to 9 | the others |
| a seat that only ends its turns | the corrected AI | 1001-1024 | 24 | 0 | 0 | 0 | 24 | 9 | 9 to 9 | all |
| a seat that only ends its turns | the corrected AI | 8001-8024 | 24 | 0 | 0 | 0 | 24 | 9 | 9 to 9 | all |
| a seat that only ends its turns | the AI before its correction | 1001-1024 | 24 | 0 | 0 | 0 | 24 | 9 | 9 to 9 | all |
| a seat that only ends its turns | the AI before its correction | 7001-7024 | 24 | 0 | 0 | 0 | 24 | 9 | 9 to 9 | all |

All games were played by the lab session from the committed program; the 24 judged ones came out line for line as the player session had committed them. The recorded game of the program (seed 1001) ends on its board on the commit above, and the one won by hand (seed 1) on `4e8d53db`, a build with the earlier AI that can show it too.

The original's AI in the British seat wins 21 of 48 games on the same seeds; in six of them it took Buenos Aires, and an event of the scenario then removed the Argentinians before the last turn.

- [The plan](../../strategies/falklands-british.md)
- [The diary of the game by hand](../../strategies/falklands-british-diary.md)
- [The program](https://github.com/diegoami/totengine/blob/bd7fcffe4271bd233530940f4177338e8581d593/tools/player/falklands.py) and [how it was judged](https://github.com/diegoami/totengine/blob/bd7fcffe4271bd233530940f4177338e8581d593/docs/play/falklands/judged.md)

Play the games again, in a checkout of the commit with `cargo build --release -p totui --example seat` done:

```bash
python3 tools/player/judge.py falklands 1001-1024 out.jsonl
python3 tools/player/judge.py falklands 1001-1024 idle.jsonl --idle
```
