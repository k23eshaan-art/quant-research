# Three fits agree. What does that tell us about FX regimes?

Eshaan Kumar · 21 December 2026 · Working paper

A two-state model assigned the same most likely state to every training observation across three initializations. It also estimated nearly five times as much total variance in one state as in the other. How much confidence should those two results buy?

The first result tests sensitivity to initialization. The second describes separation on the fitted data. Neither answers whether the states predict a useful outcome in a new period.

## How the comparison was made

This is a secondary analysis of an archived 30 October 2026 study of EUR/USD and GBP/USD. The archive records 29,987 matching five-minute bars in training. Each four-hour observation required 48 common bars. Adjacent complete blocks supplied joint log returns. Incomplete blocks broke the sequence, leaving 597 training returns in 23 uninterrupted sequences. The observations used the recorded clock labels. The audit did not establish a historical UTC conversion.

The first training segment supplied 355 returns to fit a two-state Gaussian hidden Markov model with full covariance matrices. Each return series was standardized using the fitting segment. At gaps, the filter restarted. For each observation it combined the prior state probabilities with the likelihood of that observation, then propagated the updated probabilities forward. Future observations did not enter the filtering step. The parameters themselves were estimated on the fitting segment, so its filtered results remain in-sample.

## What agreed across seeds?

A state number has no intrinsic meaning. Two fits can describe identical states and give them opposite numbers. The audit ordered each fit's states by the sum of the two fitted variances, using training information. It then compared the most probable filtered state at each training observation. The three runs converged after 38, 41 and 46 iterations and agreed on those labels throughout the training feature series.

This comparison discards the size of the probability gap. A probability of 0.51 and one of 0.99 both produce the same winning label. The archived agreement cannot tell us how often the model was close to changing its mind.

## Reading the primary fit

The table uses rounded estimates from the archived primary fit. The variance sums and mean run lengths are arithmetic derived here.

| State | Variance of first series | Variance of second series | Sum | Probability of staying | Implied mean run in blocks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lower variance | 0.3873 | 0.4066 | 0.7939 | 0.7708 | 4.36 |
| Higher variance | 1.9938 | 1.9528 | 3.9466 | 0.6365 | 2.75 |

The variance ratio is 3.9466 / 0.7939 ≈ **4.97**. The sum is the trace of the covariance matrix, so it measures total standardized variance across the two series. It does not give the variance of a hedged position, which also depends on covariance and weights.

For a state with stay probability p, the chance a run lasts at least n blocks is p raised to the power n − 1. Summing these probabilities gives 1 / (1 − p). The higher-variance state has a shorter model-implied run. These lengths apply to uninterrupted model time. Gaps and filtering mean that counting runs in a plotted sequence of winning labels can give a different answer.

## What would change the conclusion?

The later training segment supplied no qualifying events for assigning an outcome-based preference to either state. This leaves the conditional comparison unanswered. Even perfect replication of the labels would not create the missing observations.

A useful next test would fix the label rule before each rolling refit, compare filtered probabilities on the same subsequent dates, and report state-specific outcome counts alongside the forecast errors. That separates changes caused by the optimization seed from changes caused by moving the fitting window.

## Evidence boundary

The reported fit statistics come from a private research archive. Only the arithmetic above was recomputed for this note. The original series and model implementation remain private. This shares a sample with the [forecast evaluation](fx-interval-coverage-and-point-error.md) and [screening study](fx-screening-zero-events.md). The three papers do not represent independent replications.
