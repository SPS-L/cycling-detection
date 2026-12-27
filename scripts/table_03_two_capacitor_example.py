"""Table III: outcome of the proposed method in the two-capacitor example."""
from common import read, table

rows = []
for rating in ("30", "58.25"):
    run = [r for r in read("two_capacitor_example.csv") if r["rating_Mvar"] == rating and r["loop"] == "proposed method"]
    last = run[-1]
    n = {p: sum(r["phase"] == p for r in run) for p in ("up to the detection", "continuation", "hold")}
    rows.append([rating, "resolved" if last["end_of_run"] == "converged" else "held", f"({last['z1']},{last['z2']})",
                 f"{float(last['voltage_pu']):.3f}", f"{len(run)} ({n['up to the detection']}, {n['continuation']}, {n['hold']})",
                 f"{float(last['violation_1']) + float(last['violation_2']):.2f}"])
table(["Rating (Mvar)", "Outcome", "Final state", "U (pu)", "Solutions", "Residual violation"], rows)
