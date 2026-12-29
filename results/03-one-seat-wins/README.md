# One strong-player seat against the original AI: Fall of Rome and Bronze Age

*Made by `tools/one_seat.py` from the raw games in this folder.*

**Question.** For The Fall of Rome and Bronze Age, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?

**Answer.** Not played yet.

**What counts as success.** One seat builtin-2, every other seat original-units-1 (never builtin-1). Seeds 1 to 12. A win is the scenario's own threshold at the deadline: decisive or marginal victory; stalemate and defeat are not wins. Report every civ that won and its count.

**Limits.** builtin-2 is our current stand-in for a strong player; a loss does not prove a human cannot win. The seven Fall of Rome versions are not in this run. One engine commit only.

**Engine.** Commit `caf8dbe1`; seeds 1 to 12 for each civilization.

## Can win by scenario

A win is decisive or marginal victory. Where a scenario has a protagonist, others win when the protagonist fails its own thresholds; the detailed table keeps that verdict. `none` means a game ended without a verdict for that civ.

- **The Fall of Rome** — Anglo-Saxons (6/12), Francs (5/12), Vandals (5/12), Visigoths (10/12), Byzantines (12/12), Huns (10/12)
- **Bronze Age, Ancient Empires 1200 BC** — Egyptians (1/12)

## Detail

| Scenario | Age | Civ | Own objectives? | Seats | Won | Decisive | Marginal | Stalemate | Lost | No verdict | Faulty | Mean points | Seeds won |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| The Fall of Rome | Ancient | West Romans | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 17.3 | - |
| The Fall of Rome | Ancient | Anglo-Saxons | no (opponent) | 12 | 6 | 4 | 2 | 6 | 0 | 0 | 0 | 4.2 | 5, 6, 7, 8, 9, 10 |
| The Fall of Rome | Ancient | Francs | no (opponent) | 12 | 5 | 2 | 3 | 6 | 1 | 0 | 0 | 4.4 | 1, 2, 3, 4, 11 |
| The Fall of Rome | Ancient | Vandals | no (opponent) | 12 | 5 | 2 | 3 | 5 | 2 | 0 | 0 | 10.7 | 1, 3, 4, 9, 11 |
| The Fall of Rome | Ancient | Visigoths | no (opponent) | 12 | 10 | 8 | 2 | 2 | 0 | 0 | 0 | 6.2 | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11 |
| The Fall of Rome | Ancient | Byzantines | no (opponent) | 12 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 18.2 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| The Fall of Rome | Ancient | Huns | no (opponent) | 12 | 10 | 8 | 2 | 2 | 0 | 0 | 0 | 28.1 | 1, 2, 3, 6, 7, 8, 9, 10, 11, 12 |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Sea Peoples | yes | 12 | 0 | 0 | 0 | 1 | 11 | 0 | 0 | 3.5 | - |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Babylonians | yes | 12 | 0 | 0 | 0 | 8 | 4 | 0 | 0 | 20.2 | - |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Hittites | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 7.4 | - |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Assyrians | yes | 12 | 0 | 0 | 0 | 5 | 7 | 0 | 0 | 17.2 | - |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Egyptians | yes | 12 | 1 | 0 | 1 | 7 | 4 | 0 | 0 | 21.8 | 1 |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Greeks | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 6.0 | - |
| Bronze Age, Ancient Empires 1200 BC | Ancient | Minor Powers | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 5.2 | - |
