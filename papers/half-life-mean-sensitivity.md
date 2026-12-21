# When does knowing the mean improve half-life estimates?

Eshaan Kumar · Working paper · Synthetic experiment

For a slowly reverting process, should we estimate its equilibrium or fix it in advance? When the equilibrium was known exactly, fixing it cut the failure rate from **50.40% to 39.85%** at 4,096 transitions and persistence 0.999. At 16,384 transitions the failure rate moved the other way, even as the median error improved.

## What changed between fits

I extended the [half-life estimation study](half-life-estimation-error.md) by fitting each simulated path three times. The first fit estimates an intercept by ordinary least squares. The second uses the true equilibrium of zero. The third fixes the equilibrium one stationary standard deviation above zero. Both fixed fits regress the next deviation from the chosen center on the current deviation through the origin.

A failure means that the fitted slope falls outside (0, 1) or that the estimated half-life differs from the true value by more than 50%. Half-life is log(0.5) / log(φ). Each cell below counts failures out of 2,000 paths. The estimated-intercept column reproduces all nine failure counts from the earlier study.

| Transitions | φ | Estimated intercept | True center | Shifted center |
| ---: | ---: | ---: | ---: | ---: |
| 1024 | 0.9 | 2 | 3 | 1928 |
| 1024 | 0.99 | 430 | 444 | 1350 |
| 1024 | 0.999 | 1787 | 1344 | 1393 |
| 4096 | 0.9 | 0 | 0 | 2000 |
| 4096 | 0.99 | 48 | 64 | 1723 |
| 4096 | 0.999 | 1008 | 797 | 1199 |
| 16384 | 0.9 | 0 | 0 | 2000 |
| 16384 | 0.99 | 0 | 0 | 1979 |
| 16384 | 0.999 | 204 | 236 | 1427 |

## Why the two error measures disagree

At φ = 0.999 and 4,096 transitions, fixing the true mean rescued 421 previously failed paths and caused 210 previously successful paths to fail. The net change was −10.55 percentage points with a paired Monte Carlo standard error of 1.23 points.

At 16,384 transitions, all estimates under both methods were admissible. Fixing the true mean reduced median absolute relative error from 23.915% to 22.205%. But only 65 paths crossed the threshold favorably and 97 crossed it unfavorably. The resulting increase of 1.60 percentage points had a paired standard error of 0.64 points. A better middle observation does not guarantee fewer large misses. This comparison is descriptive and depends on the chosen cutoff.

## Why more observations can reinforce the wrong answer

Let X be the current value of a stationary zero-mean AR(1) process with variance σ² and Y its next value. The population slope around a fixed center c is

$$
\frac{E[(X-c)(Y-c)]}{E[(X-c)^2]} =
\frac{φσ^2+c^2}{σ^2+c^2}.
$$

The cross terms vanish because both means are zero. At c = σ the slope becomes (1 + φ) / 2. For φ = 0.9 this turns a half-life of 6.58 steps into 13.51. More data concentrates the fit around the wrong value. All 2,000 shifted fits failed at 16,384 transitions in that setting.

## Reproduction

Run the [standalone script](../experiments/compare_means.py) from the repository root with Python 3.11 or newer and compare stdout with the [27 result rows](../experiments/half_life_results.csv).

```sh
python -m pip install numpy==2.4.4
python experiments/compare_means.py
```

The generator uses PCG64 with seed 20261221, moving through sample lengths in ascending order. Each batch contains 100 independent standard normal sequences. The first draw times σ = 1 / √(1 − φ²) gives the initial state. Subsequent draws are unit-variance innovations in the recursion X(t+1) = φ X(t) + Z(t+1). Each length uses 20 batches. The same innovations are reused across persistence settings within a batch and the same paths across methods. The 54,000 fits are therefore dependent.

The CSV reports median absolute relative errors among admissible fits only. Paired standard errors use the sample standard deviation of the pathwise difference in failure indicators divided by √2000 and multiplied by 100. The script checks the slope calculation against least squares, translation invariance and the admissibility boundaries before simulation.

The known center is an idealized benchmark. The shifted center is a stress test. Neither describes how an equilibrium would be learned from changing market data. This experiment makes no claim about trading returns. Prepared with AI assistance.
