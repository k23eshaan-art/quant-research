"""Replicate the synthetic half-life study and compare three mean assumptions.

Python 3.10+ and NumPy. No file inputs or network access. Results go to stdout.
The three fits in each comparison use exactly the same simulated paths.
"""
import csv
import sys

import numpy as np


def fit(paths, center=None):
    """Fit a slope, estimating an intercept unless the center is supplied."""
    x, y = paths[:, :-1], paths[:, 1:]
    if center is None:
        x = x - x.mean(axis=1, keepdims=True)
        y = y - y.mean(axis=1, keepdims=True)
    else:
        x, y = x - center, y - center
    return (x * y).sum(axis=1) / (x * x).sum(axis=1)


def evaluate(slopes, phi):
    valid = (slopes > 0) & (slopes < 1)
    error = np.abs(np.log(phi) / np.log(slopes[valid]) - 1)
    failed = ~valid
    failed[valid] = error > 0.5
    return int(valid.sum()), float(np.median(error) * 100), failed


def experiment():
    rng = np.random.Generator(np.random.PCG64(20261221))
    for n in (1024, 4096, 16384):
        draws = {phi: [] for phi in (0.9, 0.99, 0.999)}
        for _ in range(20):
            z = rng.standard_normal((100, n + 1))
            for phi in draws:
                scale = 1 / np.sqrt(1 - phi**2)
                paths = z.copy()
                paths[:, 0] *= scale
                for t in range(1, n + 1):
                    paths[:, t] += phi * paths[:, t - 1]
                draws[phi].append(np.stack([fit(paths, c) for c in (None, 0, scale)]))
        for phi, batches in draws.items():
            slopes = np.concatenate(batches, axis=1)
            stats = [evaluate(s, phi) for s in slopes]
            baseline = stats[0][2]
            for name, (valid, median, failed) in zip(("estimated", "true", "shifted"), stats):
                rescued = int((baseline & ~failed).sum())
                harmed = int((~baseline & failed).sum())
                delta = failed.astype(float) - baseline.astype(float)
                se = 100 * delta.std(ddof=1) / np.sqrt(len(delta))
                yield (n, phi, name, valid, round(median, 3), int(failed.sum()),
                       rescued, harmed, round(se, 3))


def self_test():
    x = np.array([[1., 3., 2., 6.], [1., 2., 5., 4.]])
    for center in (None, 0, 1.5):
        for row, slope in zip(x, fit(x, center)):
            if center is None:
                design = np.column_stack((row[:-1], np.ones(len(row)-1)))
                target = row[1:]
            else:
                design = (row[:-1] - center)[:, None]
                target = row[1:] - center
            ref = np.linalg.lstsq(design, target, rcond=None)[0][0]
            np.testing.assert_allclose(slope, ref, atol=1e-12)
    np.testing.assert_allclose(fit(x), fit(x + 17))
    np.testing.assert_allclose(fit(x, 0), fit(x + 17, 17))
    valid, _, failed = evaluate(np.array([-1., 0., 0.9, 0.99, 1., 1.1]), 0.9)
    np.testing.assert_equal(valid, 2)
    np.testing.assert_array_equal(failed, [True, True, False, True, True, True])


if __name__ == "__main__":
    self_test()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["steps", "phi", "mean", "valid", "median_error_pct", "failures",
                     "rescued_vs_estimated", "harmed_vs_estimated", "paired_se_pp"])
    writer.writerows(experiment())
