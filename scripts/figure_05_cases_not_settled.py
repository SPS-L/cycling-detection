"""Fig. 5: cases of set C2 that settle in the exact zero-crossing reference and do not settle in the run."""
from common import table, time_domain

runs, ref, settle, _ = time_domain("C2")
treatments = ("STEPSS (v4.01)", "cap", "counter", "proposed method")
table(["Time step (s)"] + list(treatments),
      [[h] + [sum(runs[h, t, c]["label"] != "settles" for c in settle) for t in treatments] for h in ("0.1", "0.2", "0.5")])
