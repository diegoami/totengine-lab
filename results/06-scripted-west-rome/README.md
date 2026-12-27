# A scripted West Rome in the person's seat

*Kept as it was reported in the engine's repository, `docs/lab/fall-of-rome-pilot.md`; the raw lines of these games are not here.*

**Question.** Can a scripted player in the person's seat win the Fall of Rome as West Rome?

**Answer.** Against ToTEngine's own AI once in 24 games; against the original's AI never in 120. There it does no better than the original's AI does in the same seat.

## The final measurement

Everything in this section is on engine commit `6089c79f`; the player was frozen before any of these seeds was played. Opening: the installed `FallRome/ROMFALL.scn`, West Rome in the person's seat, Deity, turn 0. Orders go through `HumanSession::submit`. The count is ToTPP's on the pre-event board of turn 111. All 112 games of the table were made again in a second process with the same board and result.

| Strategy | Opponents | Seeds | Median | Lowest to highest | 37 or more |
| --- | --- | --- | --- | --- | --- |
| `end-turn` | `original-units-1` | 101 to 108 | 4.5 | 3 to 12 | 0 |
| `hold` | `original-units-1` | 101 to 108 | 13.5 | 10 to 22 | 0 |
| `retake` | `original-units-1` | 101 to 108 | 11.5 | 3 to 27 | 0 |
| `trade` | `original-units-1` | 101 to 108 | 17.5 | 12 to 23 | 0 |
| `active` | `original-units-1` | 101 to 124 | 24.5 | 13 to 35 | 0 |
| `end-turn` | `builtin-1` | 101 to 108 | 10.5 | 6 to 17 | 0 |
| `hold` | `builtin-1` | 101 to 108 | 29.5 | 24 to 32 | 0 |
| `retake` | `builtin-1` | 101 to 108 | 29.5 | 24 to 33 | 0 |
| `trade` | `builtin-1` | 101 to 108 | 28 | 25 to 32 | 0 |
| `active` | `builtin-1` | 101 to 124 | 33 | 28 to 37 | 1 |

**The verified victory** is seed 122 against `builtin-1`: 37 of 95 objectives, Marginal Victory, board `699be4065d7c6a56`, 1,661 orders, none refused. It is one of 24 seeds tried, and 37 is the least that wins.

**Against `original-units-1` there is no victory on this commit.** After the 24 seeds of the table, seeds 125 to 220 were searched too (not replayed, as none won). Over all 120 seeds the median is 24.5, the range 11 to 36: 10 stalemates, 39 marginal and 71 decisive defeats. The victories of seed 2 above belong to older commits, on which play was different, and seed 2 was a tuning seed.

**Against the original's AI in the same seat** (`tools/arena.py`, seeds 101 to 124, all other seats the same AI): median 23.5, mean 23.0, range 9 to 37, one victory (seed 105). The scripted player's mean is 24.7. The difference of 1.7 has an error of 2.2, and the player is ahead on 14 seeds and behind on 10: no difference is shown.

### What a person playing West Rome could learn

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
