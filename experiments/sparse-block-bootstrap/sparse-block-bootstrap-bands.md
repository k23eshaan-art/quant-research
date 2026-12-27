# When sparse test families make circular block bootstrap bands unbounded

Eshaan Kumar · 27 December 2026 · Working paper

## Abstract

A simultaneous bootstrap procedure that assigns an infinite maximum to any draw missing an included test cell has an infinite population 95% cutoff when more than 5% of draws have a missing cell. We compute this probability exactly for synthetic circular block designs. With 12 cells, each supported on six of 120 days, five-day blocks produce a missing cell with probability 78.47% when each cell's days are contiguous and 0.99% when they are spaced 12 days apart. Equal counts of active days can conceal large differences in whether a simultaneous band can be computed.

## From the original research to the new experiment

An archived foreign-exchange forecast audit resampled days in blocks and withheld a global convergence band when sparse cells repeatedly disappeared. This note isolates that problem using new synthetic day layouts and independent code. The earlier [block bootstrap calibration paper](https://doi.org/10.5281/zenodo.25674705) measured false openings of a mean-estimation gate under serial dependence. Here the quantity of interest is the probability that a family-level maximum is undefined because a cell is missing.

## Design

Take 120 ordered days and a fixed family of 12 test cells. Each cell has 2, 3 or 6 active days. Its statistic requires at least one of those days. In one layout, the active days for a cell are consecutive. In the other, successive active days for a cell are 12 days apart. The cells use distinct days within each layout. Other days stay in the sampling frame.

For block width L, draw 120/L starts independently and uniformly from the 120 days. Each start contributes L consecutive days, wrapping at the end of the series. Use the same starts for every cell. We use block widths of 1, 5 and 10 days. A real statistic may also be undefined because of zero estimated variance, minimum-sample rules or a failed fit.

## Exact calculation

For cell j let A(j) be the set of block starts whose blocks meet one or more of its active days. For a nonempty subset J of cells, all cells in J are absent exactly when each start avoids the union of their start sets. Consequently,

    P(all cells in J absent) = [1 - |union of A(j) over j in J| / 120]^(120/L).

Inclusion-exclusion over the 4,095 nonempty subsets gives the probability that any cell is absent. The implementation uses exact integer arithmetic for the sum and divides once at the end.

If each draw with a missing cell is assigned an infinite maximum and those draws have probability above 5%, the finite part of the distribution has total mass below 95%. The population 95% cutoff is then infinite. At exactly 5%, the result can depend on the remaining distribution and the quantile convention. A finite set of bootstrap draws also has sampling error in the realized fraction of missing cells.

## Results

Probability that at least one of the 12 cells is missing, as a percentage.

| Active days per cell | Placement | 1-day blocks | 5-day blocks | 10-day blocks |
| ---: | --- | ---: | ---: | ---: |
| 2 | Contiguous | 82.94 | 92.71 | 85.04 |
| 2 | Spaced | 82.94 | 54.24 | 37.11 |
| 3 | Contiguous | 45.25 | 91.44 | 89.01 |
| 3 | Spaced | 45.25 | 25.02 | 14.60 |
| 6 | Contiguous | 2.53 | 78.47 | 89.52 |
| 6 | Spaced | 2.53 | 0.99 | 0.22 |

One-day sampling is invariant to relabeling days, so each pair of layouts gives equal results in the first column. With five-day blocks and six active days, a contiguous cell can be reached from 10 block starts and a spaced cell from 30. The same 24 draws therefore miss an individual contiguous cell with probability (110/120)^24 and an individual spaced cell with probability (90/120)^24. The family calculation also accounts for dependence between cells' absences.

A fixed-seed simulation used 12,000 resamples in each of the 18 configurations. The largest absolute difference from the exact probabilities was 0.66 percentage points after rounding. The script also checks the exact formula against exhaustive enumeration in a smaller example.

## Implications and limits

The result concerns the availability of cell statistics under one explicit missing-cell convention. It does not estimate confidence-band coverage, statistical power or the appropriate block width for real data. Shortening blocks can improve support for some layouts while representing dependence poorly. Discarding undefined draws changes the resampling distribution to one conditional on every included cell being present.

For a family fixed in advance, report active-day counts and the fraction of joint resamples with an undefined statistic. Where the declared procedure cannot produce a finite band, report that outcome alongside the cell summaries. Changes to the test family or the inference procedure require their own justification.

## Reproduction

Run the accompanying Python script, sparse_block_bootstrap.py, with Python 3.10 or newer. It uses only the standard library and writes sparse-block-bootstrap-results.csv. The CSV gives the exact and simulated probabilities and whether missing cells force the population 95% cutoff to be infinite.

## Reference

Politis, D. N., and Romano, J. P. *A Circular Block-Resampling Procedure for Stationary Data*. [Stanford Department of Statistics technical report](https://statistics.stanford.edu/technical-reports/circular-block-resampling-procedure-stationary-data).

