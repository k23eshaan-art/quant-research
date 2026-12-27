# Identical endpoints, different barrier risk

Eshaan Kumar · 27 December 2026 · Working paper

## Abstract

A fixed-horizon outcome cannot reveal whether a path hit an adverse threshold before the endpoint. We illustrate the size of this information gap by holding the start and finish identical across synthetic Brownian bridges while varying their fluctuations between observations. At the highest tested fluctuation scale, observing only the endpoint records zero lower-barrier hits. A grid of 12 observations detects hits on 37.02% of paths, and a grid of 192 detects 51.71%. The exact probability with continuous observation is 57.12%. These are properties of a controlled model and do not estimate risk for an actual strategy.

## Motivation

An archived forecast audit treated fixed-horizon validation and path-dependent validation as separate tasks. Its measurements of adverse movement were based on sampled closes. This note isolates the observation problem with new synthetic paths and uses the Brownian bridge reflection formula as a known reference. It studies whether a barrier was crossed somewhere along a fully specified synthetic path. The related [quote replay paper](https://doi.org/10.5281/zenodo.25674733) asks which quotes were available or potentially executable.

## Design

Every path starts at zero, ends at +0.75, runs for one time unit, and has a lower barrier at -1. The values are dimensionless. For a standard Brownian motion W on this interval, define the synthetic path at time t as:

    X(t) = 0.75 t + sigma [W(t) - t W(1)].

The bracketed term is zero at both endpoints. Increasing sigma changes fluctuations between endpoints while leaving the endpoint gain identical. We examine sigma values of 0.8, 1.5 and 2.5. For each of 24,000 independent Brownian paths, we reuse the same random increments across all three scales. The observation grids are nested and contain 1, 12, 48 or 192 equally spaced times, excluding the start and including the endpoint.

## Continuous reference

For a Brownian bridge starting at x and ending at y, over one time unit at scale sigma, the probability of touching a lower barrier a is 1 if an endpoint is at or below a. When both endpoints are above a, reflection gives:

    P(hit a | x, y) = exp(-2 (x-a)(y-a) / sigma^2).

Reflecting a path after its first barrier hit replaces the endpoint y with 2a-y. The conditional crossing probability is the Gaussian transition density for the reflected endpoint divided by the density for the original endpoint. With x = 0, y = 0.75 and a = -1, the exponent becomes -3.5/sigma^2. This reference integrates over continuous paths between grid points.

## Results

Barrier hit probability, in percent. The first four numerical columns are simulated discrete observations. The last column is exact under the model.

| Fluctuation scale | Endpoint only | 12 observations | 48 observations | 192 observations | Continuous |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.8 | 0.00 | 0.13 | 0.22 | 0.30 | 0.42 |
| 1.5 | 0.00 | 10.64 | 15.09 | 17.95 | 21.11 |
| 2.5 | 0.00 | 37.02 | 46.53 | 51.71 | 57.12 |

At scale 2.5, the 192-point grid still falls 5.41 percentage points below the continuous reference. The Monte Carlo standard error for that grid estimate is 0.32 percentage points. The endpoint-only result is zero by construction. The script checks that denser grids never remove a hit on a given path and that increasing the scale never removes a hit for these parameters. It also checks the formula in two special cases and checks the simulated rates against the continuous upper bound with an allowance for simulation error.

## Interpretation

Two systems can agree on every endpoint and disagree on barrier outcomes. A replay intended to validate a path-dependent rule needs observations and an explicit timing policy appropriate to that rule. Sampling more frequently increases the observed hit rate on a nested grid in this model. The continuous formula depends on the bridge assumptions. Market paths can jump, quotes can disappear, and a barrier touch does not certify an executable fill. This experiment does not estimate market risk, fill probability, or an appropriate live monitoring frequency.

## Reproduction and disclosure

Run the accompanying endpoint_barrier.py with Python 3.10 or newer. It uses the standard library and writes endpoint-barrier-results.csv. The inputs are dimensionless and synthetic. Codex assisted with the experiment design, implementation, verification and drafting.

## Reference

Fu, J. C., and Wu, T.-L. (2010). *Linear and nonlinear boundary crossing probabilities for Brownian motion and related processes*. [Journal of Applied Probability](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/linear-and-nonlinear-boundary-crossing-probabilities-for-brownian-motion-and-related-processes/9F21FF555E61C5ACFD7A1D7C662285AD).

