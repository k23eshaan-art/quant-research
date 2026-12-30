# Market microstructure and quantitative research

**Eshaan Kumar** · [ORCID](https://orcid.org/0009-0005-5949-4310) · [Research portfolio](https://k23eshaan-art.github.io/quant-research/) · [Kaggle](https://www.kaggle.com/eshaan23) · [Algorithm experiments](https://github.com/k23eshaan-art/General-Research) · [PlainForth VM](https://github.com/k23eshaan-art/PLAINFORTH-v2.0)

I study what a trading system could observe at decision time, what price it could execute against, and whether a signal survives a change in assumptions. This collection includes **25 working papers and research notes** and **three runnable Python notebooks**.

**[Explore the research notebook →](https://k23eshaan-art.github.io/quant-research/explore/)** Search 25 studies by title or topic, explore the software projects and change the fluctuation scale in an interactive barrier-crossing chart.

## Reproduce a result

| Study | What to check | Code | Archive |
| --- | --- | --- | --- |
| [Execution latency](papers/quote-replay-and-execution.md) | Keep the displayed quotes fixed and move the delay from venue to feed. | [Notebook](notebooks/same-quotes-different-fills-a-latency-experiment.ipynb) | [Zenodo](https://doi.org/10.5281/zenodo.25674733) |
| [Sparse block bootstrap](experiments/sparse-block-bootstrap/sparse-block-bootstrap-bands.md) | Keep the number of active days fixed and change their spacing. | [Python](experiments/sparse-block-bootstrap/sparse_block_bootstrap.py) | [Zenodo](https://doi.org/10.5281/zenodo.25674921) |
| [Barrier crossing](experiments/endpoint-barrier-risk/identical-endpoints-different-barrier-risk.md) | Compare sampled hits with the exact crossing probability for a Brownian bridge. | [Python](experiments/endpoint-barrier-risk/endpoint_barrier.py) | [Zenodo](https://doi.org/10.5281/zenodo.25685223) |

These three studies use synthetic data. Each paper describes the setup and the limits of the result. The Zenodo links identify archived versions for citation.

## Selected findings

| Question | Finding | Evidence |
| --- | --- | --- |
| [Did the FX triangle show a tradable discrepancy?](papers/fx-triangular-quote-audit.md) | Of 103 positive directional observations, 97 included a zero-width spread on at least one leg. Six survived the positive-spread check. | Eight sampled hours on one demo feed. No three-leg fills observed. |
| [What happens when a quote is delayed?](papers/quote-replay-and-execution.md) | With the same observed quotes and zero order delay, moving the latency from venue to feed changed the simulated mean from +1.110 to −2.500 ticks per pair. | Controlled simulation over 40 paths. [Run the experiment](notebooks/same-quotes-different-fills-a-latency-experiment.ipynb). |
| [Did the currency spread actually converge?](papers/rolling-fx-hedge.md) | Freezing the hedge at entry reduced apparent two-hour convergence from 7.861 to 0.596 basis points on the same 80 starts. | Retrospective attribution on training data. |
| [Did options activity add predictive value?](papers/spx-options-activity-us100.md) | One of 15 periods contributed more than the entire simulated improvement. Across the other 14 the augmented model trailed by 87.54 points. | Historical development study. Both models lost after modeled costs. |

## Run the market-data experiments

Open any notebook on GitHub to inspect its logic or use the Kaggle links to run it in a browser. For a local run, open the notebook in Jupyter with NumPy, pandas and Matplotlib installed. Run the cells in order in a fresh kernel. Each notebook can generate its own synthetic data offline.

| Notebook | Check your output | Hosted version |
| --- | --- | --- |
| [Delayed quote replay](notebooks/which-quote-was-available-replaying-delayed-data.ipynb) | The last delivery was stale at 19.61% of 130,997 decisions. | [Kaggle](https://www.kaggle.com/code/eshaan23/which-quote-was-available-replaying-delayed-data) |
| [Bid–ask bounce](notebooks/predictable-prints-the-bid-ask-bounce.ipynb) | Mean ticks per pair fell from +0.9966 at the prints to −1.9981 crossing the spread. | [Kaggle](https://www.kaggle.com/code/eshaan23/predictable-prints-the-bid-ask-bounce) |
| [Venue versus feed latency](notebooks/same-quotes-different-fills-a-latency-experiment.ipynb) | The slow-venue model's expected margin first became nonpositive at 3 ms of order delay. | [Kaggle](https://www.kaggle.com/code/eshaan23/same-quotes-different-fills-a-latency-experiment) |

## Working papers by topic

The numbers preserve the original publication order. Some papers revisit the same sample to answer different questions.

### Market data, execution and systems

- **01** · [How often do positive FX triangle margins survive quote-quality checks?](papers/fx-triangular-quote-audit.md)
- **12** · [What can 33 passing market-feed tests establish?](papers/feed-validation-boundaries.md)
- **14** · [How far apart are the last quotes in matching five-minute bars?](papers/matched-bars-quote-skew.md)
- **18** · [Which price was available, and which price could you trade?](papers/quote-replay-and-execution.md)

### FX, statistical arbitrage and time series

- **02** · [When refitting a currency hedge creates apparent convergence](papers/rolling-fx-hedge.md)
- **04** · [A persistence filter that passes independent random walks](papers/hurst-filter-null-test.md)
- **10** · [Does the strongest FX cointegration result survive validation?](papers/fx-cointegration-rank-stability.md)
- **11** · [When 95% coverage coexists with worse FX point forecasts](papers/fx-interval-coverage-and-point-error.md)
- **13** · [How 575 threshold exceedances produced zero qualifying events](papers/fx-screening-zero-events.md)
- **17** · [Three fits agree. What does that tell us about FX regimes?](papers/regime-label-stability.md)
- **20** · [How precisely can we estimate a long half-life?](papers/half-life-estimation-error.md)
- **23** · [When does knowing the mean improve half-life estimates?](papers/half-life-mean-sensitivity.md) · [Run the paired simulation](experiments/compare_means.py)
- **21** · [Why did GARCH persistence look more precise than either coefficient?](papers/garch-offsetting-errors.md)
- **22** · [Does the FX spread close more slowly, or did the sample change?](papers/same-origins-different-horizons.md)

### Strategy evaluation and robustness

- **03** · [The return and drawdown of defensive ETF momentum](papers/defensive-etf-momentum.md)
- **05** · [Forecast accuracy and abstention in an EUR/USD trading model](papers/eurusd-model-abstention.md)
- **06** · [An opening reversal that failed to replicate in USTEC](papers/ustec-opening-reversal.md)
- **07** · [Does SPX options activity improve a US100 trading model?](papers/spx-options-activity-us100.md)
- **08** · [How long is a 43,200-bar evaluation?](papers/propauto-evaluation-clock.md)
- **09** · [When does a positive lower confidence bound occur under zero expectancy?](papers/quantum-block-bootstrap-coverage.md)
- **15** · [How often does volatility clustering trigger a false autocorrelation alarm?](papers/volatility-and-autocorrelation.md)
- **16** · [Can a relationship pass validation after its slope changes?](papers/refitting-and-slope-breaks.md)
- **24** · [When sparse test families make circular block bootstrap bands unbounded](experiments/sparse-block-bootstrap/sparse-block-bootstrap-bands.md) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25674921)

### Stochastic simulation

- **25** · [Identical endpoints, different barrier risk](experiments/endpoint-barrier-risk/identical-endpoints-different-barrier-risk.md) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25685223)

### Combinatorial optimization

- **19** · [Can a better arithmetic shortcut on small puzzles survive a stronger baseline?](papers/arithmetic-helper-selection.md)

## Research boundaries

These are working papers without peer review. Historical studies describe their samples and limitations. Some use archived aggregates that cannot be regenerated from the public files. The synthetic notebooks are reproducible demonstrations. No live execution performance is claimed.

The December 21 additions were prepared with AI assistance. The FX regime note reanalyzes archived aggregate estimates. The arithmetic study reports bounded experiments and credits the public baseline. Later papers describe their own methods and assistance.

The sparse block bootstrap study extends a question from an archived audit using new synthetic examples. Codex assisted with the experiment design, code, numerical checks, and drafting.
