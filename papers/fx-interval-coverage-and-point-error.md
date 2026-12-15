# When 95% coverage coexists with worse FX point forecasts

Eshaan Kumar · Research note · 15 December 2026 · Working paper

## Abstract

A model of a foreign-exchange spread placed 95.29% of 340 validation endpoints inside its nominal 95% prediction intervals. Its forecast of the spread level nevertheless incurred **8.94% more mean squared error** than carrying the latest observed spread forward. This study separates three questions that can otherwise be conflated. Did the model predict the level, did its intervals contain the outcome, and how well did it predict short-term variance?

## Sample and comparison

This is a secondary analysis of an offline FX model audit dated 30 October 2026. The study used two currency series observed on a five-minute grid. It retained the chronological training and validation split and excluded an initial validation warm-up. Of 6,828 potential post-warm-up observations, 4,161 supported one-step forecasts. A separate fixed grid yielded 340 forecast origins with contiguous 12-step outcomes. All multi-step results below refer to those 340 cases. They are forecast evaluations, not trades.

The point model projected the spread toward an estimated mean using an Ornstein–Uhlenbeck (OU) specification. Its benchmark predicted the spread would remain at its observed starting value. For each origin, both predictions were compared with the same endpoint 12 observations later. The distributional model combined the OU mean with an exponential GARCH (EGARCH) variance process. The original audit used 1,000 simulated paths per origin with fixed seeds.

## 1. Predicting the endpoint

| Forecast | Mean squared error, spread bp² | Root mean squared error, spread bp |
|---|---:|---:|
| No change | 9.1271 | 3.0211 |
| OU mean | 9.9431 | 3.1533 |

The ratio of the two displayed mean squared errors is 1.0894. Taking square roots gives a **4.37% increase in root mean squared error**. The two percentages refer to different loss scales.

The audit reports a mean paired loss difference of +0.8161 spread bp² with a 95% day-cluster interval of [+0.1273, +1.6614]. Subtracting the rounded entries above gives +0.8160. The final decimal differs because the summary values are rounded. The reported interval sits above zero, favouring the no-change benchmark on this sample.

The direction of the discrepancy is also visible in the signed movement toward the estimated mean. The model predicted an average of +0.7743 spread bp. The realised average was −0.0705 spread bp, with a reported interval of [−0.4884, +0.2594]. The data leave considerable uncertainty about the sign of that average.

## 2. Covering the endpoint

The reported 95.29% coverage corresponds to 324 of 340 endpoints inside the interval and 16 outside, assuming equal weights. The audit gives an interval for coverage of 92.10% to 97.95%. The nominal 95% falls within those bounds.

An interval can contain the outcome even if the centre is less accurate than a simple benchmark. Widening an interval can increase coverage without moving its centre at all. The summary lacks the individual bounds needed to measure width or the size of each miss. It therefore cannot establish that the intervals were sharp or that coverage held within every volatility regime.

A useful next comparison would score both models’ intervals on identical origins. The [Winkler score](https://otexts.com/fpptr/distaccuracy.html) accounts for width and penalises outcomes beyond the bounds. No such result is claimed here.

## 3. Predicting one-step variance

The original audit also compared variance forecasts using QLIKE loss, for which lower values are preferred. Each row uses only observations supported by both forecasts in that comparison.

| Benchmark | Matched observations | Mean EGARCH loss minus benchmark loss | Reported 95% day-cluster bootstrap interval |
|---|---:|---:|---:|
| Rolling second moment | 4,161 | −0.26017 | [−0.34341, −0.19327] |
| Standard GARCH(1,1) | 3,510 | −0.00372 | [−0.01409, +0.00810] |

EGARCH improved on the rolling estimate. The comparison with standard GARCH includes zero. Because the two rows cover different sets of observations, their difference cannot be used to rank the two benchmarks against one another. Neither comparison directly tests the 12-step mean forecast.

## Limits and conclusion

This is one spread on a restricted validation sample. Historical clock alignment and executable quote timing were unresolved. A shorter horizon, a different sample or a different spread could give a different ranking. No inference about trading profitability follows.

For this sample, a decision based solely on endpoint coverage would have missed a measurable disadvantage in the model’s point forecasts. A review of the variance model alone would also have missed it. The appropriate evaluation depends on which quantity the forecast is supposed to deliver.

## Evidence and disclosure

The archived audit supplied the loss estimates, simulation settings, coverage and uncertainty intervals. This note recalculates relative losses, root mean squared errors and the implied coverage count from those summaries. The underlying forecasts and bootstrap intervals were not independently regenerated. Instrument identifiers, implementation details, raw observations and trading rules remain private. AI assistance was used for drafting and arithmetic checks. This working paper has not been peer reviewed.
