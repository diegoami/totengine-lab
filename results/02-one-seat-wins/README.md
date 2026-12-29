# One strong-player seat against the original AI: batch 2

*Made by `tools/one_seat.py` from the raw games in this folder.*

**Question.** For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?

**Answer.** Not played yet.

**What counts as success.** One seat builtin-2, every other seat original-units-1 (never builtin-1). Seeds 1 to 12. A win is the scenario's own threshold at the deadline: decisive or marginal victory; stalemate and defeat are not wins. Report every civ that won and its count.

**Limits.** builtin-2 is our current stand-in for a strong player; a loss does not prove a human cannot win. This is the second batch of scenarios, not all of them. One engine commit only.

**Engine.** Commit `caf8dbe1`; seeds 1 to 12 for each civilization.

## Can win by scenario

A win is decisive or marginal victory. Where a scenario has a protagonist, others win when the protagonist fails its own thresholds; the detailed table keeps that verdict. `none` means a game ended without a verdict for that civ.

- **The American Revolution** — French (1/12), Americans (11/12), British (1/12), Iroquois and Allies (2/12)
- **The Crusades** — English Normans (10/12), Italians and Normans (10/12), Germans (11/12), French and Burgundians (12/12), Seljuk Turks (1/12), Byzantine Greeks (10/12), Fatimid Egyptians (12/12)
- **The Boer War** — Boers (11/12)
- **World War One** — Russian Empire (12/12), Austria-Hungary (12/12), Ottoman Empire (12/12), United States (12/12), Entente cordiale (12/12), Italy (12/12)
- **War of 1812** — Americans (7/12), British (2/12)

## Detail

| Scenario | Age | Civ | Own objectives? | Seats | Won | Decisive | Marginal | Stalemate | Lost | No verdict | Faulty | Mean points | Seeds won |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| The American Revolution | 18th century and Napoleonic | French | no (opponent) | 12 | 1 | 0 | 1 | 10 | 1 | 0 | 0 | 4.0 | 3 |
| The American Revolution | 18th century and Napoleonic | Americans | no (opponent) | 12 | 11 | 2 | 9 | 1 | 0 | 0 | 0 | 21.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |
| The American Revolution | 18th century and Napoleonic | British | yes | 12 | 1 | 0 | 1 | 4 | 7 | 0 | 0 | 16.2 | 1 |
| The American Revolution | 18th century and Napoleonic | Iroquois and Allies | no (opponent) | 12 | 2 | 0 | 2 | 10 | 0 | 0 | 0 | 0.0 | 9, 11 |
| The Crusades | Medieval | English Normans | no (opponent) | 12 | 10 | 10 | 0 | 2 | 0 | 0 | 0 | 0.0 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |
| The Crusades | Medieval | Italians and Normans | no (opponent) | 12 | 10 | 10 | 0 | 2 | 0 | 0 | 0 | 0.3 | 1, 3, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Crusades | Medieval | Germans | no (opponent) | 12 | 11 | 11 | 0 | 1 | 0 | 0 | 0 | 0.1 | 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Crusades | Medieval | French and Burgundians | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 14.6 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Crusades | Medieval | Seljuk Turks | yes | 12 | 1 | 1 | 0 | 1 | 10 | 0 | 0 | 19.8 | 7 |
| The Crusades | Medieval | Byzantine Greeks | no (opponent) | 12 | 10 | 8 | 2 | 2 | 0 | 0 | 0 | 7.2 | 1, 2, 3, 4, 5, 6, 8, 9, 10, 11 |
| The Crusades | Medieval | Fatimid Egyptians | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 9.4 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Boer War | Industrial | Zulus | no (opponent) | 12 | 0 | 0 | 0 | 2 | 10 | 0 | 0 | 0.1 | - |
| The Boer War | Industrial | Germans | no (opponent) | 12 | 0 | 0 | 0 | 5 | 7 | 0 | 0 | 5.7 | - |
| The Boer War | Industrial | Portuguese | no (opponent) | 12 | 0 | 0 | 0 | 2 | 10 | 0 | 0 | 0.0 | - |
| The Boer War | Industrial | Boers | yes | 12 | 11 | 6 | 5 | 1 | 0 | 0 | 0 | 24.9 | 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12 |
| The Boer War | Industrial | British Empire | no (opponent) | 12 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 18.6 | - |
| The Boer War | Industrial | Neutral Africans | no (opponent) | 12 | 0 | 0 | 0 | 2 | 10 | 0 | 0 | 0.0 | - |
| World War One | World wars | Russian Empire | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 30.6 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| World War One | World wars | Austria-Hungary | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 9.7 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| World War One | World wars | German Empire | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 34.6 | - |
| World War One | World wars | Ottoman Empire | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 27.1 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| World War One | World wars | United States | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 27.6 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| World War One | World wars | Entente cordiale | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 58.8 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| World War One | World wars | Italy | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 17.3 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| War of 1812 | 18th century and Napoleonic | Six Nations | no (opponent) | 12 | 0 | 0 | 0 | 0 | 1 | 11 | 0 | 0.0 | - |
| War of 1812 | 18th century and Napoleonic | Americans | yes | 12 | 7 | 7 | 0 | 0 | 0 | 5 | 0 | 27.4 | 1, 4, 7, 8, 10, 11, 12 |
| War of 1812 | 18th century and Napoleonic | British | no (opponent) | 12 | 2 | 0 | 2 | 1 | 0 | 9 | 0 | 1.8 | 1, 3 |
