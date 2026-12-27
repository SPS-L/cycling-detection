"""Table VI: iteration at which each detection algorithm establishes the cycle, on the cycles of set B.

A sequence with prefix length mu and cycle length lambda is represented by the states 0, 1, ..., mu + lambda - 1,
after which state mu follows again. The iteration of Floyd and Brent depends on mu and lambda only.
"""
from statistics import median
from common import read, table


def state(k, mu, lam):
    return k if k < mu + lam else mu + (k - mu) % lam


def floyd(mu, lam):
    i = 1
    while state(i, mu, lam) != state(2 * i, mu, lam):
        i += 1
    return 2 * i


def brent(mu, lam):
    ref, power, k = 0, 1, 1
    while state(k, mu, lam) != state(ref, mu, lam):
        if k - ref == power:
            ref, power = k, 2 * power
        k += 1
    return k


cycles = [(int(r["mu"]), int(r["lambda"])) for r in read("cycles_set_B.csv")]
rows = []
for name, f in (("First repeated state (proposed)", lambda m, l: m + l), ("Stack, upper end mu + 2 lambda - 1", lambda m, l: m + 2 * l - 1),
                ("Brent", brent), ("Floyd", floyd)):
    it = [f(m, l) for m, l in cycles]
    extra = [i - (m + l) for i, (m, l) in zip(it, cycles)]
    rows.append([name, f"{median(it):g}", sum(it), f"{median(extra):g}", max(extra)])
table(["Algorithm", "Median iteration", f"Sum over {len(cycles)} cycles", "Additional solutions, median", "largest"], rows)
