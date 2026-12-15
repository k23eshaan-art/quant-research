# How 575 threshold exceedances produced zero qualifying events

Eshaan Kumar · Empirical methods note · 15 December 2026

## Finding

In one FX validation sample, 575 bars cleared the least restrictive of three initial screens. Even the strictest screen retained 240 bars. No bar qualified for entry under the full decision process. The observed count of qualifying entries is zero. The outcome distribution conditional on entry is unobserved.

## Design

This note reanalyses aggregate counts from an offline audit dated 30 October 2026. It shares the underlying study with [the point and interval forecast paper](fx-interval-coverage-and-point-error.md). That paper compares forecast losses. This note examines how the population changes between initial screening and final eligibility. These are complementary analyses of the same data.

The audit used an earlier calibration segment to set three ordered cutoffs for one score. It counted exceedances on supported observations in later training and validation. The cutoffs were kept fixed across those periods. Names A through C indicate increasing strictness. Numerical settings and implementation rules are withheld.

| Screen | Later-training exceedances | Validation exceedances | Qualifying training events | Validation entries |
|---|---:|---:|---:|---:|
| A | 27 | 575 | 0 | 0 |
| B | 0 | 362 | 0 | 0 |
| C | 0 | 240 | 0 | 0 |

## Counting distinct observations

These are nested screens. Adding the three validation counts gives 1,177 screen matches but counts some bars repeatedly. Subtraction recovers three mutually exclusive groups among the 575 bars clearing A.

| Highest screen cleared | Bars | Share of A |
|---|---:|---:|
| A only | 213 | 37.0% |
| B but not C | 122 | 21.2% |
| C | 240 | 41.7% |

Shares are independently rounded. The strictest group was the largest of the three. These counts concern bars. Several consecutive bars can represent the same underlying move.

## Where eligibility disappeared

The archived diagnostics identify a condition that failed across all 4,161 supported validation forecast rows. The model’s projected convergence was insufficient for the specified horizon. Changing the initial screen alone could not overcome that condition on those rows. A separate diagnostic that omitted the regime filter also produced no proposals. These observations do not identify one uniquely responsible filter.

This distinction changes what can be estimated. The fraction of A exceedances resulting in entry was 0/575. A win rate would require dividing the number of winning entries by the number of completed entries. That denominator is zero. Neither expected return per entry nor sensitivity to transaction costs per entry can be inferred.

## Limits

Counts in two periods with different support cannot be interpreted directly as a change in the underlying exceedance probability. Historical timing was unresolved, and the figures were taken from offline diagnostic summaries. No orders were submitted as part of this review. A future evaluation should retain the intersection of pass indicators at every stage, distinguish unique episodes from repeated bars and freeze any redesigned rules before collecting fresh evidence.

## Disclosure

Exploratory working paper, without peer review. AI assistance was used in drafting and arithmetic checks. The analysis relies on archived summaries. Source code, raw records, private identifiers and proprietary trading rules remain undisclosed.
