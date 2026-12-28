# A plan that wins, given to a computer player: West Rome

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Does the original's AI do better as the West Romans when it sells idle buildings and buys cities with Diplomats, as the plan that wins does?

**Answer.** Yes, by far. On 60 unseen seeds the character won 54 games and the original's AI in the same seat 9, with 16.6 objectives more on average. In a final test on 24 more it won 23, the original's AI 2. Payment in steps showed no gain, the last turns less than one point: both were taken out.

**What counts as success.** Fixed before the judged games: at least 3 objectives more on average than the original's AI on the same 60 seeds, with chance alone under 0.01, else the part is taken out. The sheet was fixed too, on seeds 6001 to 6060. The final test, on seeds 6901 to 6924 and played once, asked for 12 wins of 24 and more points than the original's AI with chance alone under 0.01.

**Limits.** One scenario and one civ, against the original's AI, ported, in the other seats. It plays by a computer's rules: its cities finish units and buildings more cheaply than a person's, as in the original, in both arms alike; and it may buy a city only with twice the price in its treasury and without a treaty with the owner. The three tuning tables were played on three states of the engine; compare within a table.

**Scenario.** The Fall of Rome, `FallRome/ROMFALL.scn`, by ToTPP's rules, as the scenario asks. **Engine.** Final test: commit `202235a2`. Judged: commit `a950cc04`. The tuning tables name theirs.

## Comparisons

The same seeds on both sides; objectives at the deadline.

### The final test, `202235a2`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, final | original's AI, final | West Romans | 24 | 31 to 46.5 | +17.7 | +13.4 to +21.8 | 23, 1 | under 0.001 | 23, 0, 1 (before: 2, 7, 15) |

### Judged, `a950cc04`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, judged | original's AI, judged | West Romans | 60 | 32 to 49 | +16.6 | +14.0 to +19.4 | 55, 5 | under 0.001 | 54, 2, 4 (before: 9, 24, 27) |

### The judged seeds again, `202235a2`: a check, no new judgement

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, check | original's AI, check | West Romans | 60 | 32 to 48 | +17.2 | +14.4 to +20.1 | 57, 2 | under 0.001 | 55, 2, 3 (before: 8, 24, 28) |

### Tuning of the plan, `b20ff304`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| 14 envoys, reserve 300, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 47 | +15.7 | +12.7 to +18.7 | 56, 4 | under 0.001 | 52, 1, 7 (before: 7, 24, 29) |
| 14 envoys, reserve 0, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 46 | +14.1 | +10.6 to +17.4 | 52, 8 | under 0.001 | 49, 3, 8 (before: 7, 24, 29) |
| 14 envoys, reserve 1000, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 45.5 | +12.8 | +9.1 to +16.2 | 51, 8 | under 0.001 | 49, 2, 9 (before: 7, 24, 29) |
| 14 envoys, reserve 2500, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 43 | +11.7 | +8.2 to +15.1 | 48, 10 | under 0.001 | 45, 6, 9 (before: 7, 24, 29) |
| 14 envoys, reserve 300, 300 a point | original's AI, tuning | West Romans | 60 | 32 to 37.5 | +6.5 | +3.3 to +9.4 | 44, 16 | under 0.001 | 33, 10, 17 (before: 7, 24, 29) |
| 14 envoys, reserve 300, 1200 a point | original's AI, tuning | West Romans | 60 | 32 to 46 | +15.1 | +11.9 to +18.1 | 54, 6 | under 0.001 | 51, 4, 5 (before: 7, 24, 29) |
| 7 envoys, reserve 300, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 40 | +8.1 | +4.7 to +11.3 | 49, 10 | under 0.001 | 40, 6, 14 (before: 7, 24, 29) |
| 24 envoys, reserve 300, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 49 | +18.9 | +16.4 to +21.4 | 58, 2 | under 0.001 | 57, 3, 0 (before: 7, 24, 29) |
| 40 envoys, reserve 300, 600 a point | original's AI, tuning | West Romans | 60 | 32 to 49 | +17.2 | +14.8 to +19.7 | 59, 1 | under 0.001 | 57, 2, 1 (before: 7, 24, 29) |
| 24 envoys, reserve 300, 900 a point | original's AI, tuning | West Romans | 60 | 32 to 50 | +19.3 | +16.8 to +22.0 | 58, 2 | under 0.001 | 57, 1, 2 (before: 7, 24, 29) |
| 14 envoys, selling rebuilt buildings too | original's AI, tuning | West Romans | 60 | 32 to 49 | +16.7 | +13.3 to +19.8 | 54, 5 | under 0.001 | 54, 1, 5 (before: 7, 24, 29) |

### Payment in steps, `d814c06c`, taken out

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| in steps of 100 gold | the character, tuning again | West Romans | 60 | 48.5 to 48 | -0.2 | -2.0 to +1.6 | 29, 27 | 0.865 | 56, 2, 2 (before: 57, 2, 1) |
| in steps of 170 gold | the character, tuning again | West Romans | 60 | 48.5 to 47.5 | -0.7 | -2.5 to +1.0 | 24, 34 | 0.431 | 58, 1, 1 (before: 57, 2, 1) |
| in steps of 300 gold | the character, tuning again | West Romans | 60 | 48.5 to 47.5 | -1.4 | -3.3 to +0.6 | 22, 33 | 0.195 | 57, 1, 2 (before: 57, 2, 1) |

### The last turns, `ece495f7`, taken out

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| an end of 1 turn | the character, tuning again | West Romans | 60 | 48.5 to 48 | +0.1 | -0.0 to +0.3 | 11, 4 | 0.138 | 57, 2, 1 (before: 57, 2, 1) |
| an end of 3 turns | the character, tuning again | West Romans | 60 | 48.5 to 49 | +0.5 | +0.3 to +0.7 | 22, 2 | under 0.001 | 57, 2, 1 (before: 57, 2, 1) |
| an end of 5 turns | the character, tuning again | West Romans | 60 | 48.5 to 49 | +0.6 | +0.3 to +0.8 | 26, 3 | under 0.001 | 57, 2, 1 (before: 57, 2, 1) |
| an end of 10 turns | the character, tuning again | West Romans | 60 | 48.5 to 50 | +0.9 | +0.5 to +1.3 | 34, 8 | under 0.001 | 58, 1, 1 (before: 57, 2, 1) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI, final | `original-units-1` |  | 6901-6924 | 0 | West Romans | 35 | 31 | 6 to 44 | 2, 7, 15 |
| the character, final | `original-units-1,1=character-1` | `sheets/west-rome-judged.txt` | 6901-6924 | 0 | West Romans | 35 | 46.5 | 20 to 53 | 23, 0, 1 |
| original's AI, judged | `original-units-1` |  | 6101-6160 | 0 | West Romans | 35 | 32 | 11 to 45 | 9, 24, 27 |
| the character, judged | `original-units-1,1=character-1` | `sheets/west-rome-judged.txt` | 6101-6160 | 0 | West Romans | 35 | 49 | 26 to 53 | 54, 2, 4 |
| original's AI, check | `original-units-1` |  | 6101-6160 | 0 | West Romans | 35 | 32 | 11 to 43 | 8, 24, 28 |
| the character, check | `original-units-1,1=character-1` | `sheets/west-rome-judged.txt` | 6101-6160 | 0 | West Romans | 35 | 48 | 20 to 54 | 55, 2, 3 |
| original's AI, tuning | `original-units-1` |  | 6001-6060 | 0 | West Romans | 35 | 32 | 12 to 41 | 7, 24, 29 |
| 14 envoys, reserve 300, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-e14.txt` | 6001-6060 | 0 | West Romans | 35 | 47 | 14 to 54 | 52, 1, 7 |
| 14 envoys, reserve 0, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-r0.txt` | 6001-6060 | 0 | West Romans | 35 | 46 | 11 to 54 | 49, 3, 8 |
| 14 envoys, reserve 1000, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-r1000.txt` | 6001-6060 | 0 | West Romans | 35 | 45.5 | 10 to 54 | 49, 2, 9 |
| 14 envoys, reserve 2500, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-r2500.txt` | 6001-6060 | 0 | West Romans | 35 | 43 | 16 to 52 | 45, 6, 9 |
| 14 envoys, reserve 300, 300 a point | `original-units-1,1=character-1` | `sheets/west-rome-p300.txt` | 6001-6060 | 0 | West Romans | 35 | 37.5 | 14 to 46 | 33, 10, 17 |
| 14 envoys, reserve 300, 1200 a point | `original-units-1,1=character-1` | `sheets/west-rome-p1200.txt` | 6001-6060 | 0 | West Romans | 35 | 46 | 9 to 55 | 51, 4, 5 |
| 7 envoys, reserve 300, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-e7.txt` | 6001-6060 | 0 | West Romans | 35 | 40 | 11 to 50 | 40, 6, 14 |
| 24 envoys, reserve 300, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-e24.txt` | 6001-6060 | 0 | West Romans | 35 | 49 | 34 to 54 | 57, 3, 0 |
| 40 envoys, reserve 300, 600 a point | `original-units-1,1=character-1` | `sheets/west-rome-e40.txt` | 6001-6060 | 0 | West Romans | 35 | 49 | 22 to 54 | 57, 2, 1 |
| 24 envoys, reserve 300, 900 a point | `original-units-1,1=character-1` | `sheets/west-rome-e24p900.txt` | 6001-6060 | 0 | West Romans | 35 | 50 | 20 to 55 | 57, 1, 2 |
| 14 envoys, selling rebuilt buildings too | `original-units-1,1=character-1` |  | 6001-6060 | 0 | West Romans | 35 | 49 | 16 to 56 | 54, 1, 5 |
| the character, tuning again | `original-units-1,1=character-1` | `sheets/west-rome-judged.txt` | 6001-6060 | 0 | West Romans | 35 | 48.5 | 22 to 55 | 57, 2, 1 |
| in steps of 100 gold | `original-units-1,1=character-1` | `sheets/west-rome-steps-100.txt` | 6001-6060 | 0 | West Romans | 35 | 48 | 19 to 55 | 56, 2, 2 |
| in steps of 170 gold | `original-units-1,1=character-1` | `sheets/west-rome-steps-170.txt` | 6001-6060 | 0 | West Romans | 35 | 47.5 | 24 to 55 | 58, 1, 1 |
| in steps of 300 gold | `original-units-1,1=character-1` | `sheets/west-rome-steps-300.txt` | 6001-6060 | 0 | West Romans | 35 | 47.5 | 17 to 54 | 57, 1, 2 |
| an end of 1 turn | `original-units-1,1=character-1` | `sheets/west-rome-end-1.txt` | 6001-6060 | 0 | West Romans | 35 | 48 | 22 to 54 | 57, 2, 1 |
| an end of 3 turns | `original-units-1,1=character-1` | `sheets/west-rome-end-3.txt` | 6001-6060 | 0 | West Romans | 35 | 49 | 23 to 55 | 57, 2, 1 |
| an end of 5 turns | `original-units-1,1=character-1` | `sheets/west-rome-end-5.txt` | 6001-6060 | 0 | West Romans | 35 | 49 | 22 to 56 | 57, 2, 1 |
| an end of 10 turns | `original-units-1,1=character-1` | `sheets/west-rome-end-10.txt` | 6001-6060 | 0 | West Romans | 35 | 50 | 22 to 54 | 58, 1, 1 |

The plan was found by a program that plays through a person's interface ([experiment 11](../11-rome-west/README.md)); which parts of it matter was measured before the character was built ([experiment 12](../12-rome-parts/README.md)).
