"""Fig. 4: number of cycling devices and of groups reported at the first cycle of the cycling cases of set B."""
from common import read, table

cycles = read("cycles_set_B.csv")
for column, bins in (("cycling_devices", (("1", 1, 1), ("2-5", 2, 5), ("6-10", 6, 10), ("11-30", 11, 30), (">30", 31, None))),
                     ("groups", (("1", 1, 1), ("2-3", 2, 3), ("4-6", 4, 6), (">=7", 7, None)))):
    values = [int(r[column]) for r in cycles]
    table([column.replace("_", " "), "cases"], [[name, sum(lo <= v and (hi is None or v <= hi) for v in values)] for name, lo, hi in bins])
