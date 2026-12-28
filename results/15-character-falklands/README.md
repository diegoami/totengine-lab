# A strike from the air, given to a computer player: the British of the Falklands

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Does the original's AI do better as the British when their aircraft strike what they can beat and fly home, as in the plan that wins?

**Answer.** Yes. On 60 unseen seeds the character won 56 games and the original's AI in the same seat 33; in a final test on 24 more it won 23 and that AI 8. One skill does it; landings, which the plan has too, are left to the original's AI.

**What counts as success.** Fixed before the judged games: Argentina holds at least one point fewer on average, of nine, with chance alone under 0.01; and in the final test, played once, at least 18 of 24 won and fewer points with chance alone under 0.05.

**Limits.** One scenario and one civ, against the original's AI, ported. The original's AI itself wins from a third to two thirds of its games here, by the seeds. A first judgement, on seeds 8201 to 8260, is kept and does not count: the skill went through its targets in no fixed order, so that a seed did not repeat its game. The tuning was played before that was mended too. Games that ended before the deadline with only the British left count as their conquest.

**Scenario.** The Falklands War, the British seat. **Engine.** Final test: commit `e9d89296`. Judged: commit `2a924647`. The other tables name theirs.

## Comparisons

The same seeds on both sides; objectives at the deadline. The objectives counted are those of the Argentines, which decide: the difference is how many fewer they hold.

### The final test, `e9d89296`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, final | original's AI, final | British | 24 | 6 to 0 | +4.6 | +2.9 to +6.4 | 17, 3 | under 0.001 | 23, 0, 1 (before: 8, 0, 16) |

### Judged, `2a924647`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, judged | original's AI, judged | British | 60 | 1.5 to 0 | +2.9 | +1.9 to +3.9 | 30, 5 | under 0.001 | 56, 0, 4 (before: 33, 0, 27) |

### A judgement that does not count, `e49247e5`: the same seed did not play the same game twice

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| the character, thrown away | original's AI, thrown away | British | 60 | 0 to 0 | +2.4 | +1.6 to +3.2 | 25, 3 | under 0.001 | 58, 0, 2 (before: 39, 0, 21) |

### Tuning, `e49247e5`

| Arm | Against | Civ | Games | Median | Mean difference | 95 in 100 | Better, worse | Chance alone | Won, stalemate, lost |
| --- | --- | --- | ---: | --- | ---: | :---: | :---: | ---: | --- |
| attacks at 10 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +2.5 | +1.6 to +3.5 | 28, 8 | under 0.001 | 57, 0, 3 (before: 34, 0, 26) |
| attacks at 20 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +2.7 | +1.7 to +3.8 | 29, 8 | under 0.001 | 56, 0, 4 (before: 34, 0, 26) |
| attacks at 30 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +3.0 | +2.0 to +4.2 | 30, 7 | under 0.001 | 59, 0, 1 (before: 34, 0, 26) |
| attacks at 40 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +2.6 | +1.6 to +3.8 | 29, 8 | under 0.001 | 55, 0, 5 (before: 34, 0, 26) |
| attacks at 50 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +2.5 | +1.6 to +3.6 | 30, 10 | under 0.001 | 56, 0, 4 (before: 34, 0, 26) |
| attacks at 60 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +2.5 | +1.5 to +3.5 | 29, 8 | under 0.001 | 54, 0, 6 (before: 34, 0, 26) |
| attacks at 70 in a hundred | original's AI, tuning | British | 60 | 3 to 0 | +1.9 | +0.8 to +3.0 | 27, 10 | 0.002 | 49, 0, 11 (before: 34, 0, 26) |

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| original's AI, final | `original-units-1` |  | 8901-8924 | 0 | British | 9 | 0 | 0 to 9 | 8, 0, 16 |
| the character, final | `original-units-1,6=character-1` | `sheets/falklands-strikes-30.txt` | 8901-8924 | 0 | British | 9 | 6 | 0 to 9 | 23, 0, 1 |
| original's AI, judged | `original-units-1` |  | 8301-8360 | 0 | British | 9 | 0 | 0 to 9 | 33, 0, 27 |
| the character, judged | `original-units-1,6=character-1` | `sheets/falklands-strikes-30.txt` | 8301-8360 | 0 | British | 9 | 6 | 0 to 9 | 56, 0, 4 |
| original's AI, thrown away | `original-units-1` |  | 8201-8260 | 0 | British | 9 | 3 | 0 to 9 | 39, 0, 21 |
| the character, thrown away | `original-units-1,6=character-1` | `sheets/falklands-strikes-30.txt` | 8201-8260 | 0 | British | 9 | 6 | 0 to 9 | 58, 0, 2 |
| original's AI, tuning | `original-units-1` |  | 8101-8160 | 0 | British | 9 | 3 | 0 to 9 | 34, 0, 26 |
| attacks at 10 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-10.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 57, 0, 3 |
| attacks at 20 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-20.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 56, 0, 4 |
| attacks at 30 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-30.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 59, 0, 1 |
| attacks at 40 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-40.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 55, 0, 5 |
| attacks at 50 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-50.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 56, 0, 4 |
| attacks at 60 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-60.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 54, 0, 6 |
| attacks at 70 in a hundred | `original-units-1,6=character-1` | `sheets/falklands-strikes-70.txt` | 8101-8160 | 0 | British | 9 | 6 | 0 to 9 | 49, 0, 11 |

The plan was found by a program that plays through a person's interface ([experiment 10](../10-falklands-british/README.md)); which parts of it matter was looked at before the character was built ([experiment 14](../14-falklands-parts/README.md)).
