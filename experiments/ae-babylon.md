# Ancient Empires 3500 BC, Babylon, Prince

Can the hand-derived Babylon player win at least one of 24 fresh games? A single win demonstrates feasibility. Report all wins and losses without claiming superiority.

* Freeze diegoami/totengine at `828d221bc5c83950f501a00389de8241b99c13e6`, with the engine built in its own worktree at parent `de153e9b`. The only difference is the new Python player.
* Use seeds **782401 through 782424 inclusive** once per arm. Neither seed 20030 nor any other practice game counts.
* Play seat 2 in the separate staged Babylon copy, Prince (2) and Roving Bands (1), with six original-units-1 rivals. Compare tools/player/ae_babylon.py via judge.py, judge.py --idle and arena original-units-1 in all seats. Use the same events and engine throughout.
* Count a deadline Marginal Victory or Decisive Victory (five or seven objectives, turn 352). Count elimination, a crash, a hang, an absent verdict or a missing game as a loss. Report any gaps. No reruns to replace results. Retain the raw results for all three arms and program and idle orders.
* Report beside [experiment 04](../results/04-one-seat-wins/README.md), unchanged. That historic Babylon baseline used the original difficulty and barbarian settings on seeds 1–12, a different experiment.
