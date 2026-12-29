# One strong-player seat against the original AI: batch 1

*Made by `tools/one_seat.py` from the raw games in this folder.*

**Question.** For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?

**Answer.** Not played yet.

**What counts as success.** One seat builtin-2, every other seat original-units-1 (never builtin-1). Seeds 1 to 12. A win is the scenario's own threshold at the deadline: decisive or marginal victory; stalemate and defeat are not wins. Report every civ that won and its count.

**Limits.** builtin-2 is our current stand-in for a strong player; a loss does not prove a human cannot win. This is the first batch of scenarios, not all of them. One engine commit only.

**Engine.** Commit `caf8dbe1`; seeds 1 to 12 for each civilization.

## Can win by scenario

A win is decisive or marginal victory. Where a scenario has a protagonist, others win when the protagonist fails its own thresholds; the detailed table keeps that verdict. `none` means a game ended without a verdict for that civ.

- **The Falklands War** — Argentinians (6/12)
- **The American Civil War** — Europeans (12/12), Kentuckians (12/12), Confederates (12/12), Indians (12/12)
- **The Spanish Armada** — Dutch (12/12), Holy League (7/12), Huguenots (9/12), English (8/12), French (10/12), Spanish (2/12), Scots (7/12)
- **World War II, Europe** — Allies (1/12)
- **Alexander the Great** — Independent Greeks (12/12), Persians (10/12), Indians (12/12), Egyptians (12/12), Phoenicians (12/12), Thracians and Allies (12/12)

## Detail

| Scenario | Age | Civ | Own objectives? | Seats | Won | Decisive | Marginal | Stalemate | Lost | No verdict | Faulty | Mean points | Seeds won |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| The Falklands War | Modern | Argentinians | yes | 12 | 6 | 1 | 5 | 0 | 5 | 1 | 0 | 3.8 | 3, 6, 7, 8, 9, 12 |
| The Falklands War | Modern | British | no (opponent) | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.2 | - |
| The American Civil War | Industrial | Europeans | no (opponent) | 12 | 12 | 11 | 1 | 0 | 0 | 0 | 0 | 0.0 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The American Civil War | Industrial | Kentuckians | no (opponent) | 12 | 12 | 6 | 6 | 0 | 0 | 0 | 0 | 1.4 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The American Civil War | Industrial | Federals | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 33.3 | - |
| The American Civil War | Industrial | Confederates | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 30.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The American Civil War | Industrial | Indians | no (opponent) | 12 | 12 | 11 | 1 | 0 | 0 | 0 | 0 | 0.0 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Spanish Armada | Renaissance and discovery | Dutch | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 12.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Spanish Armada | Renaissance and discovery | Holy League | no (opponent) | 12 | 7 | 5 | 2 | 0 | 5 | 0 | 0 | 1.6 | 3, 4, 5, 7, 10, 11, 12 |
| The Spanish Armada | Renaissance and discovery | Huguenots | no (opponent) | 12 | 9 | 7 | 2 | 1 | 2 | 0 | 0 | 0.0 | 1, 2, 4, 5, 7, 8, 9, 10, 12 |
| The Spanish Armada | Renaissance and discovery | English | no (opponent) | 12 | 8 | 7 | 1 | 1 | 3 | 0 | 0 | 22.0 | 3, 4, 5, 7, 8, 9, 10, 12 |
| The Spanish Armada | Renaissance and discovery | French | no (opponent) | 12 | 10 | 8 | 2 | 0 | 2 | 0 | 0 | 0.7 | 1, 3, 4, 6, 7, 8, 9, 10, 11, 12 |
| The Spanish Armada | Renaissance and discovery | Spanish | yes | 12 | 2 | 0 | 2 | 0 | 10 | 0 | 0 | 8.6 | 7, 11 |
| The Spanish Armada | Renaissance and discovery | Scots | no (opponent) | 12 | 7 | 6 | 1 | 2 | 3 | 0 | 0 | 0.8 | 1, 3, 5, 7, 8, 10, 11 |
| World War II, Europe | World wars | Russians | no (opponent) | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 20.1 | - |
| World War II, Europe | World wars | Turks | no (opponent) | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0.2 | - |
| World War II, Europe | World wars | Axis | yes | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 26.7 | - |
| World War II, Europe | World wars | Spanish | no (opponent) | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 2.0 | - |
| World War II, Europe | World wars | Neutrals | no (opponent) | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0.8 | - |
| World War II, Europe | World wars | Allies | no (opponent) | 12 | 1 | 0 | 1 | 11 | 0 | 0 | 0 | 18.6 | 8 |
| World War II, Europe | World wars | French | no (opponent) | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0.3 | - |
| Alexander the Great | Ancient | Macedonian Greeks | yes | 12 | 0 | 0 | 0 | 2 | 10 | 0 | 0 | 10.9 | - |
| Alexander the Great | Ancient | Independent Greeks | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 10.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| Alexander the Great | Ancient | Persians | no (opponent) | 12 | 10 | 10 | 0 | 0 | 0 | 2 | 0 | 21.8 | 1, 3, 4, 6, 7, 8, 9, 10, 11, 12 |
| Alexander the Great | Ancient | Indians | no (opponent) | 12 | 12 | 11 | 1 | 0 | 0 | 0 | 0 | 5.9 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| Alexander the Great | Ancient | Egyptians | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 11.8 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| Alexander the Great | Ancient | Phoenicians | no (opponent) | 12 | 12 | 10 | 2 | 0 | 0 | 0 | 0 | 2.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| Alexander the Great | Ancient | Thracians and Allies | no (opponent) | 12 | 12 | 11 | 1 | 0 | 0 | 0 | 0 | 0.1 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
