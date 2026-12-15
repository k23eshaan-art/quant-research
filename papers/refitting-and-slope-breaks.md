# Can a relationship pass validation after its slope changes?

Eshaan Kumar · 15 December 2026 · Working paper

Suppose two series move together in each of two periods, but the slope relating them changes exactly at the boundary. A fresh fit in each period can correctly find a stationary residual twice. A researcher who carries the first slope forward needs to answer a different question. Does the original relationship still hold?

## A controlled change at the boundary

In 100 simulations the slope changed from 1.2 to 1.9 at validation. A screen that allowed refitting passed 94 cases. Adding a stationarity check on the validation residual calculated with the training coefficients retained just 10. The additional check removed 84 of 94 passes (89.4%). Across all 100 trials, the difference was 84 percentage points.

| Simulated relationship | Pass with refit | Pass with refit and frozen check | Removed |
|---|---:|---:|---:|
| Stable, residual persistence 0.90 | 97 | 97 | 0 |
| Stable, residual persistence 0.99 | 58 | 56 | 2 |
| Stable, residual persistence 0.999 | 0 | 0 | 0 |
| Slope changes at validation | 94 | 10 | 84 |
| Residual becomes a random walk at validation | 2 | 2 | 0 |
| Slope changes midway through training | 0 | 0 | 0 |

Each row contains 100 trials. The frozen-check column counts trials that passed both checks. All counts use 100 trials as the denominator. In the boundary-change row the 95% Wilson intervals for the two pass rates are 87.5–97.2% and 5.5–17.4%, respectively.

A slope change at validation leaves a stable relationship within each window. The timing explains why separate fits can pass. A change inside training instead disrupts the first fit. The stable controls also expose low power. At persistence 0.999 the original screen missed every genuine relationship before the extra check could help.

## Design and controls

The archived study used seed 20261030, 4,096 training observations, a gap of 288 and 2,048 validation observations. A Gaussian random walk generated the first series. The second had intercept −0.03, initial slope 1.2 and an autoregressive residual. Tests included an intercept and selected lags by BIC up to 24.

The primary screen checked both series for plausible integration of order one and required a training Engle–Granger test after multiplicity adjustment and a separately refitted validation test, each at 5%. Positive and break controls treated the other eight family p-values as one. The additional diagnostic applied an augmented Dickey–Fuller test to the validation residual with training coefficients held fixed.

In a separate control, 888 of 900 independent random-walk pairs yielded finite estimated residual half-lives. A finite estimate alone would have been a poor screen. Grouping the pairs into 100 disjoint families of nine, 44 families had at least one raw training rejection, nine had one after Holm adjustment and none passed the complete primary screen. The upper 95% Wilson bound for zero of 100 families is 3.7%.

## Paired follow-up with an explicit 5% cutoff

A new experiment used the same random draws for two validation scenarios in each of 100 trials. Only the validation slope changed. This isolates the effect of the slope while holding the training sample, random walk and residual path constant.

| Validation slope | Passed training | Passed training and refit | Also passed frozen check |
|---|---:|---:|---:|
| 1.2, unchanged | 86 | 86 | 86 |
| 1.9, changed | 86 | 86 | 27 |

The frozen check removed 59 of 86 passes (68.6%) after the change and zero in the matched stable sample. Refitting absorbs a constant slope change because the regression can estimate a new coefficient. Holding the slope fixed leaves an extra 0.7 times the random walk in the changed residual relative to its matched control.

The follow-up used NumPy PCG64 seed 20261216 and statsmodels 0.14.6. Each trial drew 6,432 independent standard normal increments for the walk followed by 6,432 independent standard normal shocks for a residual with persistence 0.90. Both series started from zero before the first shock and evolved through the gap. The split, intercept and lag selection followed the archived design. The training ADF screen required level p-values of at least 0.05 and first-difference p-values below 0.01 for both series. Training required nine times the Engle–Granger p-value below 0.05. Validation required a refitted Engle–Granger p-value below 0.05. The additional ADF test included an intercept and required a p-value below 0.05 on residuals calculated using the training intercept and slope.

## Scope and limitations

[Gregory and Hansen (1996)](https://www.sciencedirect.com/science/article/pii/0304407669416857) study tests that allow regime shifts in cointegrating relationships. This exercise asks how a particular split-sample screen behaves when the break location is controlled. The frozen check has no established calibration here as a formal break test. A pass after refitting can be appropriate when the sole question is whether a relationship exists within the new period.

The original report supports the first table and null-control counts. The archived trial records were unavailable for independent verification of the frozen-test cutoff, shock scales and break-case initialization. The new experiment specifies these choices explicitly. Its smaller reduction in passes shows why the original percentage should be interpreted within its design. Both studies concern synthetic data only.

*An AI assistant ran the follow-up and prepared this paper using Eshaan Kumar's archived research. The derived removal counts use nested pass totals.*
