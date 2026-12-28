# Which parts of West Rome's plan carry its wins?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Which parts of the plan that wins the Fall of Rome as the West Romans carry the wins?

**Answer.** Money, and buying back lost cities with it. Without selling buildings the program wins none of 12 games, without buying back one, without paying in steps four, against nine with the whole plan. The last days and peace bring less. Buying the Huns' cities early, which the plan calls the most important thing after the money, shows no difference here.

**What counts as success.** None was fixed: this is a look, to decide what to build into a character, and no judgement.

**Limits.** Twelve games a line, so a part worth less than about five points could go unseen. The parts lean on each other: without the sales there is nothing to buy with, and gold not spent on the Huns is spent elsewhere. Without the part of the Huns, what they had taken from West Rome was still bought back. What a part is worth to this program is not what it would be worth to another player.

**Scenario.** The Fall of Rome, `FallRome/ROMFALL.scn`, West Rome's seat, ToTPP's rules on, seeds 5001 to 5012, never used before. **Engine.** Commit `8dc327c7`, whose engine is that of main `998ce621`; the parts were left out by overriding the functions of `tools/player/rome.py` that hold them

## One part left out at a time

| Left out | Won | Median points | Lowest to highest | Mean difference | Better, worse | Chance alone |
| --- | ---: | ---: | --- | ---: | :---: | ---: |
| nothing | 9 of 12 | 43 | 35 to 58 |  | |  |
| selling buildings | 0 of 12 | 19.5 | 9 to 28 | -24.3 | 0, 12 | 0.0005 |
| buying back what is lost | 1 of 12 | 25.5 | 13 to 38 | -16.9 | 1, 11 | 0.0010 |
| paying for a dear unit in steps | 4 of 12 | 33.5 | 10 to 39 | -12.9 | 0, 12 | 0.0005 |
| the last days: the fleet, the envoys who wait near friends, the closing sale | 7 of 12 | 37.5 | 25 to 43 | -6.1 | 0, 11 | 0.0010 |
| peace whenever it is offered | 5 of 12 | 36 | 17 to 50 | -5.6 | 3, 9 | 0.0186 |
| buying the Huns' own cities in the first turns | 8 of 12 | 41 | 29 to 52 | -2.8 | 4, 7 | 0.2461 |
| *the original's AI in the seat instead* | 1 of 12 | 31.5 | 13 to 42 | | | |
