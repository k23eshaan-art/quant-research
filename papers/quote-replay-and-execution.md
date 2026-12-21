# Which price was available, and which price could you trade?

Eshaan Kumar · 21 December 2026 · Reproducible simulation study

A quote can be correct on the exchange clock, unavailable on the observer’s clock and impossible to trade at the price in a historical record. Three experiments isolate those differences. All data are synthetic. Each notebook includes its generator and checks.

| Experiment | Held fixed | Changed | Result |
| --- | --- | --- | --- |
| Quote replay | Received messages | Rule for picking a quote | Mean absolute error fell from 0.8451 to 0.7881 ticks |
| Trade prints | Trade direction and timing | Price used for entry and exit | Mean result moved from +0.9966 to −1.9981 ticks |
| Delayed quotes | Observed quotes | Where the delay occurred | At zero order delay the mean ranged from −2.500 to +1.110 ticks |

## 1. Can the last message move the clock backwards?

[Run on Kaggle](https://www.kaggle.com/code/eshaan23/which-quote-was-available-replaying-delayed-data) · [Open the notebook on GitHub](../notebooks/which-quote-was-available-replaying-delayed-data.ipynb)

Suppose event 10 arrives at time 12 and event 9 arrives at time 13. At time 13 a system that overwrites the quote on every arrival has gone back to event 9. A system that retains the greatest event number it has received still uses event 10. Neither can use an event that has yet to arrive.

Across 32 sessions of 4,096 events, the simulation produced 130,997 decision points after the first delivery in each session. Arrivals at the decision time counted as available. Ties in delivery time were ordered by event number. The last delivery was older than an already available event at **19.61%** of decisions.

| Decisions | Last arrival | Greatest available sequence number |
| --- | ---: | ---: |
| All, mean absolute error in ticks | 0.8451 | 0.7881 |
| Stale arrivals only | 1.1807 | 0.8897 |

Sequencing reduced error by about 6.8% overall and 24.7% on stale arrivals. The reference is the contemporaneous exchange midpoint, which was unavailable at every decision under the imposed positive delays. Its zero error is a useful warning about look-ahead.

## 2. Can predictable prints support the assumed fills?

[Run on Kaggle](https://www.kaggle.com/code/eshaan23/predictable-prints-the-bid-ask-bounce) · [Open the notebook on GitHub](../notebooks/predictable-prints-the-bid-ask-bounce.ipynb)

The same simulated tape adds a random trade sign of +1 or −1 tick to the midpoint. The mean within-session lag-one correlation of price changes was −0.3949 for trades and +0.0021 for midpoints.

The arithmetic explains the difference. Consecutive changes in trade price share one sign with opposite coefficients, contributing −1 to their covariance. Each change has variance 0.5 from the midpoint increment and 2 from the difference of signs. The population correlation is therefore −1 / 2.5 = **−0.4**.

The experiment takes the opposite direction to the current trade sign and exits one event later. Across 131,040 adjacent pairs, using both recorded prints gives +0.9966 ticks per pair. Crossing the spread on both legs gives −1.9981. The first calculation assumes access to the print that revealed the direction. The second pays one tick relative to the midpoint on each leg. Passive orders would require a separate fill model.

## 3. Where did the eight milliseconds go?

[Run on Kaggle](https://www.kaggle.com/code/eshaan23/same-quotes-different-fills-a-latency-experiment) · [Open the notebook on GitHub](../notebooks/same-quotes-different-fills-a-latency-experiment.ipynb)

The observer sees the same eight-millisecond discrepancy in three worlds. In one, the venue responds late. In another, the venue has already updated and only the observer’s feed is late. The third splits the lag equally. The simulation selects displayed gaps greater than 2.5 ticks, the modeled cost of both legs including fees.

Mean net ticks per selected pair across 40 paths, rounded to three decimals:

| Order delay | Slow venue | Four milliseconds each | Slow feed |
| ---: | ---: | ---: | ---: |
| 0 ms | +1.110 | −0.694 | −2.500 |
| 1 ms | +0.661 | −1.140 | −2.500 |
| 2 ms | +0.209 | −1.594 | −2.500 |
| 8 ms | −2.498 | −2.498 | −2.500 |

The slow-venue expectation first becomes nonpositive at 3 whole milliseconds. The maximum absolute gap between simulated and calculated means across all 51 settings was 0.0106 ticks. Receipt times alone cannot identify the source of the delay.

## Reproduce and interpret

Run each notebook from the first cell in a fresh Python kernel. The GitHub copies omit saved outputs. The December rerun used Python 3.13, NumPy 2.4.4, pandas 3.0.2 and Matplotlib 3.10.9. The first two experiments rebuild the same [synthetic tape](https://www.kaggle.com/datasets/eshaan23/synthetic-market-ticks-event-and-receipt-times) when the CSV is absent and verify its digest. They share inputs. The latency experiment uses a separate random walk.

These are controlled demonstrations of measurement error. Real execution would require synchronized clocks, sequence-gap checks, acknowledgment times, depth and a policy for partial fills. The simulations estimate no live trading returns.
