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
| [Which civilizations can win in each of the seven Fall of Rome variants with builtin-2 in one seat and original-units-1 in all others?](results/06-one-seat-wins-rome-variants/README.md) | 44 winning seats, 5 scored 0/12, 0 unclassified. | 588 | `51f43cd9` |
| [Which civilizations can win in these Ancient starts with builtin-2 in one seat and original-units-1 in all others?](results/07-one-seat-wins-ancient-1/README.md) | 28 winning seats, 10 scored 0/12, 0 unclassified. | 456 | `51f43cd9` |
| [Which civilizations can win in these Ancient starts with builtin-2 in one seat and original-units-1 in all others?](results/08-one-seat-wins-ancient-2/README.md) | 6 winning seats, 22 scored 0/12, 0 unclassified. | 336 | `51f43cd9` |
| [Which civilizations can win in these Middle Ages starts with builtin-2 in one seat and original-units-1 in all others?](results/09-one-seat-wins-medieval-1/README.md) | 23 winning seats, 18 scored 0/12, 0 unclassified. | 492 | `51f43cd9` |
| [Which civilizations can win in these Middle Ages starts with builtin-2 in one seat and original-units-1 in all others?](results/10-one-seat-wins-medieval-2/README.md) | 13 winning seats, 5 scored 0/12, 0 unclassified. | 216 | `51f43cd9` |
| [Which civilizations can win in these Renaissance to 18th century starts with builtin-2 in one seat and original-units-1 in all others?](results/11-one-seat-wins-renaissance-1/README.md) | 22 winning seats, 8 scored 0/12, 11 unclassified. | 492 | `51f43cd9` |
| [Which civilizations can win in these Renaissance to 18th century starts with builtin-2 in one seat and original-units-1 in all others?](results/12-one-seat-wins-renaissance-2/README.md) | 14 winning seats, 7 scored 0/12, 0 unclassified. | 252 | `51f43cd9` |
| [Which civilizations can win in these Napoleonic starts with builtin-2 in one seat and original-units-1 in all others?](results/13-one-seat-wins-napoleonic/README.md) | 9 winning seats, 12 scored 0/12, 7 unclassified. | 336 | `51f43cd9` |
| [Which civilizations can win in these Industrial starts with builtin-2 in one seat and original-units-1 in all others?](results/14-one-seat-wins-industrial/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these First World War starts with builtin-2 in one seat and original-units-1 in all others?](results/15-one-seat-wins-first-world-war/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Second World War starts with builtin-2 in one seat and original-units-1 in all others?](results/16-one-seat-wins-second-world-war-1/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Second World War starts with builtin-2 in one seat and original-units-1 in all others?](results/17-one-seat-wins-second-world-war-2/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Second World War starts with builtin-2 in one seat and original-units-1 in all others?](results/18-one-seat-wins-second-world-war-3/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Second World War starts with builtin-2 in one seat and original-units-1 in all others?](results/19-one-seat-wins-second-world-war-4/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Cold War and after starts with builtin-2 in one seat and original-units-1 in all others?](results/20-one-seat-wins-cold-war-1/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Cold War and after starts with builtin-2 in one seat and original-units-1 in all others?](results/21-one-seat-wins-cold-war-2/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Modern and near future starts with builtin-2 in one seat and original-units-1 in all others?](results/22-one-seat-wins-modern/README.md) | Not played yet. | 0 | `51f43cd9` |
| [Which civilizations can win in these Long spans of history starts with builtin-2 in one seat and original-units-1 in all others?](results/23-one-seat-wins-long-history/README.md) | Not played yet. | 0 | `51f43cd9` |

<!-- /index -->

## Remaining scenario baseline

[Coverage, batch progress, winning seats and scored 0/12 seats](BASELINE.md) on the frozen engine.

## Specialized players and programs

The catalogue of every specialized `character-1` sheet and player program — scenario/seat, judge seeds, controls, frozen baseline beside it, status and evidence — is [SPECIALISTS.md](SPECIALISTS.md). It currently lists the winning Falklands, West Rome and Hannibal players and the failed or unfinished specialists (Ancient Empires 3500 BC Assyria 0/24, Alexander, American Revolution program), plus the deliverable items still to track.

[Ancient Empires 3500 BC, Assyria](results/ae3500-assyria/README.md) — 0/24 for the siege program, idle and the original AI on the same fresh seeds.

## Local scenario coverage and difficulty, 2026-12-30

On engine `58f1fdaa`, **186 of 187 starts opened**, and both bots completed a round on 173 after a longer check of Warring States. Escape from Sol v1.2 was the sole load failure. The original AI declined 13 multi-map starts that `builtin-1` could play. Sobieski, Colonialism and Struggle for Empire all opened and advanced with both bots.

A ten-scenario difficulty pilot used seeds 31001–31003 and `original-units-1` in the tested seat. The opponents were either all `original-units-1` or all `builtin-1`. The table gives the best scored result across those two line-ups. The experiments above use the lab's `builtin-2` baseline against the original AI.

| Scenario and side | Best score | Points needed to win |
| --- | ---: | ---: |
| Caesar’s Gallic Wars, Romans | 4 | 50 |
| Sobieski, Poles and Lithuanians | 7 | 12 |
| Hannibal, Carthaginians | 33 | 40 |
| Struggle for Empire, French | 33 | 42 |
| Roman Civil Wars, Roman Senate | 21 | 24 |
| World War One v2.0, German Empire | 78 | 80 |

West Rome won 0/3 against the original AI and 3/3 against `builtin-1`. Constantine won 3/3 in each line-up. Germany won 1/3 against `builtin-1` in The First World War v2.0. Caesar’s all-original games timed out. Napoléon I yielded no usable verdict because of timeouts and gaps in the original AI port. The pilot measures these AI line-ups. The walkthroughs archive holds the complete coverage and run records.

## What was tested in `docs/lab`

The old reports (`builtin-2`, characters, scenario bench, Fall of Rome pilot, scenarios by age) and their raw data are on the archived branch under `docs-lab/`:

https://github.com/diegoami/totengine-lab/tree/archive-2026-12/docs-lab
