# How often do positive FX triangle margins survive quote-quality checks?

Eshaan Kumar · Research note · 2 December 2026

## Abstract

Eight sampled hours from a single MT5 demo feed contained 178,616 distinct event labels across EUR/USD, GBP/USD and EUR/GBP. Of these, 587 passed the archived quote-quality screen. Recomputing both currency cycles from the stored bid and ask arrays yielded 103 positive direction-observations. A zero-width spread occurred on at least one leg in 97 of them. Six positive observations survived a strictly positive spread requirement on every leg. The largest screened quoted gain before this additional requirement was 0.609 basis points. This is a descriptive result about these eight hours. The data contain no three-leg execution outcomes.

## Question and sample

How sensitive is a count of apparent arbitrage opportunities to cross-symbol timing and spread quality? The source is the BossArbResearch Mission 9 training sample of eight one-hour windows and 184,060 retained quote ticks. An event label is a timestamp at which at least one leg updates. Each reconstructed state carries the latest available values. The sample includes 178,602 valid three-leg states. The inherited screen applies a maximum 10 ms difference between latest tick labels, a maximum age of 100 ms across the six quote sides, and the archived validity and ambiguity criteria. These times use feed labels. Source-to-receiver clock error was unresolved.

## Currency arithmetic

Write A for EUR/USD, B for GBP/USD and C for EUR/GBP. The two quoted round-trip gross factors starting with one EUR are

1. EUR → USD → GBP → EUR gives bid(A) / [ask(B) × ask(C)].
2. EUR → GBP → USD → EUR gives bid(C) × bid(B) / ask(A).

For each direction the quoted margin is 10,000 times the gross factor minus 10,000, in basis points. Each conversion already crosses the recorded spread. Commissions, size, rejects, inventory on partial fills and slippage would enter separately.

## Results

| Observation | EUR → USD first | EUR → GBP first |
|---|---:|---:|
| Positive margins among screened states | 63 | 40 |
| Positive margins with a strictly positive spread on all three legs | 2 | 4 |
| Maximum screened quoted margin, basis points | 0.608812 | 0.258952 |

The screen retained 0.329% of all event labels. A locked quote means the displayed bid equals the ask on a leg. Locked quotes account for 94.2% of positive direction-observations. This sensitivity check does not assign a cause to those quotes. The archived analysis groups positive observations into 90 dependent bursts. The longest screen-eligible burst lasted 90 ms. Neither burst counts nor adjacent observations establish independent trading opportunities.

## Reproduction and limits

The December review loaded the eight three_leg_states NPZ files. For every row selected by the stored source_screen mask, it recomputed both factors from the three bid/ask pairs in stored order A, B, C. The largest absolute difference from stored route margins was below 0.000000000003 basis points. The review also recounted zero-width spreads directly from the quotes. This check begins at the reconstructed states and relies on the archived event-ordering and screen logic. An independent tick-to-state implementation would test that earlier stage.

These eight sampled hours do not estimate a market-wide frequency. A demo quote supplies no verified executable size, simultaneous fills or transferable spot balances. A prospective extension would freeze the screen, capture independent receipt times and clock uncertainty, and separately identify the contract and fee mechanics needed to translate each quoted factor into an executable payoff.

Ito, Yamada, Takayasu and Takayasu study execution risk using firm platform quotes. Their work provides an economic comparison for interpreting a demo-feed observation. [Execution Risk and Arbitrage Opportunities in the Foreign Exchange Markets](https://www.nber.org/papers/w26706)

