# A player program with a plan: the Fall of Rome as the West Romans

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Can a program that follows a written plan win the Fall of Rome as the West Romans against the original's AI?

**Answer.** Yes: 21 of 24 by the rules the scenario asks for, 12 of them decisive, and the other three are stalemates. The original's AI in the same seat wins 4 of the same 24, and a seat that only ends its turns none. By the original's rules, on an older build, the program had won 23 of 24.

**What counts as success.** Written down and committed before each set of games: seeds never used before, each game played straight through once, a crash is a loss, and at least 18 victories of 24, marginal (37 points) or decisive (42). First judgement: seeds 2001 to 2024, committed in `40ec82cc`. Second, by ToTPP's rules: seeds 4001 to 4024, committed in `fa306c09`.

**Limits.** One scenario, one side, one opponent. Nobody has won this scenario by hand here: the plan came from one game played to turn 59 and stopped, and from the program's own test games on seeds 1 to 16 and 77. It rests on buying cities with diplomats and on two rules of the original read in its code and not tried in the running program: what is paid for a dear unit in steps stays paid when the order is changed, and an ally's city bought at the single price ends the alliance. That the first judgement was by the original's rules and not by those the scenario asks for was written down only when four of its games were known.

**Scenario.** The Fall of Rome, `FallRome/ROMFALL.scn`, West Rome in the player's seat, 111 turns. **Engine.** Second judgement: branch `claude/play-to-win`, commit `8dc327c7`, whose engine is that of main `998ce621`. First judgement: commit `33e7b80d`, before the original's AI was corrected, and without ToTPP's rules

## Games

The West Romans against the original's AI, ported. Points are those of the West Romans, whose objectives decide: the more the better.

| Who plays | Rules and opponent | Seeds | Games | Won | Decisive | Stalemate | Lost | Points of the West Romans, median | Lowest to highest | Seeds not won |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| the program, second judgement | by ToTPP's rules, as the scenario asks | 4001-4024 | 24 | 21 | 12 | 3 | 0 | 41.5 | 32 to 54 | 4005, 4021, 4023 |
| the program, first judgement | by the original's rules, against the AI before its correction | 2001-2024 | 24 | 23 | 16 | 1 | 0 | 42.5 | 34 to 48 | 2001 |
| the original's AI | by ToTPP's rules, as the scenario asks | 4001-4024 | 24 | 4 | 2 | 8 | 12 | 31.5 | 6 to 44 | the others |
| a seat that only ends its turns | by ToTPP's rules, as the scenario asks | 4001-4024 | 24 | 0 | 0 | 0 | 24 | 6.5 | 3 to 17 | all |
| a seat that only ends its turns | by the original's rules, against the AI before its correction | 2001-2024 | 24 | 0 | 0 | 0 | 24 | 8.5 | 3 to 18 | all |

Every game was played again by the lab session from the committed programs: all 120, the 24 of the original's AI among them, came out line for line as the player session had committed them. The recorded game (seed 4017, 54 points) ends on its board when its orders are given again.

Of the three games not won the points are 36, 32 and 35, and 37 would have been a victory.

- [The plan](../../strategies/rome-west.md)
- [The diary](../../strategies/rome-west-diary.md)
- [The program](https://github.com/diegoami/totengine/blob/8dc327c70c006b00d61620a0a92fbd4696c2bf73/tools/player/rome.py) and [how it was judged](https://github.com/diegoami/totengine/blob/8dc327c70c006b00d61620a0a92fbd4696c2bf73/docs/play/rome/judged.md)

Play the games again, in a checkout of the commit with `cargo build --release -p totui --example seat` done; 24 games take about 20 minutes on four cores:

```bash
python3 tools/player/judge.py rome 4001-4024 out.jsonl
python3 tools/player/judge.py rome 4001-4024 idle.jsonl --idle
```
