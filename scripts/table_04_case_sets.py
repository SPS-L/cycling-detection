"""Table IV: number of converging, cycling and excluded cases of each set with the plain loop."""
from collections import Counter
from common import read, table

n = Counter()
for r in read("case_sets.csv"):
    where = "large system" if r["network"] == "large" else "Nordic and combined system" if r["set"] in "BE" else r["network"]
    n[r["set"], where + (", " + r["draw"] if r["draw"] else ""), r["class"]] += 1
keys = sorted({k[:2] for k in n})
table(["Set", "Network", "Cases", "Converging", "Cycling", "Excluded"],
      [[s, w, sum(n[s, w, c] for c in ("converging", "cycling", "excluded")), n[s, w, "converging"], n[s, w, "cycling"], n[s, w, "excluded"]] for s, w in keys])
print("Set A: the converging cases are the counterparts of the cycling cases. Set C: the 200 cases in the power flow.")
