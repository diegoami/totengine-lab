# Ancient Empires 3500 BC • Assyria

Can the Assyrian siege program win at least one of 24 games on seeds 23501 through 23524 inclusive? This is a feasibility test. No claim of superiority follows from a single win.

Freeze all three arms at diegoami/totengine commit 65afc19c44df532b26d850ce0a54491941c3f1f9 (engine source fbab9f1d). Use the Assyrian staged folder in every game. Seat 3 plays ae3500.py, idle via judge.py, or original-units-1 via arena. Every other seat always plays original-units-1. Compare separately with [experiment 04](../results/04-one-seat-wins/README.md), never pool the seeds.

Count only a marginal or decisive victory at turn 352 (at least five or all seven objectives). Count elimination, a missing verdict, a crash or a hang as a loss. Report any gaps and all 24 seeds per arm. No restarts to improve a result. Save orders for the first winning seed numerically, or the first completed deadline game if there are no wins, or the first elimination if none reach the deadline. No changes after the test starts.
