# When refitting a currency hedge creates apparent convergence

Eshaan Kumar · Empirical methods note · 2 December 2026

## Abstract

A two-hour convergence estimate on EUR/USD and GBP/USD falls from 7.861 basis points to 0.596 when the hedge reference is held at its entry value. Both estimates describe the same 80 selected origins. The difference measures movement of the fitted reference during the holding interval. This is a retrospective attribution on training data. The sample does not establish after-cost returns.

## Economic identity and design

Let x and y be log GBP/USD and log EUR/USD. With a unit hedge, y − x is log synthetic EUR/GBP. Changes in that cross are economically meaningful even when both USD pairs move together. A fitted slope alone supplies no reason for the cross to return to a previous level.

The dataset contains 29,987 common five-minute bars from 27 February through 23 July 2026 on the feed clock. There are 24 gaps, which the analysis leaves unfilled. The synthetic cross fell 2.62% from first to last observation. For the headline comparison, take the archived two-hour origins selected by the original upper-tail OU-level screen. Preserve each origin, direction and endpoint. Evaluate the endpoint residual twice using the original hedge coefficients and the newly fitted coefficients.

For a regression residual y − a − bx, the endpoint difference between the two measurements is exactly the change in the fitted value at the endpoint x. This identity requires no distributional assumption. Orienting each change in the original convergence direction makes the sample means additive.

## Two-hour attribution

| Measurement on 80 origins | Mean convergence, bp |
|---|---:|
| Using the refitted endpoint residual | 7.861 |
| Adjustment for movement of the reference | −7.265 |
| Holding the entry hedge fixed | 0.596 |

Rounding aside, adding the adjustment to the refitted result recovers the frozen result. An investor who retains the original legs does not receive cash when a statistician revises the regression. An investor who actually rehedges needs a self-financing ledger that books every change of position and its cost.

## Interpretation and replication boundary

The estimates come from the archived Mission 8 spread-accounting table, using the 24-bar horizon and the original OU-level tail. Changing to an OLS-selected tail changes the observations and the answer. Neither the origins nor the multiple horizons were freshly selected for confirmation. The small positive frozen mean has no uncertainty interval here and excludes execution costs. The dataset used in this decomposition lacks the directly quoted cross, so it cannot allocate the change between ordinary EUR/GBP repricing and temporary mispricing. A confirmation study would freeze the hedge and selection rule before a new period and report net leg-level P&L.

