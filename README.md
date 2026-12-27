# Detection, identification and breaking of discrete-variable cycling: data of the tables and figures

This repository holds the per-case data behind the tables and figures of the paper "Detection, identification and breaking of discrete-variable cycling in power system computations" (Sustainable Power Systems Lab, Cyprus University of Technology), and one script per table or figure that recounts its numbers from these data. No simulation is needed.

## Use

Python 3 is needed, with the standard library only. Run a script from any folder, for instance:

```
python3 scripts/table_08_random_power_flow.py
```

| Item of the paper | Script | Data |
|---|---|---|
| Table III, two-capacitor example | `scripts/table_03_two_capacitor_example.py` | `data/two_capacitor_example.csv` |
| Table IV, case sets | `scripts/table_04_case_sets.py` | `data/case_sets.csv` |
| Table V, paired comparisons | `scripts/table_05_paired_comparisons.py` | `data/locking_test_set_B.csv`, `data/random_power_flow_runs.csv`, `data/tap_changer_time_domain_runs.csv` |
| Table VI, detection algorithms | `scripts/table_06_detection.py` | `data/cycles_set_B.csv` |
| Fig. 4, cycling devices and groups | `scripts/figure_04_cycling_devices_and_groups.py` | `data/cycles_set_B.csv` |
| Table VII, identification in set A | `scripts/table_07_identification.py` | `data/identification_set_A.csv` |
| Table VIII, random power flow cases | `scripts/table_08_random_power_flow.py` | `data/random_power_flow_runs.csv` |
| Table IX, held cases of set E | `scripts/table_09_held_cases.py` | `data/random_power_flow_runs.csv` |
| Table X, tap changer cases in the time domain | `scripts/table_10_tap_changers_time_domain.py` | `data/tap_changer_time_domain_runs.csv` |
| Fig. 5, cases that did not settle | `scripts/figure_05_cases_not_settled.py` | `data/tap_changer_time_domain_runs.csv` |
| Table XI, release against a hold | `scripts/table_11_release_against_hold.py` | `data/tap_changer_time_domain_runs.csv` |

Tables I and II rest on the documentation of the programs and on the literature. Figs. 1 to 3 are drawings; the voltages of Fig. 3 are in `data/two_capacitor_example.csv`.

## Data files

All files are comma-separated text with a header line. The sets A to E, the safeguards and the treatments carry the names of the paper. "Plain loop" is the update loop without a safeguard; "STEPSS (v4.01)" is the program as distributed.

**`case_sets.csv`**: one line per power flow case of sets A, B, C and E.

| Column | Meaning |
|---|---|
| `set`, `draw` | set of the paper; for the large system in set B, the first draw of 100 cases or the second of 400 |
| `network` | `Nordic`, `Nordic without switched shunts`, `combined` (Nordic system with 22 distribution networks) or `large` (3809 buses) |
| `case` | number or name of the case within its set and network; in set A the names ending in `-wide` are the converging counterparts |
| `class` | outcome of the plain loop: `converging`, `cycling` (a discrete state is repeated) or `excluded` |

**`random_power_flow_runs.csv`**: one line per case and safeguard, sets B and E.

| Column | Meaning |
|---|---|
| `set`, `network`, `case`, `class` | as above; set B here is the 800 cases on the Nordic and the combined system |
| `safeguard` | `plain loop`, `proposed method`, `one at a time`, `counter, three reversals`, `counter, five changes`, `cap of 20 solutions`, `STEPSS (v4.01)` |
| `status` | `converged`, `held` (devices held by the safeguard), `limit of solutions` or `no solution` |
| `solutions` | number of solutions of the network equations with the discrete state frozen; empty for STEPSS (v4.01), which does not solve the network in this way |
| `violated_devices`, `violation_sum`, `violation_max` | device rules violated in the final state: number of devices, sum and largest violation in scaling widths |
| `final_state_as_plain_loop` | converging cases only: 1 if the final discrete state equals that of the plain loop |

A cycling case is resolved if the run converges and no device rule is violated. A converging case is altered if the run does not converge or converges in another discrete state than the plain loop.

**`cycles_set_B.csv`**: one line per cycling case of set B (Nordic and combined system), for the first cycle of the plain loop: prefix length `mu`, cycle length `lambda`, number of `cycling_devices`, and number of reported `groups`.

**`locking_test_set_B.csv`**: one line per cycling case of set B. The plain loop is repeated with a set of devices locked at their starting positions.

| Column | Meaning |
|---|---|
| `reported_devices` | number of devices reported by the proposed method |
| `reported_devices_locked` | outcome with these devices locked: `no cycle`, `cycle` or `no solution` |
| `random_draws_without_cycle_of_5` | number of five random draws of as many other devices for which no cycle occurs |
| `counter_devices`, `counter_devices_locked` | number of devices frozen by the counter with three reversals, and the outcome with these devices locked |

**`identification_set_A.csv`**: one line per cycling case of set A. `modified_groups` are the devices whose controls were modified to make the case, and `reported_groups_first_cycle` the devices reported at the first cycle; devices of one group are separated by spaces and groups by semicolons. Device names are those of the network data (`LTC` tap changer, `SHUNT` switched shunt, `GEN` generator at a reactive power limit).

**`tap_changer_time_domain_runs.csv`**: one line per case, time step and treatment, sets C and C2.

| Column | Meaning |
|---|---|
| `set`, `case` | set C or C2 and number of the case |
| `step_s` | time step; 0.001 for the exact zero-crossing reference |
| `treatment` | `exact zero-crossing reference`, `STEPSS (v4.01)`, `cap`, `counter`, `proposed method`, `hold`, `hold, delays restarted` |
| `label` | `settles`, `hunts` or `neither`, read from the tap changes at the end of the run |
| `rms_voltage_deviation_pu` | root mean square of the voltage difference to the reference |
| `final_positions` | final position of every tap changer |
| `parallel_units` | groups of identical tap changers between the same two buses; the comparison of positions either counts exchanged units of such a group as equal or as different |

**`two_capacitor_example.csv`**: one line per solution of the example of Section V, for the two ratings of the capacitors, with the plain loop (first two solutions of 1000) and with the proposed method: states of the two capacitors, bus voltage and violation of each relay in scaling widths.

## Programs and test systems

The runs were made with STEPSS (v4.01), in its power flow and its time-domain dynamic simulation. The data of the test systems are in their own repositories:

| System | Repository |
|---|---|
| Nordic test system | [SPS-L/stepss-IEEE-Nordic-Test-system](https://github.com/SPS-L/stepss-IEEE-Nordic-Test-system) |
| Distribution networks of the combined system | [SPS-L/TDNetGen](https://github.com/SPS-L/TDNetGen) |
| Large system (model of the Continental European system, 3809 buses) | [SPS-L/stepss-WAMCES](https://github.com/SPS-L/stepss-WAMCES) |

## Licence

MIT License, see `LICENSE`. Copyright (c) 2026 Petros Aristidou, Sustainable Power Systems Lab, Cyprus University of Technology. The test systems have their own terms.

## Citation

Cite the paper. The reference is added when the paper is accepted.
