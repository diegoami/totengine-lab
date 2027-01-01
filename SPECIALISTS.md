# Specialized players and programs

This is the working catalogue of the **specialized strong-player artifacts** built for the lab's one question: which
civilization can win a scenario when a strong player takes that seat against `original-units-1` in every other seat?
The frozen general baseline (`builtin-2`) and its results are in the [experiment pages](README.md#index). Anything
here exists because the baseline failed that seat, or to turn a hand win into a repeatable player. Each entry names
the artifact, the judged fresh-seed result and the evidence. Names and numbers only; raw games stay in `results/` or
the linked canonical records.

Add a row when a specialized player is written or judged; mark failures plainly and do not remove the baseline.

`Difficulty / barbarians` are the scenario file's fixed levels (`difficulty` 0 Chieftain … 5 Deity; `barbarian_level` 0 Villages Only … 3 Raging Hordes, in parentheses); a win rate without them is incomplete. They are read from the scenario file (`scenario_facts`, `hello.difficulty`/`hello.barbarian_level`) and new `.orders`/walkthrough records save them.

## Winning or judged specialized players

| Artifact | Kind | Scenario, seat | Difficulty / barbarians | Status | Judged result (fresh seeds) | Control: `original-units-1` in seat | Frozen `builtin-2` baseline | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `crates/engine/src/character/west-rome.txt` | `character-1` sheet (`purse`, `envoys`) | The Fall of Rome, West Romans 1 | 5 Deity / Raging Hordes (3) | **winning** | 54/60 judged seeds 6101–6160; final test 23/24 seeds 6901–6924; check on new rules 54/60 | 9/60 judged; 2/24 final; 11/60 on new-rules check | 0/12 (experiment 03) | `docs/play/handover/characters.md`; archived `characters-plan.md` §7 |
| `tools/player/rome.py` | player program (`purse`, `envoys`, `landwar`) | The Fall of Rome, West Romans 1 | 5 Deity / Raging Hordes (3) | **winning** | 23/24 seeds 5001–5024 (19 decisive), engine `81a3d6e` | 2/24 same seeds; idle 0/24 | 0/12 (experiment 03) | `docs/play/rome/strategy.md`, `diary.md`, `judged.md` |
| `crates/engine/src/character/falklands-british.txt` | `character-1` sheet (`strikes 30`) | The Falklands War, British 6 | 0 Chieftain / Villages Only (0) | **winning** | 56/60 judged seeds 8301–8360; final test 23/24 seeds 8901–8924 | 33/60 judged; 8/24 final | 0/12 (experiment 01) | `docs/play/handover/characters.md`; archived `characters-plan.md` §8 |
| `tools/player/falklands.py` | player program (`strike`) | The Falklands War, British 6 | 0 Chieftain / Villages Only (0) | **winning** | 24/24 seeds 10001–10024 (all decisive); earlier 23/24 seeds 8001–8024 | original AI 12/24 on 10001–10024; idle 0 | 0/12 (experiment 01) | `docs/play/falklands/strategy.md`, `judged.md`; `docs/play/handover/player.md` |
| `crates/engine/src/character/hannibal.txt` | `character-1` sheet (`road`, `sells`) | Hannibal, Carthaginians 6 | 4 Emperor / Villages Only (0) | **winning** | 60/60 judged seeds 7101–7160; final test 23/24 seeds 7901–7924 | 0/60 judged; 0/24 final | not in experiments 01–04 | `docs/play/handover/characters.md`; archived `characters-plan.md` §9 |
| `tools/player/hannibal.py` | player program (`purse`, `landwar`) | Hannibal, Carthaginians 6 (by points) | 4 Emperor / Villages Only (0) | **winning** | 23/24 seeds 3401–3424 (22 decisive); earlier 24/24 seeds 3101–3124 | 0/24 | not in experiments 01–04 | `docs/play/hannibal/strategy.md`, `judged.md`; `player.md` |
| `tools/player/hannibal_road.py` | player program (`road`, `purse`; builtin-2 army) | Hannibal, Carthaginians 6 (author's five-part road) | 4 Emperor / Villages Only (0) | **winning** | 24/24 seeds 3701–3724; earlier 22/24 on 3601–3624 | 0/24 | not in experiments 01–04 | `docs/play/hannibal/road.md`; take the judged file from `81a3d6e` |
| [rise_of_rome.py](https://github.com/diegoami/totengine/blob/109f6af1607a761606cf015aa19a8c93d0073ffd/tools/player/tweaks/rise_of_rome.py) | standard-AI corrections | The Rise of Rome, Ptolemaic Greeks 4 | Prince (2) / Restless Tribes (2), difficulty override from Deity (5) | **winning on Prince** | 14/24 marginal victories on seeds 52101–52124, engine `ea8ce885` | 0/24 on the same seeds | — | [Frozen criterion](https://github.com/diegoami/totengine/blob/0df51610/docs/play/rise-of-rome/prince-judgement-plan.md) · [Paired results and replay](https://github.com/diegoami/totengine/blob/3c45d2b11f97135ca40be7094cf5aaf5aa3da928/docs/play/rise-of-rome/prince-judged.md) · [Game outcomes](results/rise-of-rome-prince/judged.jsonl) |

## Attempts and unfinished specialized players

| Artifact | Kind | Scenario, seat | Difficulty / barbarians | Status | Best measured result | Evidence / next step |
| --- | --- | --- | --- | --- | --- | --- |
| [Alexander King AI and launcher](https://github.com/diegoami/totengine-walkthroughs/tree/c926036/campaigns/alexander-prince/king-ai) | player program from the King hand route | Alexander, Macedonian Greeks 1 | King (3) / Restless Tribes (2) | **development win, fresh win unverified** | 21/30 on development seed 32103. Best fresh finish 17/30 across 14 follow-up games | [Follow-up results and orders](results/alexander-king-ai/follow-up/README.md) |
| [alexander_convoy.py](https://github.com/diegoami/totengine/blob/eb993748/tools/player/alexander_convoy.py) | development versions, including [3a0cd126](https://github.com/diegoami/totengine/blob/3a0cd126/tools/player/alexander_convoy.py) and [02e64d96](https://github.com/diegoami/totengine/blob/02e64d96/tools/player/alexander_convoy.py) | Alexander, Macedonians 1 | Chieftain to Prince, Restless Tribes (2) | **development only** | Two Chieftain wins, one Warlord, none on Prince. No judged controls | [79 results and matched opening tests](results/climb/README.md) |
| [alexander_coast.py](https://github.com/diegoami/totengine/blob/52982bed/tools/player/alexander_coast.py) | imitation policy | Alexander, Macedonians 1 | Chieftain (0) / Restless Tribes (2) | **hand win, unjudged** | 21/30 training, 10 and 12 on transfer | [walkthroughs](results/assisted-walks/README.md) |
| [ae_babylon_wave.py](https://github.com/diegoami/totengine/blob/b426c100/tools/player/ae_babylon_wave.py) | wave development policy | Ancient Empires, Babylonians 2 | Prince (2) / Roving Bands (1) | **unjudged** | 3/7 best of three repeats | [walkthroughs](results/assisted-walks/README.md) |
| [ae_babylon_dev.py](https://github.com/diegoami/totengine/blob/c787a7d9b9d8f454582b741e5fe1cbbb664a537a/tools/player/ae_babylon_dev.py) | checkpoint development variant | Ancient Empires 3500 BC, Babylonians 2 | Prince (2) / Roving Bands (1), staged copy | **unjudged** | T352 stalemate 4/7 on reused 782403 | [diagnostic run](results/campaign-tools-dev/README.md), protect the approach to Nineveh |
| [ae_babylon.py](https://github.com/diegoami/totengine/blob/828d221bc5c83950f501a00389de8241b99c13e6/tools/player/ae_babylon.py) | player program (LandWar) | Ancient Empires 3500 BC (Babylonians 2) | 2 Prince / Roving Bands (1), separate copy | **hand win, program failed** | 0/24 seeds 782401–782424, best 4/7. Idle and original-units-1 each 0/24. Frozen builtin-2 0/12 at Deity / Raging Hordes ([04](results/04-one-seat-wins/README.md)) | [Results and orders](results/ae-babylon/README.md), [hand win](https://github.com/diegoami/totengine/tree/main/docs/play/ae3500-hand) |
| `tools/player/ae3500.py` | player program (`landwar`) | Ancient Empires 3500 BC (Assyrians 3) | 5 Deity / Raging Hordes (3) | **not won / judged failure** | 0/24 seeds 23501–23524; original AI 0/24 (reached 3 capitals 8 times); idle 0/24 | `docs/play/ae3500/judged.md`; [lab result](results/ae3500-assyria/README.md); other six seats have no specialized player yet |
| `tools/player/alexander.py` | player program (`fleet`, skills) | Alexander the Great, Macedonians 1 | 0 Chieftain / Villages Only (0) | **not won / not judged** | best 7 points on four development seeds, 21 needed; not won by hand | `docs/play/alexander/strategy.md`, `diary.md`; baseline 0/12 (experiment 01) |
| `tools/player/independence.py` | player program (`purse`) | The American Revolution, British 6 | 0 Chieftain / Villages Only (0) | **hand win exists; program not judged** | hand win 28 points (seed 41); practice best 17/48 on seeds 41–88, no criterion yet | `docs/play/independence/strategy.md`, `practice.md`; baseline 1/12 (experiment 02) |
| — | no specialized player yet | Ancient Empires 1200 BC (Bronze Age), all 7 seats | 5 Deity / Raging Hordes (3) | baseline only | baseline: Egyptians 1/12, all other six 0/12 (experiment 03) | `results/03-one-seat-wins/README.md` |
| — | no specialized player yet | American Civil War, Federals 5; Napoléon I, French 3; Caesar's Gallic Wars, Romans 6; Quest for Asia, Macedonians 6 | ACW 0 Chieftain/0; Napoléon 5 Deity/0; Caesar 5 Deity/0; Quest 5 Deity/0 | not started / no judged player | American Civil War baseline Federals 0/12; Napoléon/Caesar hand attempts not won; Quest baseline not measured | `docs/play/handover/player.md`; experiments 01–04 pages |

## Shared pieces these players use

| Piece | What it gives a specialized player |
| --- | --- |
| `tools/player/seat.py`, `hand.py`, `judge.py`, `trial.py` | the seat protocol, human prompt, judged multi-seed runner and practice comparison |
| `tools/player/skills.py`, `landwar.py`, `fleet.py`, `purse.py`, `settling.py` | shared battle odds, paths, land war, landings, money/envoys, settling |
| `crates/engine/src/skills/{odds,landing,keep,purse,strike,envoys}*` | engine-side skills used by `character-1` sheets and `builtin-2` |
| `crates/engine/src/character.rs`, `character/*.txt` | shipped `character-1` registry and sheets (3 currently) |
| `tools/player/caesar.py`, `napoleon_hand.py` | scenario-specific helpers for a Lua scenario and hand play; not judged players |

## The rest of the deliverable to keep tracked

1. **Baseline matrix per scenario and seat** — experiments 01–04 (13 scenarios, 924 games, engine `caf8dbe1`), raw
   lines and pages in `results/`; a seat with 0/12 has no winning baseline and needs a specialized player or an honest
   failed attempt. Many of the 187 installed starts and the seven Fall of Rome variants have not had a baseline batch yet.
2. **Specialized catalogue** — this file: every winning and failed specialized player, its code/sheet, scenario/seat,
   judged fresh seeds, three-arm controls, frozen baseline beside it, and engine commit. Add new rows here when a
   player is written or judged; mark changed engine checks as new results, never overwrite old ones.
3. **Hand-play records before automation** — plans, diaries (including mistakes), judged criteria and replayable
   `.orders` in `docs/play/` on `play/*` branches; private index and working records in `totengine-walkthroughs`
   (`WORKFLOW.md`). A program is the replication of a hand-learned strategy; existing automation is not a hand win.
4. **Seed ledger** — used tuning/judged/final seeds per scenario in `docs/play/handover/player.md` and
   `characters.md`; new judgements need fresh seeds and a criterion committed in `totengine-lab` before play.
5. **Shared skills and engine AI** — `tools/player/` skills and `crates/engine/src/skills*`, `character*`, `ai/second*`;
   changes that could affect other seats need the general gate and `builtin-1`/`original-units-1` order checks.
6. **Scenario playability/inventory** — `scenarios/tested.md`/`tested.jsonl`, `scenarios/surveys/58f1fdaa/`, issue
   `Play: ...` faults and what is still broken (e.g. new scenarios that do not open).
7. **Provenance and credits** — which session or program wrote an artifact; whether a session used existing automation
   or learned a new strategy by hand; do not present prior wins as new.
8. **Open work and priorities** — failed/unjudged specialized players above, baseline failures without an artifact,
   scenarios not yet baseline-tested, and prompts/instructions for the sessions doing the work.
