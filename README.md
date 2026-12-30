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

## Baseline and specialized AIs

- **Baseline:** one general strong-player AI, frozen for all scenarios, tested without per-scenario tuning. Currently `builtin-2` is the baseline. Experiments 01, 02, ... measure it in one seat against `original-units-1` everywhere else. The baseline tells us which scenario/seat a general AI can already win and which need something else.
- **Specialized AI:** only after the baseline fails a seat, a separate policy for that scenario and seat may be built: a `character-1` sheet, a stronger plan/program, or later a stronger AI. It is judged with the same standard AI in the other seats, on seeds not used for tuning, and reported beside the baseline. It never silently replaces the baseline.

## Layout

- `experiments/` — a question, line-ups, seeds and result definition, committed before its games.
- `results/` — raw game lines and the page made from them.
- `strategies/` — written plans when a strong player seat needs a plan beyond `builtin-2`.
- `lab.py` / `test_lab.py` — counting and checking; `python3 lab.py check` and `python3 -m unittest` must pass.

<!-- index -->

| Question | Answer | Games | Engine |
| --- | --- | ---: | --- |
| [For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/01-one-seat-wins/README.md) | Wins in all five scenarios; Dutch 12/12, four Civil War non-Federals 12/12, six non-Macedonians 10-12/12, Falklands Argentina 6/12, WWII Allies 1/12. | 336 | `caf8dbe1` |
| [For each scenario, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/02-one-seat-wins/README.md) | Americans 11/12 and Boers 11/12; Seljuk Turks 1/12; German Empire 0/12; War of 1812 Americans 7/12. | 336 | `caf8dbe1` |
| [For The Fall of Rome and Bronze Age, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/03-one-seat-wins/README.md) | Fall of Rome: West Romans 0/12 (others win when it fails; Byzantines 12/12); Bronze Age: only Egyptians 1/12. | 168 | `caf8dbe1` |
| [For Ancient Empires 3500 BC, which civilization can win when builtin-2 takes that seat as the strong player and original-units-1 plays every other seat?](results/04-one-seat-wins/README.md) | No civ won (all seven 0/12; best Persians with 2 of 7 objectives). | 84 | `caf8dbe1` |
| [Can the existing Rome program win at least 18 of 24 games as West Rome?](results/05-west-rome/README.md) | Partial run, 16 wins in 19 completed games. The 24-game criterion remains unresolved. | 19 | `fbab9f1d` |

<!-- /index -->

## What was tested in `docs/lab`

The old reports (`builtin-2`, characters, scenario bench, Fall of Rome pilot, scenarios by age) and their raw data are on the archived branch under `docs-lab/`:

https://github.com/diegoami/totengine-lab/tree/archive-2026-12/docs-lab
