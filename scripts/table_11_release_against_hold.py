"""Table XI: the proposed method against a hold of the cycling tap changers, set C2 at a step of 0.5 s."""
from common import reach, sign_test, table, time_domain

runs, ref, settle, _ = time_domain("C2")
rows = []
for hold in ("hold", "hold, delays restarted"):
    for equal in (True, False):
        a = reach(runs, ref, settle, "0.5", "proposed method", equal)
        b = reach(runs, ref, settle, "0.5", hold, equal)
        rows.append([hold, "equal" if equal else "differ", len(a), len(b), len(a - b), len(b - a), f"{sign_test(len(a - b), len(b - a)):.2g}"])
table(["Hold", "Exchanged units", "Method", "Hold", "Method only", "Hold only", "p"], rows)
