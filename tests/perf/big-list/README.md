# roop.behaviour.big-list

A big tree costs no more renders than a small one: renders come only from the causes of API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop), never from the tree's size. Both cases are `Tier: stress` ([scale.md](../../scale.md#5-tiers-what-runs-when)), run before a release.

| Case | Category | Check | About |
|---|---|---|---|
| [edges-ten-thousand-rows](edges-ten-thousand-rows.kav) | edges | positive | 10,000 rows, no events: 1 render |
| [edges-one-click-in-ten-thousand-keyed-rows](edges-one-click-in-ten-thousand-keyed-rows.kav) | edges | positive | 10,000 keyed rows, one click: 2 renders, one row changed |

The clicked row is the fourth, which lies inside the 300 px window: the API doesn't say whether a scripted click may land on an element outside the window.
