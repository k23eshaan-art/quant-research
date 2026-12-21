# How precisely can we estimate a long half-life?

Eshaan Kumar · 22 December 2026 · Working paper

In a simulation with 4,096 observed transitions and a true half-life of 693 steps, **1,008 of 2,000 fits** either missed the half-life by more than 50% or failed to produce a finite positive estimate in the model's admissible range. The process was stationary by construction. Even the residual itself was observable.

## Why small coefficient errors matter

Suppose a deviation retains a fraction φ of its current value in conditional expectation each step. For 0 < φ < 1 the time for the expected deviation to halve is

$$h(φ) = \frac{\log(0.5)}{\log(φ)}.$$

At φ = 0.900, decreasing the coefficient by 0.001 changes the half-life from 6.58 to 6.51 steps. At φ = 0.999, the same decrement changes it from 692.80 to 346.23. An equal increment reaches 1, where the expected deviation never halves.

That asymmetry matters when reporting error. A table restricted to finite fitted half-lives can silently remove some of the most difficult samples.

## What prompted the experiment

An archived October 2026 calibration study estimated a hedge before fitting residual persistence. In 100 synthetic trials per setting, the median absolute relative half-life errors were 5.6%, 18.6% and 63.8% at φ of 0.90, 0.99 and 0.999. All 100 estimates per setting were finite. The [earlier study of slope changes](refitting-and-slope-breaks.md) asked whether a screening procedure recognized stable relationships. Here the question is how precisely a known process can be timed.

The new simulation removes the hedge estimation step and varies sample length. Its results cannot be subtracted from the archived figures to isolate the effect of estimating the hedge. The trials were generated separately.

## New simulation

Each row uses 2,000 paths. The median is calculated only over admissible estimates. The last column counts a path once if the slope falls outside (0, 1) or its estimated half-life differs from the truth by more than 50%. This threshold is a descriptive choice.

| Transitions | True φ | True half-life | Admissible fits | Median absolute relative error | Large error or inadmissible |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,024 | 0.900 | 6.58 | 2,000 | 9.33% | 2 |
| 1,024 | 0.990 | 68.97 | 2,000 | 31.01% | 430 |
| 1,024 | 0.999 | 692.80 | 1,939 | 80.29% | 1,787 |
| 4,096 | 0.900 | 6.58 | 2,000 | 5.04% | 0 |
| 4,096 | 0.990 | 68.97 | 2,000 | 14.44% | 48 |
| 4,096 | 0.999 | 692.80 | 1,998 | 50.28% | 1,008 |
| 16,384 | 0.900 | 6.58 | 2,000 | 2.47% | 0 |
| 16,384 | 0.990 | 68.97 | 2,000 | 7.76% | 0 |
| 16,384 | 0.999 | 692.80 | 2,000 | 23.92% | 204 |

At φ = 0.999, quadrupling the sample from 4,096 to 16,384 transitions reduced the large-error rate from 50.4% to 10.2%. At 4,096 transitions only two fits were inadmissible. Most failures therefore came from finite estimates that looked usable.

## Reproduction details

Use NumPy 2.4.4, Generator with PCG64 seed 20261221. In ascending order of sample length n, draw 2,000 rows of n + 1 independent standard normal values, in row-major order, continuing the same stream. Reuse the rows across the three coefficients within a sample length. The 18,000 fits share innovations across coefficients.

For each row, divide the first draw by the square root of 1 − φ² to obtain a stationary initial value. Generate each subsequent value by multiplying the last value by φ and adding the next draw. Fit ordinary least squares with an intercept to the n consecutive pairs. For admissible slopes, compute the absolute value of the fitted half-life divided by the true half-life minus one.

A direct recurrence and a linear-filter implementation agreed on the counts and median errors at the reported precision. These are finite simulation results for Gaussian, equally spaced observations with fixed parameters. Gaps, changing coefficients and noisy measurements would require separate tests.

*The archived summaries are from the author's research. The new simulation, arithmetic checks and writing used AI assistance. No trading data or implementation is distributed.*
