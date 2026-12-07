# Architecture

Describes the code as it is on 2026-12-01. Reasons are in [DECISIONS.md](DECISIONS.md).

## Overview

`src/engine.py` is the single-society engine for new work (F-013, D-022): one graph with an invariant check and one event loop with options for every script family below. `src/` also holds 44 standalone Python scripts, most written during exploration. Each defines a `run(...)` function and a small `__main__` block that prints results. Scripts were copied and extended as the model grew, so the same event loop appears in several of them with small differences (IMP-001, AV-012).

```
              write-up (docs/WRITEUP.md)
                        │ definitions, theorems
        ┌───────────────┼──────────────────────────┐
   single society    world of states           data fitting
   (graph of         (grid of states,          (MOROS, Seshat)
    institutions)     foundations)
        │                 │                         │
   constrained, core*,  world.py ──► worldfit.py   rawfit.py
   shock, cycles*,        │          worldrun.py ◄─ MOROS csv
   res*, lag, culture*,   └──────────────┘         fitref.py
   pop, life, harshgaps
        │
   results/*.txt, *.json
```

## Common structure of the single-society scripts

- **State.** `alive` (list of institution ids) with `pos` (index of each id) for O(1) removal; `parents[i]` (list) and `children[i]` (set); `leaves` with `lpos`, the institutions with no living dependents.
- **Event loop.** A Gillespie loop: total rate = arrival rate + retirement rate × number of leaves (+ other clocks); draw an exponential waiting time; pick the event in proportion to its rate.
- **Arrival.** A new institution samples k parents from `alive` (fewer if fewer exist) and becomes a leaf; its parents stop being leaves.
- **Retirement.** A uniformly chosen leaf is removed; any parent left with no children becomes a leaf.
- **Crisis.** While N exceeds the budget, a uniformly chosen institution fails and takes its dependents according to the failure rule.
- **Continuous variables** (resource, population, stores) are advanced by an Euler step of the waiting time inside the same loop.

## Scripts

| Script | Model | Write-up section | Notes |
|---|---|---|---|
| `checks.py` | Ratchet and free retirement, no graph | Theorems 1 and 2; Numerical checks | No arguments |
| `constrained.py` | Constrained retirement, rule R(k) | Entrenchment and cascades | |
| `core.py` | As above, measuring size and leaf fraction | The core | `core.py NU T` |
| `core2.py` | As above, tracking the core's membership and age | The core | `core2.py NU T [mode]` |
| `core3.py` | As above, fragility under random failures | The core | `core3.py K` |
| `lockin.py` | Mean-field institution from one founder (Definition 11) | Lock-in: proofs | No arguments |
| `shock.py` | Imposed shock, cohort survival | Shock test | `shock.py K NU` |
| `cycles.py` | Budget, crises, harsh rule (Definition 12) | Collapse from within | `cycles.py K NU T` |
| `life.py` | Gaps between major collapses, from `cycles.py` | Collapse from within | Imports `cycles` |
| `harshgaps.py` | Gap lengths under the harsh rule, to JSON | Testing the failure rule | Imports `cycles` |
| `cycles2.py`, `cycles3.py` | Failure rule m, literal threshold | superseded | Kept for the record (BUG-001) |
| `cycles4.py` | Failure rule m with standalone founders (Definition 13) | Testing the failure rule | `cycles4.py K M T` |
| `cycles5.py` | As `cycles4.py`, with system size as an argument | Testing the failure rule | |
| `fitref.py` | Published saturating-hazard curves as a reference | Comparison with historical data | Used before the raw data arrived |
| `rawfit.py` | Maximum-likelihood fits to MOROS and Seshat | Comparison with historical data | `rawfit.py MOROS.csv SESHAT.csv` |
| `world.py` | World of states (Definition 14) | A world of competing states | Module; uses numpy |
| `worldfit.py` | Grid search for the world model's four parameters | A world of competing states | Imports `world`; multiprocessing |
| `worldrun.py` | Long run and cohort run at the fitted parameters | A world of competing states | `worldrun.py MOROS.csv` |
| `res.py` | Resource depletion (Definition 15) | Resources, stores and technology | No arguments; output not saved |
| `res2.py` | Stores (Definition 16) and the first technology rule | Resources, stores and technology | `res2.py store`; technology part superseded (BUG-002) |
| `res3.py` | Stores under unsustainable draw; retirable technology and growth response (Definition 17) | Resources, stores and technology | `res3.py store` or `res3.py tech` |
| `lag.py` | `res3.py` plus lagged shedding | Resources (lag) | No arguments; known defect (BUG-003) |
| `culture.py` | Cultural settings, two-of-three rule (Definition 18) | Cultural settings | `culture.py MODE BUDGET` |
| `culture_soft.py` | Cultural settings under failure rule m, with renewal | Cultural settings | `culture_soft.py M BUDGET T` |
| `pop.py` | Population and resource (Definition 19) | Population | `pop.py A`, `B` or `C`; floors (BUG-004) |
| `histdata.py` | Data loading, subsets, lifespan models and fitting for the historical analyses | | Module; numpy, scipy |
| `lifespans.py` | Model comparison, risk by age and KS against simulation on MOROS 321 and Seshat 287 | Comparison with historical data | No arguments |
| `eras.py` | Chinese states by era and the Western Zhou cohort | Two kinds of ending | No arguments |
| `causes.py` | Risk and Weibull shape by recorded cause, reconstructed keyword lists | Two kinds of ending | No arguments |
| `prop5.py` | Proposition 5 fit on three datasets | Two kinds of ending | No arguments |
| `subsets_fp.py` | RM-D1: fingerprints of the study's subsets against every selection rule and every way of adding the missing cases | Comparison with historical data | No arguments; needs the data |
| `subsets.py` | Search for the study's 324 and 291 cases; refit of the study's curve | Comparison with historical data | No arguments |
| `lemma1.py` | Lemma 1 with 150,000 founders per value | Lock-in: proofs | `lemma1.py [N]`; imports `lockin` |
| `popfree.py` | Population equations integrated without floors | Population | `popfree.py [p0]` |
| `engine.py` | The unified single-society engine (F-013): `Society`, `Config`, `simulate` | All single-society sections | Module; `check()` tests invariant 7 |
| `engine_check.py` | The engine against each old script family over 10 seeds | | `engine_check.py [--seeds N] [--only NAME]`; prints a progress bar |
| `lagfix.py` | C-030: lagged shedding with the deficit drawn from the resource, using the engine | | `lagfix.py [--out FILE]`; progress on stderr |
| `lagfix2.py` | C-031: lag with the deficit paid from the resource and instant shedding below a stock of 0.05 | | `lagfix2.py [--out FILE]`; progress on stderr |
| `popfix.py` | C-033: the population equations without floors, using the engine | | `popfix.py [--out FILE]`; progress on stderr |
| `popdeficit.py` | C-036: a lagged deficit in the population model, using the engine | | `popdeficit.py [--out FILE]`; progress on stderr |
| `multiseed.py` | F-012: every simulation claim over 10 seeds against its falsification conditions | | `multiseed.py SECTION ...` (core, structure, shock, cycles, deplete, tech, culture, harvest, world; c029 uses seeds 11 to 30); loads functions from the older scripts without running them |
| `irrev_tech.py` | `res3.py` technology with a finite pool of kinds lost for good on failure | Not yet in the write-up (C-025) | `irrev_tech.py [--K ...] [--seeds ...] [--T ...] [--out FILE]`; `--check` reproduces `results/e3b.txt`; `--c027` runs C-027 |
| `irrev_res.py` | `res.py` resource with no regrowth, depletion from a settled society | Not yet in the write-up (C-026) | `irrev_res.py [--k ...] [--seeds ...] [--out FILE]` |

Dependencies between scripts: `life.py` and `harshgaps.py` import `cycles`; `worldfit.py` and `worldrun.py` import `world`. Everything else stands alone.

## Results

`results/` holds the terminal output and JSON written by some of the runs reported in the write-up. File names are short labels from the sessions.

On 2026-12-01 every file except the `ser*` and world-model files was regenerated by rerunning the command below from `src/` (Python 3.12) and compared byte for byte with the stored file. Each one matched exactly. Seeds are fixed in the scripts, so a match identifies the command. Text files are the terminal output, redirected; JSON files are written by the script into the current directory.

| File | Contents | Command (verified) |
|---|---|---|
| `c1.txt`, `c2.txt`, `c3.txt` | Crises and major collapses at five budgets, harsh rule, k = 1, 2, 3 | `cycles.py K 300 6000` |
| `l1.txt`, `l2.txt`, `l3.txt` | Gaps between major collapses and risk by age, k = 1, 2, 3 | `life.py K 0.85 40000` |
| `s1.txt`, `s2.txt`, `s3.txt` | Shock tests, k = 1, 2, 3 | `shock.py K 1000` |
| `f21.txt`, `f22.txt`, `f31.txt`, `f32.txt`, `f33.txt` | Failure rule m, literal threshold (BUG-001), budgets 0.85 and 1.0 | `cycles2.py K M 8000` |
| `g22.txt`, `g33.txt` | Failure rule m = k, **literal threshold (BUG-001)**, budget 0.85 | `cycles3.py K M 40000 0.85` |
| `h22.txt`, `h32.txt`, `h33.txt` | Failure rule m with standalone founders, budget 0.85 | `cycles4.py K M 20000 0.85` |
| `h32b.txt` | As above, k = 3, m = 2, budget 1.0 | `cycles4.py 3 2 20000 1.0` (`cycles3.py` with the same arguments gives identical output) |
| `j22.txt`, `gaps_k2_m2_nu100.json` | Standalone founders, k = 2, m = 2, ν = 100 | `cycles5.py 2 2 150000 0.85 100` |
| `j32.txt`, `gaps_k3_m2_nu300.json` | Standalone founders, k = 3, m = 2, ν = 300 | `cycles5.py 3 2 30000 0.85` |
| `j33.txt`, `gaps_k3_m3_nu100.json` | Standalone founders, k = 3, m = 3, ν = 100 | `cycles5.py 3 3 200000 0.85 100` |
| `jh3.txt`, `gaps_harsh_k3.json` | Harsh-rule gaps, k = 3 | `harshgaps.py 3` |
| `e2.txt` | Stores, sustainable draw | `res2.py store` |
| `e2b.txt` | Stores, unsustainable draw | `res3.py store` |
| `e3.txt` | Technology, first rule (BUG-002) | `res2.py tech` (any argument other than `store`) |
| `e3b.txt` | Technology, retirable | `res3.py tech` (any argument other than `store`) |
| `cu1.txt` | Cultural settings, one at a time | `culture.py one 0.8` |
| `cu2.txt` | Cultural settings, factorial | `culture.py fact 0.8` (any argument other than `one`) |
| `irrev_tech.txt`, `irrev_tech.json` | C-025, 10 seeds, K = 20, 40, 80 and baseline | `irrev_tech.py --procs 8 --out ../results/irrev_tech.json` (text is stdout) |
| `hist_lifespans.txt`, `hist_eras.txt`, `hist_causes.txt`, `hist_prop5.txt`, `hist_subsets.txt`, `hist_popfree.txt` | Historical analyses and the floor-free population integration (IMP-002) | `lifespans.py`, `eras.py`, `causes.py`, `prop5.py`, `subsets.py`, `popfree.py`, each with no arguments, stdout |
| `lemma1.txt` | Lemma 1 large-sample check | `lemma1.py` |
| `subsets_fp.txt` | RM-D1 fingerprint search (D-027) | `subsets_fp.py` (needs the data) |
| `engine_check.txt` | Engine against the old scripts, 10 seeds per setting | `engine_check.py` (about 6 minutes) |
| `lagfix.txt`, `lagfix.json` | C-030 over 10 seeds, with the deficit sensitivity check | `lagfix.py --out ../results/lagfix.txt` (about 10 minutes) |
| `lagfix2.txt`, `lagfix2.json` | C-031 over seeds 11 to 20 | `lagfix2.py --out ../results/lagfix2.txt` (about 6 minutes) |
| `c034.txt`, `c034.json`, `c035.txt`, `c035.json` | C-034 (seeds 31 to 40) and C-035 (seeds 41 to 50): arrivals tied to the budget | `lagfix2.py --c034 --out ../results/c034.txt`, `lagfix2.py --c035 --out ../results/c035.txt` (about 2 minutes each) |
| `popdeficit.txt`, `popdeficit.json` | C-036 over seeds 51 to 60 | `popdeficit.py --out ../results/popdeficit.txt` (about 8 minutes) |
| `popfix.txt`, `popfix.json` | C-033 over seeds 1 to 10 | `popfix.py --out ../results/popfix.txt` (about 3 minutes) |
| `c032.txt`, `c032.json` | C-032 over seeds 21 to 30 | `lagfix2.py --c032 --out ../results/c032.txt` (about 2 minutes) |
| `engine_check_lag30.txt` | Lagged-shedding setting over 30 seeds (follow-up of a narrow difference at 10, D-022) | `engine_check.py --only lag --seeds 30 --out engine_check_lag30.txt` |
| `multiseed_<section>.txt`, `.json` | F-012, one pair per section | `../.venv/bin/python multiseed.py cycles structure harvest tech deplete shock culture core world` (about 12 minutes on 15 processes) |
| `irrev_c027.txt`, `irrev_c027.json` | C-027, 20 seeds (11 to 30), K = 10 to 160 | `irrev_tech.py --c027 --procs 12 --out ../results/irrev_c027.json` (text is stdout) |
| `irrev_res.txt`, `irrev_res.json` | C-026, 10 seeds, k = 1 and 3 | `irrev_res.py --procs 8 --out ../results/irrev_res.json` (text is stdout) |

Added for F-011 (2026-12-01): output of runs reported in the write-up that had not been saved. Each was regenerated with the command below and checked against the write-up's numbers, which it matched.

| File | Contents | Command |
|---|---|---|
| `checks.txt` | Numerical checks of Theorems 1 and 2, Corollary 1, Propositions 1 and 2, cascade heuristic | `checks.py` |
| `core.txt` | Theorem 3 simulation table (ν = 2000, k = 1, 2, 3) | `core.py 2000 1000` |
| `core3_1.txt`, `core3_2.txt`, `core3_3.txt` | Founders alive by time, three system sizes | `core3.py K` |
| `core2.txt`, `core2_over.txt` | Surviving share, dependence on old institutions; start at twice the natural size | `core2.py 1000 1200`, `core2.py 1000 1200 over` |
| `lockin.txt` | Lock-in table of the isolated process | `lockin.py` |
| `res.txt` | Depletion table | `res.py` |
| `lag.txt` | Lag table | `lag.py` |
| `culture_soft.txt` | Cultural settings under the soft rule | `culture_soft.py 3 0.8 30000` |
| `pop_A.txt`, `pop_B.txt`, `pop_C.txt` | Population runs; harvest failures at 30% | `pop.py A`, `B`, `C` |
| `worldrun.txt`, `worldseries.json` | World model long run, structure, Zhou test | `worldrun.py ../data/pnas.2218834120.sd02.csv` (needs the data) |
| `worldfit.json` | World model grid search | `worldfit.py` (about 25 seconds) |

`reproduce.py` at the repository root reruns every file listed in this section and compares it with the stored copy (F-011). On 2026-12-01 all 84 outputs matched.

Not reproducible: `ser.txt`, `ser1.json`, `ser3.json` (the cycle chart's data), written by a direct call of `cycles.run(..., series=...)` that was not recorded. Also unsaved: the 50% and 70% rows of the write-up's harvest table, from a modified `pop.py` run; the multi-seed harvest results cover those sizes.

The g files were earlier attributed to `cycles4.py`/`cycles5.py`; the rerun showed they come from the superseded `cycles3.py` (AV-012). 

## Invariants

1. **Seeds are fixed in the scripts.** A rerun of the same command gives the same numbers.
2. **The parent of a living institution is living** under constrained retirement and the harsh rule. Under failure rule m an institution can outlive supports; `lost[i]` counts them.
3. **`leaves` is exactly the set of living institutions with no living children.** Every arrival, retirement and cascade must maintain it.
4. **Superseded scripts are not deleted.** `cycles2.py`, `cycles3.py` and `res2.py` remain so that earlier results can be traced.

## Not in the repository

- The MOROS and Seshat data files (BUILD.md).
- The keyword lists behind the original cause split; `src/causes.py` uses reconstructed lists (IMP-002).
