# Forecast accuracy and abstention in an EUR/USD trading model

Eshaan Kumar · Negative-results study · 2 December 2026

## Abstract

A calibrated directional classifier generated small improvements over constant-probability forecasts on a five-minute EUR/USD holdout. Its frozen trading policy opened zero positions in all three spread scenarios. This study asks how a model can slightly improve a probability score while furnishing too little evidence to trade. The zero-trade result leaves realized trade expectancy unidentified.

## Data and design

The MT5 demo capture contains 30,000 completed bars from 22 June through 13 November 2026. The first 20,000 bars were divided chronologically into estimation (10,000), calibration (3,000), model selection (2,000), policy evidence (2,000) and an internal test (3,000). The remaining 10,000 form an external historical holdout. Labels crossing partition boundaries were purged. Features included filtered regime probabilities and one-step conditional volatility forecasts. Each direction received a calibrated probability of a profitable outcome under its label and cost definition.

Stored spreads were zero on 29,025 of 30,000 bars. Five quote windows from a single date yielded median and 90th-percentile tick spreads of one and two points. This motivates sensitivity tests while leaving historical spread variation incompletely measured.

## Holdout results

The Brier score is the mean squared difference between a probability forecast and the observed binary outcome. The control forecasts a constant probability fixed from calibration. Each direction had 9,975 resolved labels in the one-point sensitivity case.

| One-point spread case | Model Brier | Constant baseline | Relative improvement, from unrounded scores |
|---|---:|---:|---:|
| Long | 0.234153 | 0.234168 | 0.0066% |
| Short | 0.243163 | 0.244072 | 0.3723% |

Across all 9,999 evaluated decision bars in that case, both directions fell below the policy’s probability and expectancy thresholds. The cost-to-risk cap also rejected both directions on 4,965 bars. Multiple rejection reasons can apply to the same bar. The original and two tick-informed cost simulations each ended with zero trades.

## Interpretation

A probability score counts every resolved label. A trading policy acts only where the expected payoff and admission conditions justify taking a position. A small average scoring gain can coexist with complete abstention. The simulated balance remained flat, so trade win rate and average trade return have no denominator. Abstention alone cannot establish that every rejected trade would have lost.

The figures are taken from the frozen QUANTUM+ Phase 2 report and its holdout tables. The study did not refit the classifiers for this publication. A follow-up should compare paired score differences using time blocks and evaluate any revised admission rule on a new period. Lowering thresholds on this holdout would convert it into development data.

