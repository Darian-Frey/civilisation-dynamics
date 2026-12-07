# Bugs

Catalogue of bugs discovered during development. Per the project workflow,
bugs are **logged here when found, not silently fixed** (see Maintenance
Rule 8). The author decides whether to fix immediately, defer, or leave
alone.

Status vocabulary: open | fixed | wontfix | deferred.
Severity vocabulary: low | medium | high.

Entries BUG-001 to BUG-004 were found during the sessions of 2026-11-30 and 2026-12-01 and logged retroactively on 2026-12-01 (D-012).

### BUG-001: Literal soft rule makes every collapse hinge on one root institution
**Status:** fixed (2026-11-30, by a new script; the old ones are kept)
**Found:** 2026-11-30, failure-rule session
**Location:** [src/cycles2.py](src/cycles2.py) line 24, `thr[i] = max(1, min(m, len(ps)))`; same in [src/cycles3.py](src/cycles3.py)
**Severity:** high (wrong results, reported before being caught)
**Description.** The threshold for an institution to fall was the smaller of m and its number of parents. The second institution ever created has one parent, so its threshold is 1, and the whole society hangs from the first institution. Total collapses under m = k were all the failure of that one root.
**Reproduction.** `python3 src/cycles2.py 2 2 20000` and trace which failure starts each total collapse.
**Notes.** Replaced by the standalone-founders rule in `src/cycles4.py` (D-005). `results/f*.txt` come from the old rule. See AV-004.

### BUG-002: Technology accumulates without limit
**Status:** fixed (2026-12-01, by a new script; the old one is kept)
**Found:** 2026-12-01, resources session
**Location:** [src/res2.py](src/res2.py), technology rule (header comment: "never retired voluntarily")
**Severity:** medium (results discarded before reporting as findings)
**Description.** Technologies were never retired and each raised the budget, so the budget rose for the whole run and collapses died out for a reason that had nothing to do with the question asked.
**Reproduction.** `python3 src/res2.py tech`; the count of technologies rises throughout.
**Notes.** Replaced in `src/res3.py` by retirable technology with a growth response (D-008). `results/e3.txt` comes from the old rule; `results/e3b.txt` from the new. See AV-011.

### BUG-003: Lag rule lets a society stay over budget indefinitely
**Status:** fixed (2026-12-07, in the engine; `lag.py` kept unchanged)
**Found:** 2026-12-01, lag session
**Location:** [src/lag.py](src/lag.py) lines 29–60, shedding at rate `sigma × (size − budget)`
**Severity:** medium (limits what C-019 can say)
**Description.** With lagged shedding, failures occur at a rate proportional to the excess over budget and nothing else constrains the society. At small sigma it sits far above its budget for the whole run, which no real society could do, and the collapses seen there are a product of the rule.
**Reproduction.** `python3 src/lag.py`; compare size ÷ budget at sigma = 0.002 with sigma = 0.5.
**Notes.** A fix would make the shortfall cost something while it lasts (drawing down stores or the resource faster). C-019 is recorded as refuted at plausible lags and could be reopened once this is fixed. See AV-011. The engine (`src/engine.py`, option `lag`) keeps this behaviour so that it agrees with `lag.py` (D-022); a fix belongs there. A first fix, drawing the deficit from the resource (engine option `deficit`, C-030), did not remove the defect: once the stock is gone the cost stops, and the lagged shedding rate alone cannot bring the society within budget (D-023). The next candidate is to shed at once whenever the deficit can no longer be paid.

**Fix (2026-12-07, D-024).** In `src/engine.py`, set `deficit` (the deficit draws the resource down) and `pay_floor` (below that stock the deficit cannot be paid and the society sheds at once). Verified after every event in debug mode and by `tests/test_engine.py::test_bug003_no_deficit_once_unpayable`, which fails without the fix. `pay_floor` is off by default so that the engine still agrees with `lag.py`; set it, with `deficit`, in any new lagged run. Tested in C-031 (refuted on its own predictions, not on the fix).

### BUG-004: Floors in the population integration pin the collapsed state
**Status:** fixed (2026-12-07, in the engine; `pop.py` kept unchanged)
**Found:** 2026-12-01, population session
**Location:** [src/pop.py](src/pop.py) lines 28–31: capacity floor 0.02, stock floor 0.01, population floor 1e-4, decline capped at 5r
**Severity:** low (conclusion checked independently; numbers in the collapsed state are not meaningful)
**Description.** The capacity floor is higher than the stock floor, so after a collapse the stock is held at its floor by the surviving population and cannot recover in the script even where the equations would allow it. The script therefore cannot by itself show whether the collapse is permanent.
**Reproduction.** `python3 src/pop.py A`; in the boom-and-bust regimes the stock sits at 0.01 after the crash.
**Notes.** Permanence was confirmed with a floor-free integration of the two equations run inline, which is not saved (IMP-002). The fix is to remove the floors and integrate with a proper ODE step. See AV-011, C-020. The engine keeps the floors as the default (`population=dict(..., floors=True)`) so that it agrees with `pop.py`; `floors=False` gives the floor-free equations with an Euler step (D-022).

**Fix (2026-12-07, D-026).** In `src/engine.py`, `population=dict(..., floors=False)` integrates the equations as they stand: an exact logistic step for the population over each waiting time, the stock stopped only at zero. Checked by `tests/test_engine.py::test_bug004_floor_free_population`, which fails with the floors on. Tested in C-033 (supported). The floors stay the default so that the engine agrees with `pop.py`; set `floors=False` in new population runs.
