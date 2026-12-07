# A persistence filter that passes independent random walks

Eshaan Kumar · Simulation study · 2 December 2026

## Abstract

A trading filter accepts a 500-tick window when its estimated Hurst exponent exceeds 0.55. In a seeded experiment, all 2,000 independent Gaussian random walks passed when the estimator was applied to log-price levels, as specified by the engine. The median estimate was 0.964. The experiment isolates an interaction between the input series, estimator and threshold. The next increment in each simulated path is independent by construction.

## Experiment

Draw a 2,000-by-500 array of independent standard normal increments using NumPy’s default random generator with seed 20261202. Within each row, cumulatively sum the increments to form a log-price path. Also retain the original increments for a paired control. Apply the following procedure separately to each input.

1. Divide each 500-observation row into nonoverlapping chunks of lengths 4, 8, 16, 32 and 64 in separate passes. Discard the incomplete final chunk at each scale.
2. Within each chunk, subtract its sample mean and cumulatively sum the centered values. Divide the range of that cumulative series by the standard deviation of the original chunk calculated with divisor equal to chunk length.
3. Average these ratios across chunks of the same length. Regress the logarithm of the five averages on the logarithm of their respective lengths with an intercept. The fitted slope is the statistic tested against 0.55.

## Results

| Input to the same estimator | Median slope | Central 95% of simulated slopes | Fraction above 0.55 |
|---|---:|---:|---:|
| Cumulative log-price levels | 0.964 | 0.923–0.994 | 100.0% |
| Independent increments | 0.608 | 0.546–0.665 | 96.2% |

The interval is the empirical range between the 2.5th and 97.5th percentiles across simulations. It describes path variation. It is not an interval estimate of an economic parameter. Switching to increments reduces the slope, yet the original cutoff still accepts nearly all paths in this finite-sample design.

## Why the historical engine can report wins

The backtest maps the slope H to an assumed win probability of 0.5 + 1.5(H − 0.5) and compares it with a uniform random number. Above H = 5/6 the expression exceeds one, so the simulated win is certain. At the median level-path estimate of 0.964, the expression is approximately 1.196. A win produced this way supplies no observation of the subsequent price change.

A test of the trading hypothesis would record the signal at the final tick of each window, then value a predeclared position using later bid/ask observations. Calibration of a cutoff belongs in a separate development sample. This experiment makes a narrower, reproducible finding about this estimator at these scales and this cutoff. Other estimators, horizons and input processes require their own null distributions.

