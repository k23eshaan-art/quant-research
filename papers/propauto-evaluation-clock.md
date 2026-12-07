# How long is a 43,200-bar evaluation?

**Eshaan Kumar · Working paper · December 2026**

A simulator describes each draw of 43,200 one-minute observations as a 30-day prop evaluation. In the archived US100 macro bar file, the median draw spans **46.60 calendar days**. Even the shortest spans 43.29 days. The distinction changes the question a reported pass rate can answer.

## Data and measurement

The source is the one-minute OHLCV parquet accompanying PROPAUTO. Its filename identifies the series as US100. The accompanying extraction scripts refer to NQ futures, and the parquet carries no contract identifier. Treat the observations as the archive's futures-related research series. Broker CFD quotes and executable prices would require separate evidence.

I reproduced the engine's positive-close filter, lagged close, true range, 14-bar average true range, return calculation and missing-row removal. The result contains 5,309,188 ordered, unique UTC timestamps from 7 June 2010 through 29 May 2026. For each permissible start I subtracted the first timestamp from the last timestamp in its slice. The engine's inclusive maximum start index leaves the final row unused. Enumerating all 5,265,988 eligible starts eliminates random sampling error for this file.

| Elapsed calendar days | Minimum | 5th percentile | Median | 95th percentile | Maximum |
|---|---:|---:|---:|---:|---:|
| Full evaluation slice | 43.29 | 43.46 | 46.60 | 54.74 | 61.60 |

The slice includes 300 bars of strategy warm-up. Measuring from bar index 300 to the final bar gives a median of **46.25 days**, with a range of 43.08 to 61.38. Calendar gaps count toward elapsed time. The timestamps alone cannot distinguish every market closure from a missing observation.

## What repeated draws measure

Two uniformly and independently drawn starts have a **1.63%** chance of sharing at least one bar. With N eligible starts and width W, the overlap probability is [N(2W−1)−W(W−1)]/N², obtained by counting start pairs whose index distance is below W. The archive can fit at most 122 wholly disjoint windows of this width. Repeated draws can estimate the fraction of starts that pass on this particular history with considerable numerical precision. They provide progressively less new information about performance across future market histories.

For a 30-calendar-day question, define the deadline relative to the first eligible decision timestamp and score target hits, breaches and timeouts against that deadline. A funded-survival test also needs its own horizon measured from qualification. The present audit measures time available in the supplied slices. An account can pass or fail before a slice ends, and no change in pass rate has been estimated here.

## Reproduction

Run the following with Python, NumPy and pandas with parquet support, passing the archived one-minute parquet path as the first argument. The source data remain privately held.

```python
from pathlib import Path
import numpy as np
import pandas as pd
import sys
d=pd.read_parquet(sys.argv[1])
assert d.index.is_monotonic_increasing and d.index.is_unique
d=d[d.close>0].copy()
prev=d.close.shift()
d['prev_close']=prev
d['tr']=np.maximum(d.high-d.low,np.maximum(abs(d.high-prev),abs(d.low-prev)))
d['atr']=d.tr.rolling(14).mean()
d['returns']=np.log(d.close/prev)
d=d.dropna()
w=43200
t=d.index.to_numpy(dtype='datetime64[ns]')
elapsed=(t[w-1:-1]-t[:-w])/np.timedelta64(1,'D')
print(len(t),t[0],t[-1],len(elapsed),np.percentile(elapsed,[0,5,25,50,75,95,100]),np.mean(elapsed>30))
n=len(elapsed)
p=(n*(2*w-1)-w*(w-1))/n**2
print(p, len(t)//w)
active=(t[w-1:-1]-t[300:len(t)-w+300])/np.timedelta64(1,'D')
print(np.percentile(active,[0,50,100]))
```

