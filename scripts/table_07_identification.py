"""Table VII: reported devices against the modified devices in the constructed cases of set A."""
from common import read, table

parse = lambda text: [frozenset(g.split()) for g in text.split("; ") if g]
cases = [(r["network"], parse(r["modified_groups"]), parse(r["reported_groups_first_cycle"])) for r in read("identification_set_A.csv")]
rows = []
for name in ("Nordic", "large", "all"):
    sel = [c for c in cases if name in (c[0], "all")]
    modified = [set().union(*m) for _, m, _ in sel]
    found = [set().union(*f) if f else set() for _, _, f in sel]
    hit = sum(len(m & f) for m, f in zip(modified, found))
    exact = sum(set(m) == set(f) for _, m, f in sel)
    rows.append([name, len(sel), f"{hit}/{sum(map(len, found))}", f"{hit}/{sum(map(len, modified))}", f"{exact}/{len(sel)}"])
table(["Network", "Cases", "Precision", "Recall", "Groups exact"], rows)
