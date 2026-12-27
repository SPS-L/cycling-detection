"""Table V: paired comparisons with the two-sided exact sign test."""
from common import group, reach, read, resolved, sign_test, table, time_domain

rows = []


def add(name, cases, first, second, threshold):
    a, b = len(first - second), len(second - first)
    rows.append([name, cases, a, b, f"{sign_test(a, b):.2g}", threshold])


lock = read("locking_test_set_B.csv")
key = lambda r: (r["network"], r["case"])
reported = {key(r) for r in lock if r["reported_devices_locked"] == "no cycle"}
random_devices = {key(r) for r in lock if int(r["random_draws_without_cycle_of_5"]) >= 3}
counter = {key(r) for r in lock if r["counter_devices_locked"] == "no cycle"}
add("Locking, set B: reported / random devices", len(lock), reported, random_devices, 0.025)
add("Locking, set B: reported / counter devices", len(lock), reported, counter, 0.0125)

runs = [r for r in read("random_power_flow_runs.csv") if r["set"] == "E" and r["class"] == "cycling"]
for other, threshold in (("cap of 20 solutions", 0.0125), ("one at a time", "--"), ("STEPSS (v4.01)", 0.025)):
    for g in ("Nordic and combined system", "large system"):
        done = lambda s: {key(r) for r in runs if group(r) == g and r["safeguard"] == s and resolved(r)}
        cases = len({key(r) for r in runs if group(r) == g})
        add(f"Resolved, set E, {g}: method / {other}", cases, done("proposed method"), done(other), threshold)

td, ref, settle, _ = time_domain("C2")
for other in ("STEPSS (v4.01)", "counter", "cap", "hold", "hold, delays restarted"):
    add(f"Reference positions at 0.5 s, set C2: method / {other}", len(settle),
        reach(td, ref, settle, "0.5", "proposed method"), reach(td, ref, settle, "0.5", other), 0.025)
table(["Comparison", "Cases", "First only", "Second only", "p", "Threshold"], rows)
print("Random devices: the cycle counts as prevented if it is prevented in at least three of the five draws.")
