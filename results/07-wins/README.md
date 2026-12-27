# Who wins which scenario?

*Made by `lab.py tables` from the raw games beside it.*

**Question.** Who wins which scenario, with which computer players?

**Answer.** In almost every scenario played so far the side whose objectives decide wins most often when it alone has the original's AI. With the original's AI for all it seldom wins.

**What counts as success.** A marginal or decisive victory by the scenario's own thresholds, a major objective counting three points as ToTPP counts it. Fixed before play: 24 seeds a line-up, in the order original's AI for all, ToTEngine's own for all, the side whose objectives decide alone with the original's AI (without such a side each in turn).

**Limits.** The game named for a win is the first seed with the best verdict, not a typical one; the share of wins says how likely it is. Scenarios without objectives cannot be won and are not here.

**Scenario.** Every scenario of the two installations that sets objectives. **Engine.** Alexander, American Revolution, Great War, Napoleon, American Civil War and Crusades: `11dc4157`; the others `ec784b70` or, since engine pull request 902, `310854f6`. Four games of each finished line-up were played again on `310854f6`: where they changed, the scenario is marked below. One line-up of Hannibal and two of World War II were not among them.

## Arms

| Arm | Line-up | Sheet | Seeds | Faulty | Civ | Start | Median | Lowest to highest | Won, stalemate, lost |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 2.5 | 0 to 19 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 3 | 0 to 17 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Hittites | 9 | 0 | 0 to 1 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 14 | 0 to 21 | 0, 2, 22 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 16.5 | 10 to 24 | 0, 1, 23 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Greeks | 4 | 5 | 3 to 8 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 3 | 1 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Sea Peoples | 1 | 8 | 1 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Babylonians | 7 | 5 | 0 to 11 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Hittites | 9 | 1 | 0 to 5 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Assyrians | 6 | 6.5 | 0 to 13 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Egyptians | 13 | 12 | 6 to 16 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 2 to 4 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Minor Powers | 7 | 4 | 3 to 9 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Sea Peoples, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Sea Peoples | 1 | 44.5 | 42 to 51 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Babylonians, ToTEngine's own for the others | `builtin-1,2=original-units-1` |  | 1-24 | 0 | Babylonians | 7 | 27.5 | 22 to 33 | 3, 21, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Hittites, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Hittites | 9 | 38 | 33 to 42 | 24, 0, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Assyrians, ToTEngine's own for the others | `builtin-1,4=original-units-1` |  | 1-24 | 0 | Assyrians | 6 | 33 | 26 to 37 | 20, 4, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Egyptians, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Egyptians | 13 | 31 | 25 to 36 | 17, 7, 0 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Greeks, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Greeks | 4 | 4 | 3 to 15 | 0, 0, 24 |
| Bronze Age, Ancient Empires 1200 BC: the original's for the Minor Powers, ToTEngine's own for the others | `builtin-1,7=original-units-1` |  | 1-24 | 0 | Minor Powers | 7 | 32 | 23 to 41 | 17, 7, 0 |
| Alexander the Great: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 8 | 7 to 13 | 0, 0, 24 |
| Alexander the Great: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 0 | 0 to 8 | 0, 0, 24 |
| Alexander the Great: the original's for the Macedonian Greeks, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | Macedonian Greeks | 7 | 22 | 13 to 29 | 16, 7, 1 |
| Hannibal: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 18 | 15 to 23 | 0, 0, 24 |
| Hannibal: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Carthaginians | 12 | 15 | 14 to 17 | 0, 0, 24 |
| Hannibal: the original's for the Carthaginians, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | Carthaginians | 12 | 20 | 15 to 29 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Roman Senate | 13 | 13 | 11 to 16 | 0, 17, 7 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Syrian Legions | 2 | 2 | 0 to 6 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Gauls | 3 | 6 | 2 to 9 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Egyptians | 9 | 10 | 10 to 13 | 0, 1, 23 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Parthians | 7 | 10 | 8 to 12 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Spanish Legions | 4 | 0 | 0 to 5 | 0, 0, 24 |
| Roman Civil Wars: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Cisalpine Legions | 2 | 2 | 0 to 5 | 0, 0, 24 |
| The Fall of Rome, the West Romans' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | West Romans | 35 | 30.5 | 11 to 40 | 2, 8, 14 |
| The Fall of Rome, the West Romans' version: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | West Romans | 35 | 20.5 | 11 to 29 | 0, 0, 24 |
| The Fall of Rome, the West Romans' version: the original's for the West Romans, ToTEngine's own for the others | `builtin-1,1=original-units-1` |  | 1-24 | 0 | West Romans | 35 | 52 | 45 to 61 | 24, 0, 0 |
| The Fall of Rome, the Byzantines' version: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Byzantines | 31 | 32 | 2 to 42 | 0, 7, 17 |
| The Crusades: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 3 | 0 to 36 | 0, 1, 23 |
| The Crusades: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 31 | 0 to 42 | 3, 10, 11 |
| The Crusades: the original's for the Seljuk Turks, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Seljuk Turks | 22 | 50 | 48 to 52 | 24, 0, 0 |
| The American Revolution: the original's AI for all | `original-units-1` |  | 1-24 | 0 | British | 6 | 14.5 | 10 to 24 | 1, 10, 13 |
| The American Revolution: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | British | 6 | 14 | 10 to 19 | 0, 6, 18 |
| The American Revolution: the original's for the British, ToTEngine's own for the others | `builtin-1,6=original-units-1` |  | 1-24 | 0 | British | 6 | 30 | 27 to 34 | 24, 0, 0 |
| The Age of Napoleon: the original's AI for all | `original-units-1` |  | 1-24 | 0 | French | 11 | 10 | 9 to 18 | 0, 1, 23 |
| The Age of Napoleon: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | French | 11 | 19 | 6 to 32 | 2, 18, 4 |
| The Age of Napoleon: the original's for the French, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | French | 11 | 27.5 | 11 to 36 | 13, 9, 2 |
| The American Civil War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Federals | 30 | 30.5 | 30 to 34 | 0, 0, 24 |
| The American Civil War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Federals | 30 | 32 | 28 to 35 | 0, 0, 24 |
| The American Civil War: the original's for the Federals, ToTEngine's own for the others | `builtin-1,5=original-units-1` |  | 1-24 | 0 | Federals | 30 | 47.5 | 45 to 54 | 21, 3, 0 |
| The Great War: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 33.5 | 0 to 43 | 0, 2, 22 |
| The Great War: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Central Powers | 23 | 14 | 5 to 24 | 0, 0, 24 |
| The Great War: the original's for the Central Powers, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Central Powers | 23 | 55 | 48 to 63 | 13, 11, 0 |
| World War II, Europe: the original's AI for all | `original-units-1` |  | 1-24 | 0 | Axis | 16 | 22 | 19 to 23 | 0, 24, 0 |
| World War II, Europe: ToTEngine's own for all | `builtin-1` |  | 1-24 | 0 | Axis | 16 | 22 | 20 to 26 | 0, 24, 0 |
| World War II, Europe: the original's for the Axis, ToTEngine's own for the others | `builtin-1,3=original-units-1` |  | 1-24 | 0 | Axis | 16 | 39.5 | 28 to 46 | 23, 1, 0 |

## The wins, and how to see them

Each command opens the game in the browser; for a window put `--features desktop --bin totdesktop` in place of `--bin totplay`. Run it in a checkout of the engine, with `CIVTOT_HOME` set to your own Test of Time installation. The same words give the same game until computer play changes.

### Bronze Age, Ancient Empires 1200 BC

**Sea Peoples**: decisive victory with 45 points, the original's for the Sea Peoples, ToTEngine's own for the others. They win 24 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=1 --bots=builtin-1,1=original-units-1 --follow=1
```

**Hittites**: marginal victory with 37 points, the original's for the Hittites, ToTEngine's own for the others. They win 24 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=1 --bots=builtin-1,3=original-units-1 --follow=3
```

**Assyrians**: marginal victory with 36 points, the original's for the Assyrians, ToTEngine's own for the others. They win 20 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=1 --bots=builtin-1,4=original-units-1 --follow=4
```

**Egyptians**: marginal victory with 34 points, the original's for the Egyptians, ToTEngine's own for the others. They win 17 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=3 --bots=builtin-1,5=original-units-1 --follow=5
```

**Minor Powers**: marginal victory with 30 points, the original's for the Minor Powers, ToTEngine's own for the others. They win 17 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=1 --bots=builtin-1,7=original-units-1 --follow=7
```

**Babylonians**: marginal victory with 30 points, the original's for the Babylonians, ToTEngine's own for the others. They win 3 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ToT_AE-1200BC/ae-1200b.scn --seed=4 --bots=builtin-1,2=original-units-1 --follow=2
```

### Alexander the Great

Of the Multiplayer Gold Edition: copy `SCENARIO/ALEXANDR` from there to `Scenario/ALEXANDR` in your Test of Time installation.

**Macedonian Greeks**: decisive victory with 28 points, the original's for the Macedonian Greeks, ToTEngine's own for the others. They win 16 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/ALEXANDR/Alexandr.scn --seed=1 --bots=builtin-1,1=original-units-1 --follow=1
```

### Hannibal

No win. The best game: the Carthaginians, stalemate with 29 points, the original's for the Carthaginians, ToTEngine's own for the others.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/Hannibal/Hannibal.scn --seed=2 --bots=builtin-1,6=original-units-1 --follow=6
```

### Roman Civil Wars

No win. The best game: the Roman Senate, stalemate with 16 points, the original's AI for all.

```bash
cargo run --release -p totui --bin totplay -- "--watch=Scenario/Roman Civil Wars/RomCivWars.SCN" --seed=17 --bots=original-units-1 --follow=1
```

### The Fall of Rome, the West Romans' version

**West Romans**: decisive victory with 61 points, the original's for the West Romans, ToTEngine's own for the others. They win 24 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=FallRome/SCN/ROMFALL_WRE.scn --seed=1 --bots=builtin-1,1=original-units-1 --follow=1
```

**West Romans, the closest contest**: marginal victory with 40 points, the original's AI for all. They win 2 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=FallRome/SCN/ROMFALL_WRE.scn --seed=16 --bots=original-units-1 --follow=1
```

### The Fall of Rome, the Byzantines' version

No win. The best game: the Byzantines, stalemate with 42 points, the original's AI for all.

```bash
cargo run --release -p totui --bin totplay -- --watch=FallRome/SCN/ROMFALL_ERE.scn --seed=9 --bots=original-units-1 --follow=6
```

### The Crusades

> **Measured before engine pull request 902; the commands do not give these games any more.** Since then an event of this scenario moves the computer's units as its author meant. It is played again.

Of the Multiplayer Gold Edition: copy `SCENARIO/CRUSADES` from there to `Scenario/CRUSADES` in your Test of Time installation.

**Seljuk Turks**: decisive victory with 51 points, the original's for the Seljuk Turks, ToTEngine's own for the others. They win 24 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/CRUSADES/crusades.scn --seed=1 --bots=builtin-1,5=original-units-1 --follow=5
```

**Seljuk Turks, the closest contest**: marginal victory with 42 points, ToTEngine's own for all. They win 3 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/CRUSADES/crusades.scn --seed=12 --bots=builtin-1 --follow=5
```

### The American Revolution

> **Measured before engine pull request 902; the commands do not give these games any more.** A fault of the original's AI was found in this scenario besides: once the space-race wonder stands, the cities of those who know the advance for a spaceship part choose nothing new to build. So its results are not sound; they are played again after the repair.

Of the Multiplayer Gold Edition: copy `SCENARIO/INDEPEND` from there to `Scenario/INDEPEND` in your Test of Time installation.

**British**: decisive victory with 31 points, the original's for the British, ToTEngine's own for the others. They win 24 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/INDEPEND/independ.scn --seed=2 --bots=builtin-1,6=original-units-1 --follow=6
```

**British, the closest contest**: marginal victory with 24 points, the original's AI for all. They win 1 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/INDEPEND/independ.scn --seed=1 --bots=original-units-1 --follow=6
```

### The Age of Napoleon

> **Measured before engine pull request 902; the commands do not give these games any more.** A fault of the original's AI was found in this scenario besides: once the space-race wonder stands, the cities of those who know the advance for a spaceship part choose nothing new to build. So its results are not sound; they are played again after the repair.

Of the Multiplayer Gold Edition: copy `SCENARIO/NAPOLEON` from there to `Scenario/NAPOLEON` in your Test of Time installation.

**French**: marginal victory with 36 points, the original's for the French, ToTEngine's own for the others. They win 13 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/NAPOLEON/napoleon.SCN --seed=1 --bots=builtin-1,3=original-units-1 --follow=3
```

**French, the closest contest**: marginal victory with 32 points, ToTEngine's own for all. They win 2 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/NAPOLEON/napoleon.SCN --seed=1 --bots=builtin-1 --follow=3
```

### The American Civil War

> **Measured before engine pull request 902; the commands do not give these games any more.** Since then an event of this scenario moves the computer's units as its author meant. It is played again.

Of the Multiplayer Gold Edition: copy `SCENARIO/CIVILWAR` from there to `Scenario/CIVILWAR` in your Test of Time installation.

**Federals**: decisive victory with 54 points, the original's for the Federals, ToTEngine's own for the others. They win 21 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/CIVILWAR/civilwar.SCN --seed=21 --bots=builtin-1,5=original-units-1 --follow=5
```

### The Great War

> **Measured before engine pull request 902; the commands do not give these games any more.** Since then an event of this scenario moves the computer's units as its author meant. It is played again.

Of the Multiplayer Gold Edition: copy `SCENARIO/WW1` from there to `Scenario/WW1` in your Test of Time installation.

**Central Powers**: marginal victory with 55 points, the original's for the Central Powers, ToTEngine's own for the others. They win 13 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/WW1/WW1.SCN --seed=1 --bots=builtin-1,3=original-units-1 --follow=3
```

### World War II, Europe

Of the Multiplayer Gold Edition: copy `WWII.SCN and WWII.TXT` from there to `Scenario/WWII` in your Test of Time installation.

**Axis**: marginal victory with 37 points, the original's for the Axis, ToTEngine's own for the others. They win 23 of 24 games so.

```bash
cargo run --release -p totui --bin totplay -- --watch=Scenario/WWII/WWII.SCN --seed=1 --bots=builtin-1,3=original-units-1 --follow=3
```

## Still being played

The Rise of Rome, Roman Civil Wars, Constantine, The Fall of Rome, The Fall of Rome, the Byzantines' version, The Fall of Rome, the Huns' version, The Fall of Rome, the Vandals' version, The Fall of Rome, the Visigoths' version, The Fall of Rome, the Francs' version, The Fall of Rome, the Anglo-Saxons' version, The Fall of Great Kesh, Jihad, the Rise of Islam, The Conquest of Britain, The Mongol Horde, East Wind, Rain, Total War, The Alien Invasion, Atolon, Zeus, Hidden.
