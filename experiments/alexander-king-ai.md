# Alexander King route transfer

Use the stock seat at ebcf3c06 and the same scenario installation as the
Macedonian King hand win on seed 31801. Native Deity (5) and Restless Tribes
(2). Override to King (3), keep Restless Tribes (2), and use
original-units-1 in all six rival seats. Every game starts from turn one.

Use seed 32001 for development and debugging. After development, freeze the
player before the first full run on unused seed 32101. The primary outcome is
an engine victory at the turn-150 deadline with at least 21/30 objectives.
Record settings, result, score, board hash, and the player's orders. Compare
city milestones with the hand route. This is a one-game transfer check for a
specific player, with no control arms or judged win-rate claim. If a revised
player is tested, retire the first seed and use 32102, 32103, and so on in
order. Keep all completed transfer results.

## Winning-version follow-up

The hand seed and seeds 32001 and 32101–32104 are available for development
comparisons. The next transfer seed is **32105**. Keep the chosen source and
opening data fixed from the first order to the deadline. The pass condition
is the same engine victory and 21/30 threshold. If a candidate fails, keep
that result and make a policy change before another transfer on the next
unused seed. A single pass verifies the launcher's reproduction seed.

On the next revision, run one fixed batch on unused seeds **32108–32111**.
The same program plays all four games. Source SHA-256
`bdcfab80dae924f399c571daa5eb9b1159ce0e84d7dfe284fdfe3bfbdfc2f67d`.
Opening data SHA-256
`da1a17883779bdc878fba1af19120eb25544baaef3a7cd89fa2a29394f4e37cd`.
Keep all outcomes, including errors. If there is a pass, use the lowest
winning seed for the desktop reproduction. This small transfer batch has
no control arms.

Seed 32112 tested a revised siege scout, which advances to reveal defenders
before the artillery fires. That candidate closed at 17/30. For the next
transfer, test seeds **32113–32115** with a single frozen player that keeps
the siege train together and prioritizes reinforcements when Gaza falls
late. The prediction is that a late Gaza capture can still lead to an
assault on Memphis. Apply the same pass condition and keep all results.
Source SHA-256
`6bdeafe0a23e7f36863322c4cc983c2c705323f8dc78d4723d9a42c2ddd2aa98`.
The opening data digest is unchanged. Use the lowest qualifying seed for
the launcher.
