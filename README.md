# ToTEngine lab

**The one question here:** for each scenario, **which civilization can win when a strong player takes that seat**, against the standard Civilization II: Test of Time AI in every other seat?

A strong player is a person, or the stronger AI we still have to program. Our current stand-in is `builtin-2` in the chosen seat, with the original game's AI (`original-units-1`, the one ported from Civ II: ToT) playing all other seats. Our own `builtin-1` is never used as an opponent or as a stand-in for the standard AI.

**Archive.** All earlier experiments (01–15) and the old `docs/lab` reports/raw games were made before this restart. They are kept untouched on branch [`archive-2026-12`](https://github.com/diegoami/totengine-lab/tree/archive-2026-12) (tag `archive-2026-12-snapshot`); they are history, not current answers.

## What a result means

For a scenario, a seat and the engine commit named there:

- **Line-up:** `original-units-1,<seat>=builtin-2` — the strong-player seat is `builtin-2`; every other civilization is `original-units-1`. Never `builtin-1`.
- **Win:** the scenario's own victory thresholds at its deadline, or the author's own victory event where the scenario uses one; a stalemate is not a win.
- **Can win:** a civilization is listed for a scenario when it wins on at least one recorded seed; the result always gives the count over the seeds played, never just "yes".
- **Raw games stay here**, names and numbers only; no scenario files, pictures, sounds, saves or text.
- **A result belongs to its engine commit.** When computer play changes, the commit is named; a new count uses new seeds on the new commit.
- **No proof of impossibility:** a loss with `builtin-2` shows that this stand-in did not win; a person or a stronger program may still win. It does show what our current strong-player attempt can do.

## Layout

- `experiments/` — a question, line-ups, seeds and result definition, committed before its games.
- `results/` — raw game lines and the page made from them.
- `strategies/` — written plans when a strong player seat needs a plan beyond `builtin-2`.
- `lab.py` / `test_lab.py` — counting and checking; `python3 lab.py check` and `python3 -m unittest` must pass.

<!-- index -->

| Question | Answer | Games | Engine |
| --- | --- | ---: | --- |
| [For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/01-one-seat-wins/README.md) | Wins in all five scenarios; Dutch 12/12, four Civil War non-Federals 12/12, six non-Macedonians 10-12/12, Falklands Argentina 6/12, WWII Allies 1/12. | 336 | `caf8dbe1` |
| [For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/02-one-seat-wins/README.md) | Not played yet. | 336 | `caf8dbe1` |

<!-- /index -->

## What was tested in `docs/lab`

The old reports (`builtin-2`, characters, scenario bench, Fall of Rome pilot, scenarios by age) and their raw data are on the archived branch under `docs-lab/`:

https://github.com/diegoami/totengine-lab/tree/archive-2026-12/docs-lab
