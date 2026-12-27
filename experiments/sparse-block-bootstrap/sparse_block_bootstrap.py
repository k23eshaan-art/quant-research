"""Exact and simulated empty-cell probabilities for circular day blocks."""
import csv
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from random import Random

DAYS = 120
CELLS = 12
TRIALS = 12000
SEED = 82311


def supports(size, arrangement):
    if arrangement == "contiguous":
        return [range(j * size, (j + 1) * size) for j in range(CELLS)]
    return [range(j, j + CELLS * size, CELLS) for j in range(CELLS)]


def start_masks(days, cells, width):
    return [
        sum(1 << start for start in {(d - offset) % days for d in cell
                                    for offset in range(width)})
        for cell in cells
    ]


def family_probability(days, draws, masks):
    unions = [0] * (1 << len(masks))
    coefficients = Counter()
    for subset in range(1, len(unions)):
        bit = subset & -subset
        unions[subset] = unions[subset ^ bit] | masks[bit.bit_length() - 1]
        coefficients[unions[subset].bit_count()] += (
            1 if subset.bit_count() % 2 else -1
        )
    numerator = sum(sign * (days - count) ** draws
                    for count, sign in coefficients.items())
    return Fraction(numerator, days ** draws)


def simulation(days, draws, masks, rng):
    start_hits = [
        sum(1 << j for j, mask in enumerate(masks) if mask & (1 << start))
        for start in range(days)
    ]
    all_cells = (1 << len(masks)) - 1
    failures = 0
    for _ in range(TRIALS):
        hit = 0
        for _ in range(draws):
            hit |= start_hits[rng.randrange(days)]
            if hit == all_cells:
                break
        failures += hit != all_cells
    return failures / TRIALS


def validate():
    days, width = 6, 2
    cells = [[0, 1], [3, 4]]
    draws = days // width
    masks = start_masks(days, cells, width)
    failed = sum(
        any(not any(mask & (1 << s) for s in starts) for mask in masks)
        for starts in product(range(days), repeat=draws)
    )
    assert family_probability(days, draws, masks) == Fraction(failed, days**draws)
    assert start_masks(6, [[0]], 2) == [33]
    assert family_probability(6, 1, [63]) == 0


def main():
    validate()
    rng = Random(SEED)
    rows = []
    for size, arrangement, width in product(
        (2, 3, 6), ("contiguous", "spaced"), (1, 5, 10)
    ):
        masks = start_masks(DAYS, supports(size, arrangement), width)
        draws = DAYS // width
        exact = family_probability(DAYS, draws, masks)
        simulated = simulation(DAYS, draws, masks, rng)
        assert abs(float(exact) - simulated) < 0.022
        rows.append(dict(active_days_per_cell=size, arrangement=arrangement,
                         block_days=width, probability_exact=f"{float(exact):.8f}",
                         probability_simulated=f"{simulated:.8f}",
                         infinite_95pct_cutoff=exact > Fraction(1, 20)))
    target = Path(__file__).with_name("sparse-block-bootstrap-results.csv")
    with target.open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()

