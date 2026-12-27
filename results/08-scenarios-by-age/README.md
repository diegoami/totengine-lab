# Which scenarios play, by age?

*Kept as reported: two tables, each scenario played once with each kind of computer player for all, seed 1. They say that a scenario plays, not who usually wins it.*

**Question.** Which of the installed scenarios, and of those made for Test of Time on the Scenario League wiki, play to their end in ToTEngine?

**Answer.** Nearly all of the installed ones, of both editions; of the wiki's 60 those that can be had and have one map. The tables name what stops the others.

- [Scenario League, by age](scenario-league.md), as data: [scenario-league.tsv](scenario-league.tsv)
- The installed ones below, as data: [installed.txt](installed.txt)

## Every scenario to its end, by age

*Engine run*, `cargo run --release -p totui --example scenario_table -- HOME SECONDS PART`: every seat with the same AI, seed 1, to the scenario's own limit of turns, or a hundred turns where it has none. As data, with civs, thresholds, who held what at the end and the verdict: [`scenarios-by-age.txt`](../../evidence/scenarios-by-age.txt), a line a scenario. The Fall of Rome's seven files for its civs are in there too. Seconds are of a busy machine. Nine of the scenarios were played again on the last state of the branch: the same ends to the last bit.

| Age | Scenario | From, to | The original's AI | ToTEngine's own AI |
| --- | --- | --- | --- | --- |
| Ancient | Ancient Empires 3500 BC | 3500 B.C. to A.D. 0 | to the end, 40 s | to the end, 63 s |
| Ancient | Ancient Empires 1200 BC | 1200 B.C. to 455 B.C. | to the end, 20 s | to the end, 45 s |
| Ancient | Alexander the Great | Oct 335 to Mar 322 | to the end, 6 s | to the end, 26 s |
| Ancient | The Rise of Rome | 278 B.C. to 28 B.C. | to the end, 21 s | to the end, 77 s |
| Ancient | Hannibal | Oct 219 to Sept 202 | to the end, 79 s | to the end, 263 s |
| Ancient | Roman Civil Wars | Dec 55 to Feb 27 | to the end, 51 s | to the end, 110 s |
| Ancient | Warring States | Feb 116 to Mar 34 | no game | no game |
| Ancient | Constantine | Aug 306 to June 337 | to the end, 68 s | to the end, 163 s |
| Ancient | The Fall of Rome | Dec 429 to Mar 476 | to the end, 18 s | to the end, 41 s |
| Medieval | The Fall of Great Kesh | A.D. 569 to A.D. 868 | to the end, 218 s | to the end, 349 s |
| Medieval | Jihad, the Rise of Islam | A.D. 632 to A.D. 756 | to the end, 13 s | to the end, 32 s |
| Medieval | Cross and Crescent | A.D. 699 to A.D. 1099 | to the end, 50 s | to the end, 399 s |
| Medieval | The Conquest of Britain | Feb 1066 to Feb 1072 | to the end, 2 s | to the end, 5 s |
| Medieval | The Crusades | A.D. 1096 to A.D. 1220 | to the end, 13 s | to the end, 76 s |
| Medieval | The Mongol Horde | A.D. 1209 to A.D. 1328 | to the end, 7 s | to the end, 75 s |
| Medieval | Samurai | A.D. 1301 to A.D. 1749 | to the end, 12 s | to the end, 82 s |
| Early modern | The Age of Discovery | A.D. 1492 to A.D. 1741 | to the end, 108 s | to the end, 220 s |
| Early modern | Settle Cali. | A.D. 1699 to A.D. 1899 | to the end, 4 s | to the end, 8 s |
| Early modern | The American Revolution | Aug 1776 to Jan 1783 | to the end, 3 s | to the end, 20 s |
| Napoleonic | The Age of Napoleon | July 1798 to May 1818 | to the end, 12 s | to the end, 64 s |
| Industrial | The World of Jules Verne | Apr 1861 to Feb 1911 | to the end, 95 s | to the end, 151 s |
| Industrial | The American Civil War | July 1861 to June 1868 | to the end, 12 s | to the end, 20 s |
| World wars | The Great War | Aug 1914 to Jan 1920 | to the end, 16 s | to the end, 39 s |
| World wars | World War II, Europe | June 1940 to Dec 1947 | to the end, 13 s | to the end, 72 s |
| World wars | East Wind, Rain | Dec 1941 to Sept 1945 | to the end, 11 s | to the end, 52 s |
| Modern and near future | Gulf War | Jan 1991 to Mar 1995 | to the end, 28 s | to the end, 17 s |
| Modern and near future | Total War | Dec 1979 to Aug 1990 | to the end, 83 s | to the end, 116 s |
| Modern and near future | The Alien Invasion | A.D. 1998 to A.D. 2147 | to the end, 23 s | to the end, 7 s |
| Modern and near future | X-COM | Jan 2008 to Jan 2035 | conquest by Aliens, turn 78, 3 s | to the end, 51 s |
| Modern and near future | USA 2010 | A.D. 2010 to A.D. 2359 | to the end, 110 s | to the end, 522 s |
| Modern and near future | Paradise World | A.D. 2310 to A.D. 2701 | conquest by Americans, turn 284, 33 s | to the end, 29 s |
| Modern and near future | Mammoth | A.D. 2250 to A.D. 2600 | to the end, 55 s | to the end, 217 s |
| Long spans of history | The New World | 4000 B.C. to no limit | 100 turns, 2 s | 100 turns, 1 s |
| Long spans of history | Atlantis | 9970 B.C. to A.D. 2000 | to the end, 213 s | to the end, 184 s |
| Long spans of history | Bears at Play | 3900 B.C. to no limit | 100 turns, 1 s | 100 turns, 1 s |
| Long spans of history | Santa is Coming | 3880 B.C. to no limit | 100 turns, 1 s | 100 turns, 1 s |
| Long spans of history | Battle of the Sexes | A.D. 1 to A.D. 1949 | to the end, 219 s | to the end, 956 s |
| Long spans of history | Atolon | A.D. 1 to A.D. 1000 | to the end, 6 s | to the end, 7 s |
| Long spans of history | Hidden | A.D. 1500 to A.D. 1949 | to the end, 50 s | to the end, 61 s |
| Long spans of history | Zeus | A.D. 1000 to A.D. 1745 | to the end, 15 s | to the end, 26 s |
| Other worlds | The Age of Reptiles | 500 MillionB.C. to 65 MillionB.C. | to the end, 80 s | to the end, 364 s |
| Other worlds | Civ-Life! | 3600 M.A. to A.D. 0 | to the end, 53 s | to the end, 29 s |
| Other worlds | Midgard (Fantastic Worlds) | Y.E.D. 15 to Y.E.D. 4005 | to the end, 86 s | to the end, 450 s |
| Other worlds | Midgard (Test of Time) | Hel 10 to Bor 59 | not offered: it has 4 maps, and the original's AI moves on one here | ended by an event, turn 221, 13 s |
| Other worlds | Master of Magic | Jan 1400 to Dec 1440 | to the end, 11 s | to the end, 11 s |
| Other worlds | Mars Now! | N.B. 1 to N.B. 400 | to the end, 39 s | to the end, 12 s |
| Other worlds | Ice Planet | A.D. 3981 to A.D. 4981 | to the end, 208 s | to the end, 398 s |
| Other worlds | Master of Orion | A.D. 3500 to A.D. 4000 | to the end, 201 s | to the end, 398 s |
| Other worlds | After the Apocalypse | A.D. 25 to A.D. 274 | to the end, 28 s | to the end, 385 s |

What stops a game: **Warring States** has all 120 cities on its second map, and only the first is played, so nothing happens; whether several maps are to be played is the owner's decision. **Midgard** of Test of Time has four maps and is played on the first, by ToTEngine's own AI alone. X-COM and Paradise World can end early because one civ has conquered the others.
