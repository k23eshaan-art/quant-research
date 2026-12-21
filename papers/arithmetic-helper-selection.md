# Can a better arithmetic shortcut on small puzzles survive a stronger baseline?

Eshaan Kumar · 21 December 2026 · Computational experiment

In 60 synthetic puzzles, ranking intermediate numbers by the operations needed to reach several targets saved 13 instructions relative to the earlier search. On 1,000 [Santa 2026](https://www.kaggle.com/competitions/santa-2026) puzzles, the same idea saved zero against a substantially stronger starting solution.

## Why a numerical center can mislead

Start with 2, 3 and 5. Ask for 30, 60, 90, 120 and 150. The middle observations of the combined list are 30 and 60. Every point between them minimizes the sum of absolute numerical distances. That criterion cannot distinguish 45 from 30.

The calculator can build 15 by multiplying 3 and 5, then double it to reach 30. From 30 it can use 2, 3 and 5 to produce 60, 90 and 150. Doubling 60 finishes the set. Six operations suffice. The example illustrates a useful distinction between closeness on the number line and the cost of a reusable construction. It makes no optimality claim.

## Paired experiment

Each method started from the same program for each puzzle. The search retained the calculations required by untouched targets and tried to replace a group of dependent calculations. The ranking determined which helpers could enter a bounded optimization. A candidate counted only after replay. Lower totals are better.

| Ranking on the same 60 synthetic cases | Total instructions | Saved vs. starting programs |
| --- | ---: | ---: |
| Starting programs | 513 | 0 |
| Existing ranking | 506 | 7 |
| Numerical center | 507 | 6 |
| Operation-based ranking without propagation | 502 | 11 |
| Operation-based ranking with propagation | **493** | **20** |

The operation-based ranking rewards a candidate that can serve several distinct targets. A queue propagates shorter distances backward through feasible arithmetic relationships. This is a heuristic because a short route can depend on another operand that costs extra to construct. The final check charges for the actual program.

The propagated variant beat the existing ranking on 12 cases, tied on 48 and lost on none. Turning off propagation cost nine instructions in total. The synthetic generator deliberately creates shared arithmetic structure, so the comparison describes that family.

## Do several complementary helpers help?

The existing method ranked candidates individually. The alternative selected a group by how much additional coverage each candidate supplied. A target could be reachable through several helpers, but only its best connection counted toward coverage.

| Test | Individual ranking | Up to four helpers | Up to five helpers |
| --- | ---: | ---: | ---: |
| Original 60 cases, four slots | 493 | 492 | Capped at four |
| Fresh 120 cases, six slots | 972 | 972 | 972 |
| 1,000 competition puzzles | 124,161 | 124,161 | 124,161 |

On the first sample, four wins and three losses produced a one-instruction gain. On the fresh sample, each joint variant improved one case and worsened one. Taking the best verified program per case across methods gave 971. This is a portfolio result, not a score achieved by any individual ranking.

## Why the competition result matters

The starting score of 124,161 incorporated the [public portfolio and its credited contributors](https://www.kaggle.com/datasets/ozertuu/santa-2026-sota-portfolio-programs). Updated public programs supplied all 14 instructions saved from the previous 124,175. The helper experiments claim none of that gain.

The four- and five-helper variants changed candidate lists on 726 and 826 puzzles respectively. Neither produced a shorter accepted program. The runs used one group of up to seven targets per puzzle. The earlier ranking and the two alternatives hit time limits on 37, 34 and 32 cases respectively. The results rule out neither better group selection nor gains from longer runs.

A separate check returned to the older solutions for 13 puzzles known to have shorter programs. Six group choices per puzzle failed to recover any of those improvements with any of the three rankings. This motivates testing which dependencies to replace before spending more time refining candidate scores.

## Evidence boundary

This note reports aggregate results from a bounded search. The solver, puzzle-level data, private logs and submissions are excluded. The synthetic and competition tasks differ in scale, construction and starting quality. The experiment cannot identify which difference explains the loss of improvement.
