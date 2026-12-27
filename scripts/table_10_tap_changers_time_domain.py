"""Table X: tap changer cases in the time domain at a step of 0.5 s, against the exact zero-crossing reference."""
from statistics import median
from common import reach, table, time_domain

for name in ("C", "C2"):
    runs, ref, settle, hunt = time_domain(name)
    rows = []
    for t in ("STEPSS (v4.01)", "cap", "counter", "proposed method"):
        run = lambda c: runs["0.5", t, c]
        rows.append([t, sum(run(c)["label"] != "settles" for c in settle), sum(run(c)["label"] == "hunts" for c in hunt),
                     len(reach(runs, ref, settle, "0.5", t)), f"{1e4 * median(float(run(c)['rms_voltage_deviation_pu']) for c in settle):.1f}"])
    print(f"Set {name}: {len(settle)} cases settle and {len(hunt)} hunt in the reference")
    table(["Treatment", "Did not settle", "Hunting kept", "Reference positions", "Deviation (1e-4 pu)"], rows)
