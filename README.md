# Quantitative research by Eshaan Kumar

Twenty-two working papers on FX quote quality, hedge estimation, defensive allocation, model validation, intraday reversal, options activity, market-data systems and arithmetic optimization. The studies report historical simulations, mathematical attribution and controlled simulation experiments. Each paper describes the evidence available for its conclusions.

1. [How often do positive FX triangle margins survive quote-quality checks?](papers/fx-triangular-quote-audit.md)
2. [When refitting a currency hedge creates apparent convergence](papers/rolling-fx-hedge.md)
3. [The return and drawdown of defensive ETF momentum](papers/defensive-etf-momentum.md)
4. [A persistence filter that passes independent random walks](papers/hurst-filter-null-test.md)
5. [Forecast accuracy and abstention in an EUR/USD trading model](papers/eurusd-model-abstention.md)
6. [An opening reversal that failed to replicate in USTEC](papers/ustec-opening-reversal.md)
7. [Does SPX options activity improve a US100 trading model?](papers/spx-options-activity-us100.md)
8. [How long is a 43,200-bar evaluation?](papers/propauto-evaluation-clock.md)
9. [When does a positive lower confidence bound occur under zero expectancy?](papers/quantum-block-bootstrap-coverage.md)
10. [Does the strongest FX cointegration result survive validation?](papers/fx-cointegration-rank-stability.md)
11. [When 95% coverage coexists with worse FX point forecasts](papers/fx-interval-coverage-and-point-error.md)
12. [What can 33 passing market-feed tests establish?](papers/feed-validation-boundaries.md)
13. [How 575 threshold exceedances produced zero qualifying events](papers/fx-screening-zero-events.md)
14. [How far apart are the last quotes in matching five-minute bars?](papers/matched-bars-quote-skew.md)
15. [How often does volatility clustering trigger a false autocorrelation alarm?](papers/volatility-and-autocorrelation.md)
16. [Can a relationship pass validation after its slope changes?](papers/refitting-and-slope-breaks.md)
17. [Three fits agree. What does that tell us about FX regimes?](papers/regime-label-stability.md)
18. [Which price was available, and which price could you trade?](papers/quote-replay-and-execution.md)
19. [Can a better arithmetic shortcut on small puzzles survive a stronger baseline?](papers/arithmetic-helper-selection.md)
20. [How precisely can we estimate a long half-life?](papers/half-life-estimation-error.md)
21. [Why did GARCH persistence look more precise than either coefficient?](papers/garch-offsetting-errors.md)
22. [Does the FX spread close more slowly, or did the sample change?](papers/same-origins-different-horizons.md)

## Reproduce the market-data experiments

These three public Kaggle notebooks generate synthetic inputs locally. Run the cells in order with Python, NumPy, pandas and Matplotlib. The [companion paper](papers/quote-replay-and-execution.md) gives the expected results, assumptions and links to the original Kaggle versions.

| Notebook | Question |
| --- | --- |
| [Delayed quote replay](notebooks/which-quote-was-available-replaying-delayed-data.ipynb) | Can the most recent delivery contain older information? |
| [Bid–ask bounce](notebooks/predictable-prints-the-bid-ask-bounce.ipynb) | How much does the fill assumption change a simulated result? |
| [Latency experiment](notebooks/same-quotes-different-fills-a-latency-experiment.ipynb) | Can identical observed quotes imply different execution prices? |

The December 21 additions were prepared with AI assistance. The FX note reanalyzes archived aggregate estimates. The arithmetic study reports bounded experiments and credits the public baseline. These are working papers without peer review.
