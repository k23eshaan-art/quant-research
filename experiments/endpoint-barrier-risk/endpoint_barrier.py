"""Compare lower-barrier observations for bridges with equal endpoints."""
import csv
import math
from collections import Counter
from pathlib import Path
from random import Random

PATHS = 24000
SEED = 73021
FINE = 192
GRIDS = (1, 12, 48, FINE)
SCALES = (0.8, 1.5, 2.5)
END = 0.75
BARRIER = -1.0


def crossing_probability(start, end, barrier, scale):
    if min(start, end) <= barrier:
        return 1.0
    return math.exp(-2 * (start - barrier) * (end - barrier) / scale**2)


def grid_hits(walk, scale):
    terminal = walk[-1]
    first = {grid: False for grid in GRIDS}
    for step, position in enumerate(walk, 1):
        t = step / FINE
        level = t * END + scale * (position - t * terminal)
        if level <= BARRIER:
            for grid in GRIDS:
                if step % (FINE // grid) == 0:
                    first[grid] = True
    return first


def main():
    assert crossing_probability(0, -1, -1, 1) == 1.0
    assert math.isclose(crossing_probability(0, 0, -1, 1), math.exp(-2))
    assert not any(grid_hits([0.0] * FINE, 2.5).values())
    assert grid_hits([-2.0] * (FINE - 1) + [0.0], 0.8)[12]
    rng = Random(SEED)
    counts = Counter()
    noise_sd = 1 / math.sqrt(FINE)
    for _ in range(PATHS):
        walk = []
        x = 0.0
        for _ in range(FINE):
            x += rng.gauss(0, noise_sd)
            walk.append(x)
        prior = {grid: False for grid in GRIDS}
        for scale in SCALES:
            hits = grid_hits(walk, scale)
            assert not hits[1]
            assert list(hits.values()) == sorted(hits.values())
            for grid in GRIDS:
                assert not prior[grid] or hits[grid]
                counts[scale, grid] += hits[grid]
            prior = hits
    target = Path(__file__).with_name("endpoint-barrier-results.csv")
    with target.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("diffusion_scale", "observation_grid", "paths", "hits",
                         "simulated_hit_probability", "monte_carlo_se",
                         "continuous_hit_probability"))
        for scale in SCALES:
            exact = crossing_probability(0, END, BARRIER, scale)
            for grid in GRIDS:
                hits = counts[scale, grid]
                p = hits / PATHS
                se = math.sqrt(p * (1 - p) / PATHS)
                assert p <= exact + 4 * se
                writer.writerow((scale, grid, PATHS, hits, f"{p:.8f}",
                                 f"{se:.8f}", f"{exact:.8f}"))


if __name__ == "__main__":
    main()
