"""Table IX: final state of the cycling cases of set E in which the proposed method holds the devices."""
from statistics import median
from common import group, read, table

runs = [r for r in read("random_power_flow_runs.csv") if r["set"] == "E" and r["class"] == "cycling"]
key = lambda r: (r["network"], r["case"])
for g in ("Nordic and combined system", "large system"):
    held = {key(r) for r in runs if group(r) == g and r["safeguard"] == "proposed method" and r["status"] == "held"}
    rows = []
    for s in ("cap of 20 solutions", "counter, three reversals", "counter, five changes", "proposed method"):
        sel = [r for r in runs if group(r) == g and r["safeguard"] == s and key(r) in held]
        rows.append([s, f"{median(float(r['violation_sum']) for r in sel):.2f}", sum(float(r["violation_max"]) > 1 for r in sel)])
    print(f"{g}, {len(held)} cases")
    table(["Safeguard", "Median sum of violations", "Cases above one width"], rows)
