# Does SPX options activity improve a US100 trading model?

Eshaan Kumar · Historical development study · 2 December 2026

Adding four SPX options-activity features to a US100 price model improved simulated net performance by 354.73 index points across 15 rolling test periods. One period, 2–15 April 2025, contributed 442.27 points of that improvement. Across the other 14 periods the augmented model trailed the price-only model by 87.54 points. Both models lost points after modeled costs over the full evaluation.

## Comparison design

The experiment uses January–September 2025 historical development data. Evaluation runs from 4 March through 30 September. Each fold trains on 40 earlier eligible sessions and tests on the next ten, with a shorter final fold. All three models are evaluated on the same 46,743 eligible one-minute decision timestamps. The historical folds had already been used for development.

The price-only model estimates separate long and short payoffs from seven inputs covering returns, realized volatility, average true range relative to price, relative volume and position within the bar range. The augmented LightGBM model adds one-minute put share, five-minute volume-weighted put share, options activity and the deviation of activity from its trailing 15-minute average. Only the augmented models were newly fitted. The saved price-only and training-fold mean forecasts were reused. The trading threshold, labels, risk rules and cost assumptions were held fixed.

The options calculations use completed minutes. Across the archived decision ledger, each decision timestamp equals its signal bar’s start plus one minute and every scheduled entry is later. Historical feed arrival times are unavailable. The replay therefore assumes that a completed options bar could be used at minute end. Delayed delivery could change the result.

## Simulated trading outcomes

| Model | Trades | Gross points | Modeled costs | Net points | Maximum closed-trade drawdown, points |
|---|---:|---:|---:|---:|---:|
| Training-fold mean | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| US100 price only | 315 | 215.43 | 630.00 | −414.57 | 446.52 |
| US100 price plus SPX | 394 | 728.16 | 788.00 | −59.84 | 583.71 |

Each model follows its own sequence of eligible trades after making forecasts at matched timestamps. The augmented model traded 79 more times. Its 512.73-point gross improvement incurred 158 additional points of cost at two points per round trip. The resulting 354.73-point improvement came with a deeper closed-trade drawdown. The mean baseline took no positions under the same threshold.

## Forecast accuracy and concentration

Mean squared error measures the squared distance between predicted and realized gross payoff in the experiment’s risk units. Lower values indicate better forecasts.

| Direction | Training-fold mean | Price only | Price plus SPX | Folds favoring SPX over price only |
|---|---:|---:|---:|---:|
| Long | 1.841442 | 1.849749 | 1.849659 | 8 of 15 |
| Short | 1.894856 | 1.904699 | 1.905595 | 5 of 15 |

The options features yielded a small improvement on long forecasts and a deterioration on shorts. The training-fold mean had the lowest pooled error in both directions. Forecast accuracy covers every eligible timestamp, while trading outcomes depend on which forecasts clear the threshold and which positions can be taken.

In the April fold the price-only model earned 8.34 net points and the augmented model earned 450.61. Removing that fold reverses the sign of the aggregate difference. This retrospective exclusion measures concentration. It supplies no rule for predicting when options activity will be useful.

## Verification and interpretation

For this publication, net points were summed from the archived decision rows independently for all three models in every fold and reconciled to the saved fold results. This verifies the accounting from recorded decisions onward. It does not independently reconstruct the vendor feed or the simulated intrabar fills. The net figures are index points under an OHLCV replay, not realized account returns.

The evidence supports a modest conclusion. SPX options activity changed which trades the model selected and reduced the historical net loss, but the improvement depended on one fortnight and did not consistently improve forecast accuracy. A prospective test would freeze the features and thresholds, timestamp actual data receipt, and evaluate the net difference over previously unseen sessions.

