# A scripted West Rome in the person's seat

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Can a scripted player in the person's seat win the Fall of Rome as West Rome?

**Answer.** Against ToTEngine's own AI once in 24 games of the closing table. Against the original's AI never in 120 games, and no better than the original's AI does in the same seat.

**What counts as success.** 37 of the points at the last turn, a marginal victory by the scenario. The player was frozen before any seed of the closing table was played.

**Limits.** The strategies were tuned on seeds 1 to 24 over 530 games by many builds of the player; only games of one set are to be compared, and twelve games of the tuning ended without a line. The first table is older than the last tuning and was played on another engine: its three wins are on seeds 1 to 24, some of which the tuning used.

**Scenario.** The Fall of Rome, `FallRome/ROMFALL.scn`, West Rome in the person's seat, Deity. **Engine.** Closing table, search and the computer in the same seat: commit `6089c79f`. The first table: `5b1b2e1c`. The full account, with the tuning, is `docs/lab/fall-of-rome-pilot.md` in the engine's repository.

## The closing table

| Strategy | Opponents | Seeds | Games | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | ---: | ---: | --- | --- |
| `active` | `original-units-1` | 101 to 124 | 24 | 24.5 | 13 to 35 | 0, 2, 22 |
| `trade` | `original-units-1` | 101 to 108 | 8 | 17.5 | 12 to 23 | 0, 0, 8 |
| `hold` | `original-units-1` | 101 to 108 | 8 | 13.5 | 10 to 22 | 0, 0, 8 |
| `retake` | `original-units-1` | 101 to 108 | 8 | 11.5 | 3 to 27 | 0, 0, 8 |
| `end-turn` | `original-units-1` | 101 to 108 | 8 | 4.5 | 3 to 12 | 0, 0, 8 |
| `active` | `builtin-1` | 101 to 124 | 24 | 33 | 28 to 37 | 1, 17, 6 |
| `hold` | `builtin-1` | 101 to 108 | 8 | 29.5 | 24 to 32 | 0, 2, 6 |
| `retake` | `builtin-1` | 101 to 108 | 8 | 29.5 | 24 to 33 | 0, 2, 6 |
| `trade` | `builtin-1` | 101 to 108 | 8 | 28 | 25 to 32 | 0, 1, 7 |
| `end-turn` | `builtin-1` | 101 to 108 | 8 | 10.5 | 6 to 17 | 0, 0, 8 |

## The search for a win against the original's AI

| Strategy | Opponents | Seeds | Games | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | ---: | ---: | --- | --- |
| `active` | `original-units-1` | 125 to 220 | 96 | 24.5 | 11 to 36 | 0, 8, 88 |

## An earlier table, before the last tuning

| Strategy | Opponents | Seeds | Games | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | ---: | ---: | --- | --- |
| `active` | `original-units-1` | 1 to 24 | 24 | 25 | 13 to 38 | 1, 5, 18 |
| `trade` | `original-units-1` | 1 to 8 | 8 | 20 | 8 to 25 | 0, 0, 8 |
| `retake` | `original-units-1` | 1 to 8 | 8 | 16 | 11 to 29 | 0, 0, 8 |
| `hold` | `original-units-1` | 1 to 8 | 8 | 14.5 | 11 to 22 | 0, 0, 8 |
| `end-turn` | `original-units-1` | 1 to 8 | 8 | 6.5 | 3 to 10 | 0, 0, 8 |
| `active` | `builtin-1` | 1 to 24 | 24 | 33 | 31 to 37 | 1, 21, 2 |
| `retake` | `builtin-1` | 1 to 8 | 8 | 30.5 | 25 to 40 | 1, 1, 6 |
| `hold` | `builtin-1` | 1 to 8 | 8 | 29 | 24 to 33 | 0, 2, 6 |
| `end-turn` | `builtin-1` | 1 to 8 | 8 | 9 | 6 to 15 | 0, 0, 8 |

## Against a computer in the same seat

The same 24 seeds with the original's AI in every seat. The scripted player has +1.7 objectives more on average (-2.5 to +5.9, 95 in 100; chance alone 0.447); it is ahead on 14 seeds and behind on 10.

## The lines

`west-rome.tsv` has a line a game: the set, the opponents, the strategy, the seed, the last turn, a checksum of the board, the points, the verdict, and the points by turn. The sets named `tuning` are the 530 games of the tuning, with the setting in the name.

## What a person playing West Rome could learn

From the counts of these games; the trials behind them are on the commits named above. A script is no measure of what a good player can reach.

1. **Take Arelate at once.** The barbarians hold it weakly, and it is worth three points. The script took it back in all 24 games against the original's AI, by turn 5 or 6. With Eburacum lost that makes exactly the 37 of a marginal victory, so from there on it is a matter of losing nothing.
2. **Do not count on Eburacum or Narona.** They fell in all 24 games. Losing Narona too puts the count at 36, one short: some lost city has to be won back, and the script has no good answer to that.
3. **The defeat is slow.** The mean is 36 on turn 10, 33 on turn 40, 28 on turn 80 and 25 on turn 110. After Narona the most frequent losses are Leptis Magna and Caesarea to the Vandals (18 and 17 of 24 games) and Ravenna to the Huns (15).
4. **Put science into luxuries on the first turn.** Taxes stay at 70%. With science at 30%, half the cities were in disorder by turn 45 in the game looked at; nothing learned would help in time.
5. **Guard the objectives, not the map**: about six units in a city of three points and three in one of one point. Fewer and more both did worse.
6. **Do not chase.** Lone attackers sent through open country were the largest waste, and even seven units together were mostly wiped out in the night beside their target. Move by quiet ground, and strike from inside a city.
7. **Spend the 10,000 gold early but not on whole units.** Let a city build a turn first, then buy the rest: the price rises steeply with what is missing. Sell buildings that cost more than they earn.
8. **Talk to the Francs and the Visigoths.** Both made peace in the games looked at. The Huns, Vandals and Anglo-Saxons did not offer talks there.

Not tried: bribing units and inciting cities, the fleet, and a planned retreat to fewer cities.
