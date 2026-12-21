# Does the FX spread close more slowly, or did the sample change?

Eshaan Kumar · 22 December 2026 · Working paper

The average movement toward a fitted equilibrium grew at every horizon from one to twelve hours when each horizon used its own starting observations. When all five measurements began at the same twelve observations, the four-hour estimate changed sign. The apparent steady increase disappeared.

## Two ways to build a horizon table

The author's 1 November 2026 research archive contains 29,987 aligned five-minute observations of EUR/USD and GBP/USD from a previously studied training period. The recorded date labels span 27 February to 23 July 2026. Their historical UTC offsets were unresolved.

The study measured the signed change in a log-price spread relative to its starting deviation from a fitted equilibrium. It froze the hedge and reference at the starting observation. A positive value means movement in the initial direction of equilibrium. A sufficiently large overshoot can still leave the final value farther away.

Each horizon first used its own grid, with consecutive starts spaced one horizon apart. Windows spanning gaps were excluded. The analysis focused on observations in the upper 5% tail of a divergence measure relative to its prior history. A second calculation used the longest grid throughout and required an uninterrupted twelve-hour path. Of 165 eligible starts on that grid, 12 met the extreme criterion.

## What changes when the start is held fixed?

Units are log-spread basis points per unit of first-leg exposure. Brackets show the archive's nominal 95% five-day block intervals for each mean. The last column subtracts the horizon-specific estimate from the common-start estimate using the displayed numbers.

| Observation hours | Own-grid starts | Own-grid mean [interval] | Same 12 starts, mean [interval] | Difference |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 163 | +0.042 [−0.479, +0.682] | +1.376 [−1.473, +3.837] | +1.334 |
| 2 | 80 | +0.596 [−0.497, +1.914] | +1.851 [−0.431, +4.012] | +1.255 |
| 4 | 38 | +0.880 [−1.541, +3.295] | −2.080 [−5.766, +2.244] | −2.960 |
| 8 | 14 | +1.830 [−5.295, +10.103] | +0.314 [−7.869, +10.471] | −1.516 |
| 12 | 12 | +4.754 [−4.902, +19.297] | +4.754 [−4.902, +19.297] | 0.000 |

The twelve-hour estimates coincide by construction. The other rows can change because grid spacing and the complete-path requirement alter which periods contribute. The eight-hour grid, for example, does not contain every twelve-hour start.

## A contrast that reverses direction

On the separate grids, the change in mean convergence between two and four hours is 0.880 − 0.596 = **+0.284** basis points. On the same twelve starts it is −2.080 − 1.851 = **−3.931** basis points.

The second contrast measures the average additional signed movement during hours two to four on those twelve paths. The first combines different groups of observations. The contrast shifts by 4.215 basis points, but the aggregate table cannot provide an uncertainty interval for that shift. The rows are dependent, so subtracting confidence limits would be misleading.

At twelve hours, only five of the twelve paths moved toward equilibrium. The median was −0.988 basis points despite a positive mean of 4.754. All reported mean intervals include zero. Neither grid establishes a reliable benefit from waiting longer.

## Which comparison should a researcher use?

For change over time within a fixed group of episodes, follow the same starts and estimate paired differences. For the typical outcome among all eligible starts at a particular horizon, the broader horizon-specific grid answers a different question. Requiring a complete future path narrows the population and may select unusually uninterrupted periods. A researcher cannot generally know in real time which paths will remain complete.

## Evidence and limits

This is an exploratory reanalysis of archived aggregates. The [hedge attribution study](rolling-fx-hedge.md) held the starting observations fixed and changed the reference. This study freezes the reference and changes the starting observations. The [earlier overview](https://github.com/k23eshaan-art/General-Research/blob/main/study.md) compared forecast losses across the broader sample. Here the outcome is directional movement among selected extremes.

The historical calculations were not rerun. Differences and contrasts were recomputed from the archived table with AI assistance. No holdout data, executable prices, trading rules or account returns are included.
