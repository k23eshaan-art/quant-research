# Does the strongest FX cointegration result survive validation?

Eshaan Kumar · Working paper · 15 December 2026

## Abstract

Among nine prespecified foreign-exchange relationships, one rejected the null of no cointegration after a Holm correction at 5% in training. That relationship ranked **eighth of nine** by the same unadjusted test in the next window. Its p-value rose from 0.00471 to 0.97703. No relationship cleared even the unadjusted 5% threshold in validation. This note asks how much of the original ranking carried forward and examines what happened to the estimated speed of adjustment for the training leader.

## Study design

The source is an archived exploratory study dated 29 October 2026. It covered 13 currency instruments and nine ordered relationships. Each relationship contributed 29,987–30,007 matched five-minute observations in training and 9,708 in validation. The training sample ended on 23 July 2026. After an embargo, validation ran from 24 July to 10 September 2026. Dates follow the source's broker labels. A separate final holdout was left untouched.

The study used log price levels, a fixed regression orientation for each relationship, an intercept and BIC lag selection up to 24 lags. The [augmented Engle–Granger test](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html) tests the null of no cointegration under an integration-order assumption. Two of the 13 instruments failed the study's preliminary training screen for plausible first-order integration. The nine-row table retains the original family to avoid silently reducing the number of comparisons. The training leader involved neither flagged instrument.

The validation test re-estimated the relationship on the later window. It asks whether the same pair again shows evidence of cointegration. A separate diagnostic applied the training coefficients unchanged to the later data. This distinction matters because re-estimation can absorb a change in the relationship.

## All nine results

Rows are ordered by ascending training p-value. The letters are anonymous identifiers assigned for this note. Each validation rank uses the raw p-value, with 1 the smallest. Adjusted columns use [Holm's method](https://stat.ethz.ch/R-manual/R-devel/library/stats/help/p.adjust.html) separately within each window.

| ID | Training p | Training Holm | Validation p | Validation Holm | Validation rank |
|:---|---:|---:|---:|---:|---:|
| A | 0.00471169 | 0.0424052 | 0.97703 | 1 | 8 |
| B | 0.0739256 | 0.591404 | 0.368298 | 1 | 3 |
| C | 0.237333 | 1 | 0.819711 | 1 | 7 |
| D | 0.26522 | 1 | 0.0536236 | 0.482613 | 1 |
| E | 0.301395 | 1 | 0.701663 | 1 | 6 |
| F | 0.309689 | 1 | 0.514447 | 1 | 5 |
| G | 0.340816 | 1 | 0.993328 | 1 | 9 |
| H | 0.436232 | 1 | 0.45398 | 1 | 4 |
| I | 0.711049 | 1 | 0.189016 | 1 | 2 |

For a direct check, the first Holm threshold is 0.05 divided by 9, approximately 0.00556. A passes in training. B exceeds the second threshold of 0.00625, ending the step-down procedure. The smallest validation p-value, 0.0536236 for D, already exceeds 0.05.

## Did the ordering persist?

The three lowest training p-values belong to A, B and C. The three lowest validation p-values belong to D, I and B. Only B appears in both sets. With two independent uniformly random lists of three drawn from nine, the expected overlap is also one. This is a descriptive benchmark. The actual relationships share instruments.

The sum of the nine squared rank changes is 146. Spearman's rank correlation is therefore 1 − 6 × 146 / (9 × 80) = **−0.217**. This calculation uses the raw values because the adjusted columns contain many ties. With nine dependent relationships and two unequal windows, the negative sign alone offers little basis for a general claim about rank reversal. Ranking p-values also does not measure economic effect size.

## What changed for A?

A's estimated first-order autoregressive half-life rose from 582.9 to 7,265 five-minute observations, a factor of **12.46**. The validation estimate is nearly three quarters of the validation window itself. Splitting that window in half gives 921.2 observations in the first half and an estimated autoregressive coefficient of 1.0002215 in the second. The latter falls outside the interval from zero to one required for a finite positive half-life under this model.

The validation test on the spread constructed with fixed training coefficients also failed to reject a unit root (ADF p = 0.8649). This diagnostic uses a different null and reference distribution from the pair-level test. The two results should not be pooled as independent evidence.

## Interpretation and limits

The training correction addressed the number of relationships examined in that window. It gave no guarantee of persistence. A shorter validation sample may have less power, and the data do not distinguish that explanation from a change in the underlying process. Failure to reject does not establish that cointegration is absent.

The original level tests used the ordered observations across market closures. The half-life fits used only exact five-minute transitions. Historical UTC offsets and cross-instrument execution timing were unresolved. The results concern statistical screening only. No trading returns, execution quality or profitability were assessed.

## Evidence and disclosure

This paper reanalyses archived summary results. The Holm adjustments were checked against the reported values to rounding precision. The validation ranks, overlap and rank correlation were calculated for this note. Readers can check these from the table. The original price-level regressions were not rerun. Source code, instrument mapping, proprietary rules and raw data remain private.

AI assistance was used to draft the text and verify arithmetic. This is an exploratory working paper without peer review.
