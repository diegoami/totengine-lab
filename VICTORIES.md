# Victories

*Made by `lab.py tables` from the raw games in `results/`.*

Two kinds of victory, in this order:

1. [Won by a plan](#won-by-a-plan): a program plays one side by a strategy that is written down here. This is how to win.
2. [Computer players among themselves](#computer-players-among-themselves): which side comes out ahead, with which AI. This is no way to win.

None of this says how the original game would end a scenario.

## Won by a plan

A **player program with a strategy** plays one side, straight through and with nothing taken back; the computer plays the others. The strategy is written down, and was found by playing. *The original's AI in the seat*: how often the side wins when the computer plays it too. *Only ends its turns*: when nobody does.

| Age | Scenario | Side played | Strategy | Application | Against | Won | The original's AI in the seat | Only ends its turns | Verdict | Seed | Commit | Watch it | Games |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | --- | ---: | --- | --- | --- |

**Watch it** opens the recorded game of that seed in the browser, on the map; for a window of its own put `--features desktop --bin totdesktop` in place of `--bin totplay`. The keys 1 to 4 set the speed, and 1 shows the most. At the end it says whether the board is the recorded one. It needs a checkout of the commit, your own Test of Time with the scenario in its folder, and:

```bash
export CIVTOT_HOME=/path/to/CIVTOT
```

## Computer players among themselves

Which side comes out ahead, with which AI, in which application. Nobody plays to a plan here, and a seed only starts the same game again.

- **Two rows a kind of player**: the *likeliest* win is the line-up in which that player wins most often; the *closest* the one whose share of wins is nearest to one half. *Only* means there is no second.
- **Won** counts all games of the line-up. The verdict and the points are those of the one game that the seed and the command show: a decisive victory if there is one, else a marginal one, the first seed of that kind.
- **A seed belongs to its application.** The same number starts another game elsewhere, so two applications can be compared by how often a side wins, never game by game.
- **Points** are the scenario's objectives, a major one three. Verdicts go by the scenario's own thresholds; who alone is left before the last turn has won decisively.
- **To watch one** in ToTEngine you need your own Test of Time: [once and every time](https://github.com/diegoami/totengine/issues/905), [where each scenario comes from](https://github.com/diegoami/totengine/blob/main/docs/scenarios.md). In the OpenCiv2 lab: [its recorded games](https://github.com/diegoami/openciv2_lab/tree/claude/tot-support/docs/tot-games), by the commit named here.

| Age | Scenario | Application | AI in the winner's seat | AI in the others | Winner | Win | Verdict | Points | Won | Seed | Commit | Command |
| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
