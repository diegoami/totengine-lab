# Which parts of the plan for the Falklands carry its wins?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Which parts of the plan that wins the Falklands War as the British carry the wins?

**Answer.** The aircraft and the landings. Without the one the program wins 5 of 12 games, without the other 7, with the whole plan all 12. Without any other part it still wins 11 or 12.

**What counts as success.** None was fixed: this is a look, to decide what a computer player would have to be taught, and no judgement.

**Limits.** Twelve games a line, and the whole plan wins them all, so a part that is worth little could go unseen. One game of the original's AI (seed 5008) ended before the deadline with only the British left and counts as their conquest.

**Scenario.** The Falklands War, the British seat, seeds 5001 to 5012, never used before. **Engine.** Commit `c6528871`; the parts were left out by overriding the functions of `tools/player/falklands.py` that hold them, the aircraft by refusing their orders

## One part left out at a time

The points are those of the Argentines, which decide: the fewer the better.

| Left out | Won | Median points | Lowest to highest | Mean difference | Better, worse | Chance alone |
| --- | ---: | ---: | --- | ---: | :---: | ---: |
| nothing | 12 of 12 | 0 | 0 to 3 |  | |  |
| the aircraft: they stay where they are | 5 of 12 | 6 | 0 to 9 | +4.0 | 1, 8 | 0.0117 |
| the transports: nobody is landed | 7 of 12 | 3 | 0 to 9 | +3.5 | 1, 6 | 0.0469 |
| hunting what stands beside a taken city | 11 of 12 | 0 | 0 to 6 | +0.5 | 2, 3 | 0.7500 |
| sailing on turn 0 | 12 of 12 | 0 | 0 to 3 | -0.2 | 2, 1 | 1.0000 |
| guards sent from city to city | 12 of 12 | 0 | 0 to 3 | -0.2 | 1, 0 | 1.0000 |
| buying, and the fleet in port | 12 of 12 | 0 | 0 to 3 | -0.2 | 1, 0 | 1.0000 |
| luxuries against riots | 12 of 12 | 0 | 0 to 3 | -0.0 | 0, 0 | 1.0000 |
| *the original's AI in the seat instead* | 4 of 12 | 6 | 0 to 9 | | | |
