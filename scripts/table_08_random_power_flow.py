"""Table VIII: cycling cases resolved, median number of solutions on the cycling cases, and converging cases altered."""
from statistics import median
from common import group, read, resolved, table

runs = read("random_power_flow_runs.csv")
SAFEGUARDS = ("proposed method", "one at a time", "counter, three reversals", "counter, five changes", "cap of 20 solutions", "STEPSS (v4.01)")
for name, g in (("E", "Nordic and combined system"), ("E", "large system"), ("B", "Nordic and combined system")):
    rows = []
    for s in SAFEGUARDS:
        sel = [r for r in runs if r["set"] == name and group(r) == g and r["safeguard"] == s]
        cycling = [r for r in sel if r["class"] == "cycling"]
        converging = [r for r in sel if r["class"] == "converging"]
        altered = sum(not (r["status"] == "converged" and r["final_state_as_plain_loop"] == "1") for r in converging)
        solutions = f"{median(int(r['solutions']) for r in cycling):g}" if cycling[0]["solutions"] else "--"
        rows.append([s, f"{sum(map(resolved, cycling))} of {len(cycling)}", solutions, f"{altered} of {len(converging)}"])
    print(f"Set {name}, {g}")
    table(["Safeguard", "Resolved", "Median solutions", "Altered"], rows)
print("A converging case is altered if the run does not converge or converges in another discrete state than the plain loop.")
