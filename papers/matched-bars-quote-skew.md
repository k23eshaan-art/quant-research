# How far apart are the last quotes in matching five-minute bars?

Eshaan Kumar · Empirical methods note · 15 December 2026

## Finding

Across two index-instrument comparisons, **42.62% and 38.25%** of matching five-minute bars had last qualifying quote timestamps more than one second apart. Both comparisons had median differences below one second. A median alone would conceal how frequently the two closing observations were separated.

## Data and measurement

The source is an offline history-quality audit dated 29 October 2026. Three index instruments were compared in two pairs sharing the same first instrument. For each matched raw five-minute bar interval, the audit identified the last fresh flagged quote on each side of the comparison and reported the absolute difference between their timestamp labels. The one-second cutoff is a diagnostic convention. No execution tolerance was estimated.

| Comparison | Matched bars | Above 1 s | Share | Median | 95th percentile | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| A with B | 49,980 | 21,300 | 42.62% | 0.668 s | 10.916 s | 256.261 s |
| A with C | 48,060 | 18,384 | 38.25% | 0.497 s | 10.334 s | 298.126 s |

The two percentages were recalculated as 21,300 divided by 49,980 and 18,384 divided by 48,060. The distribution summaries are reported from the original audit. The comparisons share A and have different sets of matched bars. Pooling them as independent observations or attributing the difference to one instrument would require additional evidence.

## What a shared bar label establishes

Consider two quotes in the same five-minute interval, one last updated two seconds after the interval began and the other at the 299th second. They share a bar label despite a 297-second separation. This illustrative example shows how a large difference can occur without any discrepancy in the bar keys.

In the observed data the maximum for A with C was 298.126 seconds, or 99.38% of a 300-second interval. The maximum describes one extreme. The counts above one second show how widely the phenomenon extended beyond that extreme.

## Relative timing and absolute timing

A uniform clock correction applied to both legs cancels when their difference is taken. Such a correction cannot shrink the skew already measured. Conversely, a small difference cannot establish freshness because both quotes might be old. A full audit needs separate measures of cross-leg skew and each quote’s age relative to a verified decision time.

The archive did not establish historical UTC offsets, field semantics or physical receipt times. It recorded no certified synchronized observations. This means the verification requirement remained unmet. It does not mean all observations were proved asynchronous.

## Limits and connection to earlier work

The findings concern source labels from one archived environment. They do not measure network latency, executable prices or an independent sample of market events. The original [FX triangle audit](fx-triangular-quote-audit.md) examined how quote-quality checks changed apparent margins. This study instead describes timing differences inside matching index bars, without estimating a margin or backtesting a trading rule.

A follow-up should compare the same bar intersection across all three instruments and report the distribution of per-leg ages alongside skew. This would separate changes in sample availability from changes in timing.

## Disclosure

Exploratory working paper, without peer review. AI assistance was used in drafting and arithmetic checks. The analysis relies on archived summaries. Source code, raw records, private identifiers and proprietary trading rules remain undisclosed.
