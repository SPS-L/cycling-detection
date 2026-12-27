"""Shared helpers of the recount scripts."""
import csv
import os
from math import comb

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def read(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


def sign_test(first_only, second_only):
    """Two-sided exact sign test on the cases decided for one treatment only."""
    n, k = first_only + second_only, min(first_only, second_only)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def table(head, rows):
    rows = [[str(x) for x in row] for row in rows]
    width = [max(len(h), *(len(r[i]) for r in rows)) for i, h in enumerate(head)]
    for row in [head, ["-" * w for w in width]] + rows:
        print("  ".join(x.ljust(w) for x, w in zip(row, width)))
    print()


def resolved(run):
    """A cycling case is resolved if the run converges and no device rule is violated."""
    return run["status"] == "converged" and run["violated_devices"] == "0"


def group(run):
    return "large system" if run["network"] == "large" else "Nordic and combined system"


def positions(run, units_equal):
    """Final tap positions; with units_equal the positions of parallel units are compared as a sorted list."""
    p = {d: int(v) for d, v in (x.split("=") for x in run["final_positions"].split())}
    if not units_equal:
        return tuple(sorted(p.items()))
    out, used = [], set()
    for g in run["parallel_units"].split():
        units = g.split("+")
        used.update(units)
        out.append((g, tuple(sorted(p[d] for d in units))))
    return tuple(sorted(out + [(d, (v,)) for d, v in p.items() if d not in used]))


def time_domain(name):
    """Runs of one set by (step, treatment, case), the reference by case, and the cases that settle and hunt in it."""
    runs = {(r["step_s"], r["treatment"], int(r["case"])): r for r in read("tap_changer_time_domain_runs.csv") if r["set"] == name}
    ref = {c: r for (h, t, c), r in runs.items() if t == "exact zero-crossing reference"}
    settle = sorted(c for c in ref if ref[c]["label"] == "settles")
    hunt = sorted(c for c in ref if ref[c]["label"] == "hunts")
    return runs, ref, settle, hunt


def reach(runs, ref, cases, step, treatment, units_equal=True):
    """Cases that settle at the tap positions of the reference."""
    return {c for c in cases if runs[step, treatment, c]["label"] == "settles"
            and positions(runs[step, treatment, c], units_equal) == positions(ref[c], units_equal)}
