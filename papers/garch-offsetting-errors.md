# Why did GARCH persistence look more precise than either coefficient?

Eshaan Kumar · 22 December 2026 · Working paper

A volatility calibration study reported smaller estimation errors for the sum of two coefficients than for either coefficient alone. Its aggregate results contain enough information to reconstruct the missing dependence between the errors. Their implied correlation across simulations is approximately **−0.862**.

## The puzzle

In a GARCH(1,1) model, α weights the previous squared innovation and β weights the previous conditional variance. Their sum describes variance persistence. Two estimates can agree closely on the sum while assigning different weights to a fresh shock.

The author's October 2026 audit generated 100 Student-t simulations with eight degrees of freedom. Each retained 12,000 observations after discarding 2,000. The variance intercept was 0.05 in squared basis points. All 100 fits converged and satisfied the fitted stationarity check.

| Quantity | Generating value | Mean estimation error | Root mean squared error |
| --- | ---: | ---: | ---: |
| α | 0.08 | −0.00090454 | 0.0059904 |
| β | 0.90 | +0.00075216 | 0.0064908 |
| α + β | 0.98 | −0.00015238 | 0.0032902 |

The two biases nearly cancel. This accounts for the small bias in the sum. To explain its precision we also need to know how the errors vary together.

## Recovering a covariance without the individual fits

Let A and B denote the two estimation errors on the same simulated path. Use moments with denominator 100 throughout. The variance of each error equals its squared RMSE less its squared bias. Applying this identity to all three rows gives the following rounded values.

| Reconstructed quantity | Value in millionths |
| --- | ---: |
| Variance of A | 35.067 |
| Variance of B | 41.565 |
| Variance of A + B | 10.802 |
| Covariance of A and B | −32.915 |

The key identity is

$$\operatorname{Cov}(A,B)=\frac{\operatorname{Var}(A+B)-\operatorname{Var}(A)-\operatorname{Var}(B)}{2}.$$

Dividing the covariance by the product of the two error standard deviations gives −0.862. The same calculation works with a common sample-variance correction because that multiplier cancels in the correlation.

If we held the marginal variances fixed and set covariance to zero, the sum would have a standard deviation of 0.00875. The reconstructed standard deviation is 0.00329. Negative covariance reduces the sum's variance by about **85.9%** relative to that arithmetic reference. This comparison makes no claim that independent estimates would be achievable with the same model.

## Why the distinction matters

Consider two parameter pairs, (0.08, 0.90) and (0.10, 0.88). Both sum to 0.98. If yesterday's squared innovation was four times yesterday's conditional variance, their next variance forecasts differ by 0.06 times yesterday's conditional variance, assuming identical intercepts. When the two inputs are equal, the forecasts coincide.

A check of persistence alone would miss that difference. An informative calibration table should retain separate estimates, their sum and a measure of how their errors move together.

## What the calculation cannot recover

These are reconstructed moments across repeated fits. They do not supply the parameter covariance matrix of an individual fitted model. The rounded aggregates cannot show whether a handful of paths drove the correlation or whether it would persist under a different innovation distribution. No joint interval coverage was available.

The [autocorrelation study](volatility-and-autocorrelation.md) used the same archived experiment to examine a diagnostic test. This paper derives a different quantity from its parameter-recovery table. No original fit was rerun. The reconstruction and writing used AI assistance.
