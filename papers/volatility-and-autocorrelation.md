# How often does volatility clustering trigger a false autocorrelation alarm?

Eshaan Kumar · 15 December 2026 · Working paper

In 1,000 simulated series with zero linear autocorrelation, the conventional 10-lag Ljung–Box test rejected 329 times at a nominal 1% level. After dividing each observation by its known conditional standard deviation, the same test rejected 11 times. All 11 were among the original 329. The paired comparison therefore isolates 318 paths where the decision changed.

## Why the distinction matters

A series can have unpredictable signs and persistent changes in scale. Yesterday's large shock can raise today's variance while today's conditional mean remains zero. A rejection against a conventional chi-square reference can then be misleading evidence of linear predictability. [Lobato, Nankervis and Savin (2001)](https://onlinelibrary.wiley.com/doi/10.1111/1468-2354.00106) study the related problem of testing autocorrelation under dependence. The contribution here is a paired numerical comparison across lag choices for a specified heavy-tailed model.

## Paired outcomes

Each row uses the same 1,000 paths. The first run used 10 lags. The 5, 20 and 40 lag rows explore sensitivity. A subsequent run added 24 lags to match the earlier research protocol and reproduced all four previous rows. Each test has a nominal 1% threshold. Rows are dependent and should be read separately.

| Lags | Raw rejection rate | Standardized rejection rate | Raw only | Both | Standardized only | Neither |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 22.3% | 0.9% | 215 | 8 | 1 | 776 |
| 10 | 32.9% | 1.1% | 318 | 11 | 0 | 671 |
| 20 | 46.1% | 1.1% | 450 | 11 | 0 | 539 |
| 24 | 48.5% | 1.3% | 472 | 13 | 0 | 515 |
| 40 | 54.1% | 0.9% | 532 | 9 | 0 | 459 |

At 10 lags the approximate 95% Wilson intervals are 30.1–35.9% for raw observations and 0.6–2.0% for standardized observations. These describe simulation uncertainty for this model. Increasing the lag count from 5 to 40 raised the observed raw rejection rate by 31.8 percentage points. The experiment leaves open whether this pattern persists at other sample lengths or levels of volatility persistence.

## Experimental design

Each shock is an independent Student t draw with eight degrees of freedom, scaled by the square root of 6/8 to give unit variance. The observation equals the shock times the square root of current variance. Starting at 2.5, the next variance equals 0.05 plus 0.08 times the squared current observation plus 0.90 times current variance. Discard the first 2,000 observations and keep the next 12,000 per path.

For each series, subtract its sample mean. Compute each lag correlation as the sum of overlapping lagged products divided by the full centered sum of squares. For sample length n and maximum lag m, sum the squared correlations divided by (n − k) over lags k from 1 through m. Multiply by n(n + 2) and compare with the 99th percentile of a chi-square distribution with m degrees of freedom. Apply the identical calculation to the underlying unit-variance shocks.

The simulation used NumPy 2.4.4, PCG64 seed 20261215, ten consecutive batches of 100 paths, with draws in time-major order within each batch. The 10-lag result was repeated in the sensitivity run using the same random draws.

## Relationship to the archived experiment

An earlier internal study with 100 paths reported 56 raw rejections, two after standardization using known volatility and two using fitted volatility. The underlying protocol specifies 24 lags and a 1% cutoff. The archived simulation report confirms the cutoff but omits the lag count. At 24 lags the new experiment found 485 raw rejections and 13 standardized rejections in 1,000 paths. The new study establishes the direction of the difference under explicit settings. It cannot establish why the original count was 56. The new experiment uses known volatility throughout and makes no claim about the accuracy of an estimated model.

A useful next experiment would estimate volatility separately on every path, then compare against a dependence-robust autocorrelation test and a control with genuine linear correlation. That would measure both false alarms and the ability to detect a real signal.

*Provenance. The archived results come from Eshaan Kumar's research materials. An AI assistant ran the new simulations and prepared this paper. All figures are synthetic. No market observations or trading implementation are included.*
