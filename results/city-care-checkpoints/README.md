# City care checkpoint diagnostics

Each pair starts at the same verified hand checkpoint in the five-year *Seeds of Greatness* variant and runs to the same turn. Both arms use ToTEngine `7a85c9db`, Prince (2), Roving Bands (1), the side's scenario events and six `original-units-1` rivals. The control ends its turns with stock answers. The treatment adds the listed city-care orders with the same answers. These are development diagnostics on reused seeds. Campaign wins require a complete game and fresh seeds. [City-care code and runner](https://github.com/diegoami/totengine/tree/play/campaign-city-care/tools/player) · [Starting checkpoints](https://github.com/diegoami/totengine-walkthroughs/tree/play/ae3500-hand-practice/campaigns)

| Checkpoint and end turn | Treatment | Control and treatment results |
| --- | --- | --- |
| [Greece, Argos T394–401](argos.json) · 32106 | Garrison, 20 gold reserve | Control lost Argos. Treatment retained it with two infantry and no walls. The treatment rushed two builds and finished with 89 gold versus 209 in control. |
| [Persia, Hamadan T385–397](hamadan.json) · 32105 | Garrison, eight infantry requested at Hamadan | Both held Hamadan. Treatment ended with eight infantry there versus two in control. Both lost two units overall and ended with 78 gold. The idle control differs from the earlier hand branch that lost the city. |
| [Egypt, Monarchy T208–211](monarchy.json) · 32104 | Rehome units from towns with a shield deficit | Control lost three units. Treatment rehomed two and lost one. Both ended with 262 gold. The hand repair had saved all three threatened units. |
| [Egypt, Tanis T244–247](tanis.json) · 32104 | Prepare a local entertainer and check support deficits | Both reached size six. Control reported disorder at all three checkpoints after the start. Treatment remained orderly and collected one less food and one less shield per turn at Tanis by T247. |
| [Babylon, Ur T276–280](ur.json) · 20030 | Prepare a local entertainer | Both grew to size four and stayed orderly. Treatment gained one food per turn versus three in the control. This preventive edit cost output without an observed benefit. |

The outcome measures local choices. Different movement and combat orders can change later events even at the same seed. The next comparison should keep the rest of the custom player fixed and isolate one helper at a time before using a fresh seed group.

## Full-game diagnostic on the original calendar

I also replayed development seed 782403 from the start as Babylon, with the original-calendar staged file, Prince (2), Roving Bands (1), six `original-units-1` opponents and engine `7a85c9db`. In this comparison the control actually runs the frozen Babylon player.

| Policy | End | Home-city orders |
| --- | --- | ---: |
| [Frozen player](babylon-control.json) | 4/7 stalemate at T352 | 0 |
| [Support only, actual deficits](babylon-deficit-only.json) | Same 4/7 result and identical orders | 0 |
| [Support including zero spare shields](babylon-proactive.json) | Defeat at T261 | 3 |

The first proactive transfer was a Skirmisher from Ur to Uruk at T56. Ur showed zero net shields and Uruk showed two before the order. Replaying the aggressive arm confirmed the defeat. The branch does not isolate a particular transfer as its cause. The default helper now acts on actual deficits and leaves the zero-shield trigger available for explicit trials. Both diagnostic records use the same reused seed. [Frozen orders](babylon-control.orders) · [Proactive orders](babylon-proactive.orders)
