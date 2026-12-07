# When does a positive lower confidence bound occur under zero expectancy?

**Eshaan Kumar · Working paper · December 2026**

A trading research gate can require the one-sided 95% lower confidence bound for average return to exceed zero. How often would that gate open on a process whose mean is exactly zero? In this controlled experiment the answer ranges from **4.0% to 34.2%**, depending on return persistence and the length of the blocks resampled.

## Experiment

QUANTUM's predictor computes a circular moving-block percentile bound. Each bootstrap draw concatenates blocks beginning at uniformly sampled positions and wraps at the series boundary. The fifth percentile of the resampled means is the lower bound. I reproduced that calculation and checked it against the archived helper on a fixed input for all three block lengths.

Each cell uses 500 independent paths of 120 observations. The process is stationary Gaussian AR(1), initialized with unit variance. Innovations have variance 1−ρ², so all three persistence settings have identical marginal variance and zero population mean. For each path I tested three block lengths using 399 bootstrap draws per length. The three columns share paths within each row. A false positive means the computed lower bound strictly exceeded zero.

| Lag-one correlation ρ | Block of 1 | Block of 5 | Block of 15 |
|---|---:|---:|---:|
| 0.0 | 20/500 (4.0%) | 21/500 (4.2%) | 28/500 (5.6%) |
| 0.6 | 112/500 (22.4%) | 51/500 (10.2%) | 48/500 (9.6%) |
| 0.9 | 171/500 (34.2%) | 110/500 (22.0%) | 83/500 (16.6%) |

## Interpretation

At ρ = 0.9, returns of the same sign tend to cluster. Resampling individual observations breaks those runs and can make the estimated mean appear too precise. Lengthening the block to 15 reduced false openings from 171 to 83 on the same 500 paths. A nominally calibrated 5% gate would open about 25 times. Near a true 5% rate, the Monte Carlo standard error for 500 independent paths is about 0.97 percentage points.

These results isolate one statistical gate. They do not estimate the false-entry frequency of the full strategy, which also selects signals and applies other filters. The experiment uses Gaussian returns, fixed sample length, a known zero mean and a limited grid of block sizes. Neither a universally adequate block length nor the persistence of any traded instrument follows from this design. A strategy-specific extension would rerun the gate under null paths matched to the spacing and dependence of the selected trade outcomes.

## Reproduction

The standalone Python and NumPy program below regenerates the table. It prints the counts in column order.

```python
import numpy as np
def lower(x,b,rng):
    n=len(x)
    starts=rng.integers(0,n,size=(399,(n+b-1)//b))
    idx=((starts[:,:,None]+np.arange(b))%n).reshape(399,-1)[:,:n]
    return np.quantile(x[idx].mean(axis=1),0.05)
for j,rho in enumerate([0.0,0.6,0.9]):
    paths=np.random.default_rng(24680+j)
    boots=[np.random.default_rng(91000+10*j+k) for k in range(3)]
    counts=np.zeros(3,dtype=int)
    for _ in range(500):
        x=paths.normal(size=120)
        for t in range(1,len(x)):
            x[t]=rho*x[t-1]+np.sqrt(1-rho**2)*x[t]
        for k,b in enumerate([1,5,15]):
            counts[k]+=lower(x,b,boots[k])>0
    print(rho,counts)
```

