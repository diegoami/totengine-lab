# One strong-player seat against the original AI: Ancient Empires 3500 BC (Seeds of Greatness)

*Made by `tools/one_seat.py` from the raw games in this folder.*

**Question.** For Ancient Empires 3500 BC, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?

**Answer.** Built-in baseline on seeds 1-12: no civilization won Ancient Empires 3500 BC (0/12 for each of Hittites, Babylonians, Assyrians, Egyptians, Persians, Greeks and Minoans). The scenario needs 5 of the 7 capital objectives for a marginal victory and all 7 for a decisive one; mean objectives ended between 0.2 and 1.0, the best being Persians with 2 (a marginal defeat). All 84 games finished at the deadline with no missing engine reads.

**What counts as success.** One seat builtin-2, every other seat original-units-1 (never builtin-1). Seeds 1 to 12. A win is the scenario's own threshold at the deadline: decisive or marginal victory; stalemate and defeat are not wins. Report every civ that won and its count.

**Limits.** builtin-2 is our current stand-in for a strong player; a loss does not prove a human cannot win. The scenario's author gives one events file per playable civilization, chosen before the game by the AE-3500B.BAT batch file; each arm plays a staged folder that holds the events file of the strong player's seat (the same file the original selects for that player). One engine commit only.

**Engine.** Commit `caf8dbe1`; seeds 1 to 12 for each civilization.

## Can win by scenario

A win is decisive or marginal victory. Where a scenario has a protagonist, others win when the protagonist fails its own thresholds; the detailed table keeps that verdict. `none` means a game ended without a verdict for that civ.

- **Ancient Empires 3500 BC** — no civ won

## Detail

| Scenario | Age | Civ | Own objectives? | Seats | Won | Decisive | Marginal | Stalemate | Lost | No verdict | Faulty | Mean points | Seeds won |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Ancient Empires 3500 BC | Ancient | Hittites | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.5 | - |
| Ancient Empires 3500 BC | Ancient | Babylonians | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.2 | - |
| Ancient Empires 3500 BC | Ancient | Assyrians | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.5 | - |
| Ancient Empires 3500 BC | Ancient | Egyptians | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.6 | - |
| Ancient Empires 3500 BC | Ancient | Persians | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.7 | - |
| Ancient Empires 3500 BC | Ancient | Greeks | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 1.0 | - |
| Ancient Empires 3500 BC | Ancient | Minoans | yes | 12 | 0 | 0 | 0 | 0 | 12 | 0 | 0 | 0.5 | - |
