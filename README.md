# ToTEngine lab

Experiments with the computer players of [ToTEngine](https://github.com/diegoami/totengine), an engine that plays Civilization II: Test of Time scenarios by itself. Each asks one question, says in plain words what came out, and keeps the games it was counted from.

**How is a scenario won?** [Victories](VICTORIES.md): first those won by a plan, each with its written strategy; then which side comes out ahead when computer players play among themselves, with application, players, seed and the command that shows the game.

Most games are ToTEngine's. Five scenarios were played in a second application too, the [OpenCiv2 lab](https://github.com/diegoami/openciv2_lab) with the AI of Civilization II Multiplayer Gold: [how the two compare](results/09-two-applications/README.md).

## Experiments

<!-- index -->

| Question | Answer | Games | Engine |
| --- | --- | ---: | --- |
| [Which computer player is stronger in five scenarios, the original's AI or ToTEngine's own?](results/01-bench/README.md) | The original's: alone among ours it does better in all 14 seats asked. | 600 | `6089c79f` |
| [Do the Visigoths do better with a warlike leader's traits (1, 1, 0) in place of the peaceful ones the file leaves them (0, 0, 0)?](results/02-temper/README.md) | No difference shown. | 24 | `98ca3582` |
| [Does West Rome hold more objectives when its objective cities keep a garrison?](results/03-hold-west-rome/README.md) | No: +5.4 on 24 seeds became +0.6 on 60 fresh ones. | 468 | `0c75a806` |
| [Does Byzantium hold more objectives when its objective cities keep a garrison?](results/04-hold-byzantium/README.md) | No difference shown. | 180 | `0c75a806` |
| [Do the Huns take more objectives when their armies are drawn to the nearest objective cities of their enemies?](results/05-targets-huns/README.md) | No: 0.0 and -0.2 on unseen seeds, though all eight forms looked better in tuning. | 276 | `e8bea618` |
| [Can a scripted player in the person's seat win the Fall of Rome as West Rome?](results/06-scripted-west-rome/README.md) | Once in 24 games against our own AI, never in 120 against the original's. | 866 | `6089c79f` |
| [Who wins which scenario, with which computer players?](results/07-wins/README.md) | Mostly the side that alone has the original's AI; every win with its command. | 2448 | `32284e61` |
| [Which scenarios play in ToTEngine, by age?](results/08-scenarios-by-age/README.md) | Nearly all installed ones of both editions, and those of the Scenario League that have one map. | each once with each AI | several, in the tables |
| [Do the same sides come out ahead when a scenario is played by the original's AI ported to ToTEngine and by Multiplayer Gold's own AI in the OpenCiv2 lab?](results/09-two-applications/README.md) | As far as 24 games show it, yes: 0 of 17 sides differ, after faults were found in both. | 336 | `202235a2` |
| [Can a program that follows a written plan win the Falklands War as the British against the original's AI?](results/10-falklands-british/README.md) | Yes: 94 of 96 games, against the original's AI before and after it was corrected; a seat that only ends its turns loses all 96. | 240 | `8841f767` |
| [Can a program that follows a written plan win the Fall of Rome as the West Romans against the original's AI?](results/11-rome-west/README.md) | Yes: 21 of 24 by the rules the scenario asks for; the original's AI in the seat wins 4 of the same 24. | 120 | `8dc327c7` |
| [Which parts of the plan that wins the Fall of Rome as the West Romans carry the wins?](results/12-rome-parts/README.md) | Selling buildings, buying back lost cities and paying in steps; the early purchases from the Huns show no difference. | 96 | `8dc327c7` |
| [Does the original's AI do better as the West Romans when it sells idle buildings and buys cities with Diplomats, as the plan that wins does?](results/13-character-west-rome/README.md) | Yes: 54 of 60 won against 9 on unseen seeds, and 23 of 24 against 2 in a final test. | 1488 | `202235a2` |
| [Which parts of the plan that wins the Falklands War as the British carry the wins?](results/14-falklands-parts/README.md) | The aircraft and the landings; of the rest nothing shows. | 108 | `c6528871` |
| [Does the original's AI do better as the British when their aircraft strike what they can beat and fly home, as in the plan that wins?](results/15-character-falklands/README.md) | Yes: 56 of 60 won against 33 on unseen seeds, and 23 of 24 against 8 in a final test. | 768 | `e9d89296` |

<!-- /index -->

## How to read them

- **Two computer players.** "The original's AI" (`original-units-1`) is the original game's, ported to ToTEngine. "ToTEngine's own" (`builtin-1`) is ours. A line-up such as `builtin-1,1=original-units-1` gives everybody ours and civilization 1 the original's.
- **Objectives** are the scenario's points at its last turn, a major one three, as ToTPP counts them. Won, stalemate and lost go by the scenario's own thresholds.
- **The same seeds on both sides.** A comparison takes the two games of each seed as a pair. *Chance alone* says how often a mean difference at least as large would come about if each pair could as well have been the other way round. *95 in 100* is a bootstrap interval.
- **Faulty games** are those in which the original's AI came to something the engine does not have yet (`gaps` in the raw line). They are kept, counted in a column of their own, and left out of everything else.
- **What was fixed before play** stands on each page under "What counts as success". Tuning is marked as tuning: the best of many forms looks better than it is.
- These are games of our own applications. They do not say how the original game would end a scenario.

## What the experiments taught us about experimenting

1. **Twelve seeds are too few to tune on.** In the Fall of Rome one game spreads by five to eleven objectives. All eight forms of [targets for the Huns](results/05-targets-huns/README.md) looked better on twelve seeds, and the judged one gained nothing on 84 others.
2. **A likely gain on 24 seeds can still be luck.** [Guards for West Rome](results/03-hold-west-rome/README.md) gained 5.4 objectives there, and 0.6 on 60 fresh seeds.
3. **Look at the control too.** Both times the original's AI had done unusually badly on just the seeds that made the setting look good.

## Run it again

The games kept here can be counted by anybody, with Python 3.11 and nothing else:

```bash
python3 lab.py check     # every table is what the raw games give
python3 -m unittest      # the counting itself
```

Playing them again needs a checkout of the engine at the commit the experiment names, and your own installation of Test of Time; where the older scenarios come from and in which folder they go is in the engine's [list](https://github.com/diegoami/totengine/blob/main/docs/scenarios.md) and [guide](https://github.com/diegoami/totengine/blob/main/docs/scenario-guide.md).

```bash
cd ../totengine && git checkout COMMIT
cargo build --release -p totui --example arena    # up to commit 813200e7: -p engine
cd ../totengine-lab && export CIVTOT_HOME=/path/to/CIVTOT
python3 lab.py plan 05-targets-huns               # the arena's commands, to read
python3 lab.py run 05-targets-huns ../totengine   # plays them into work/ and compares with the games kept here
```

## A new experiment

1. Write `experiments/NAME.json` after one that is there: the question, what counts as success, the arms with line-ups and seeds, what is compared. **Commit it before the first game**, with `"answer": "Not played yet."`.
2. Tune on seeds of their own, sixty or more, and judge one form on seeds nobody has looked at.
3. Put the arena's lines under `results/NAME/`, write the answer, run `python3 lab.py tables`.
4. Results stay. An experiment that came out badly, or was wrong, keeps its place and says so.

**Never in here:** files, pictures or texts of a game, saves, or anything made from them. Names and numbers only.

## Licence

MIT, the same as ToTEngine: see [LICENSE](LICENSE).
