# Features

What the code does. What the research asserts is in [CLAIMS.md](CLAIMS.md).

## Target users

The author and AI development partners, running and extending the simulations behind the claims. Later, anyone wishing to reproduce the results.

## Out of scope

- Prediction of any real society's future.
- A graphical interface, until Phase 4 of the roadmap.
- Performance beyond what a laptop needs to finish a reported run in minutes.

## Features

### F-001 Single-society dependency-graph simulator
**Priority:** Must
**Acceptance:**
- Institutions arrive at rate ν, each choosing k living parents uniformly; only institutions with no living dependents are retired, at rate δ.
- With k = 1, ν = 2000, δ = 1, the time-averaged N/ν is within 1% of e and the leaf fraction within 0.005 of 1/e.
**Status:** Complete (Phase 0)
**Notes:** `src/constrained.py`, `src/core.py`, `src/core2.py`, `src/core3.py`. Tests C-004, C-007, C-008.

### F-002 Budget-triggered crises with cascading failure
**Priority:** Must
**Acceptance:**
- Whenever N exceeds the budget, institutions fail at random, each taking all its dependents, until N is within budget.
- Each crisis is recorded with its time and fractional loss; a loss of 50% or more counts as a major collapse.
**Status:** Complete (Phase 0)
**Notes:** `src/cycles.py`, `src/life.py`. Definition 12 in MODEL.md.

### F-003 Tunable failure rule with standalone founders
**Priority:** Must
**Acceptance:**
- An institution falls after losing m supports, counted over its life, for any m from 1 to k.
- An institution created with fewer than m supports cannot fall by cascade.
- The share of institutions one loss from falling is reported by age since the last major collapse.
**Status:** Complete (Phase 0)
**Notes:** `src/cycles4.py`, `src/cycles5.py`. `cycles2.py` and `cycles3.py` are the earlier literal rule (see BUG-001, D-005).

### F-004 Imposed-shock experiments
**Priority:** Should
**Acceptance:**
- A shock removes at least a chosen share of the society by random failures with cascade.
- Survival of the founding, equilibrium, recovery and late cohorts is reported at a fixed age.
**Status:** Complete (Phase 0)
**Notes:** `src/shock.py`.

### F-005 Resource, stores, technology and growth response
**Priority:** Should
**Acceptance:**
- A logistic resource stock scales the budget and is drawn down in proportion to size.
- A capped store absorbs shortfalls before any crisis.
- Technologies are institutions that raise the budget; the arrival rate responds to the budget with exponent ε.
- A lagged shedding rule can replace instant shedding.
**Status:** Complete (Phase 0)
**Notes:** `src/res.py` (depletion), `src/res2.py` (stores), `src/res3.py` (technology), `src/lag.py`. The technology rule in `res2.py` is superseded (BUG-002). The lag rule has a known defect (BUG-003). Irreversible losses (RM-M4): `src/irrev_tech.py`, `src/irrev_res.py`.

### F-006 Cultural settings
**Priority:** Should
**Acceptance:**
- Retirement rate, adoption share, growth response, repair rate and renewal share can each be varied alone or in a factorial design.
- Output is major collapses per 1,000 time units, averaged over seeds.
**Status:** Complete (Phase 0)
**Notes:** `src/culture.py` (two-of-three rule), `src/culture_soft.py` (soft rule, adds renewal).

### F-007 Population dynamics
**Priority:** Should
**Acceptance:**
- Population and resource follow the equations of Definition 19; arrivals and budget scale with population.
- Random harvest failures of a chosen size and frequency can be applied.
**Status:** Complete (Phase 0)
**Notes:** `src/pop.py`. Floors in the integration cause BUG-004.

### F-008 Many-states world model
**Priority:** Should
**Acceptance:**
- States on a wrapping grid lose foundations, collapse, fragment and conquer weaker neighbours per Definition 14.
- Every ending is recorded with age, cause, size and time.
- A cohort of states founded together can be tracked, with conquest optionally suppressed for an initial period.
**Status:** Complete (Phase 0)
**Notes:** `src/world.py`, `src/worldfit.py`, `src/worldrun.py`.

### F-009 Historical lifespan fitting
**Priority:** Must
**Acceptance:**
- Maximum-likelihood fits with right-censoring of the lifespan laws in MODEL.md to the MOROS and Seshat lifespans, reporting AIC.
- Risk by age band, and comparison of simulated with observed lifespans.
- Risk by era for the Chinese states, risk by recorded cause, and the Proposition 5 fit.
**Status:** Complete (Phase 1)
**Notes:** `src/lifespans.py` (MOROS 321 and Seshat 287), `src/eras.py`, `src/causes.py`, `src/prop5.py`, `src/subsets.py`, sharing `src/histdata.py`. `src/rawfit.py` (all 468 MOROS states and Seshat) is kept unchanged. The cause keyword lists are reconstructions (IMP-002).

### F-010 Isolated-founder simulator
**Priority:** Should
**Acceptance:**
- Simulates the mean-field process of Definition 11 from one founder and reports the share never retired.
- No lock-in is observed at a/δ ≤ 1/e in 6,000 trials.
**Status:** Complete (Phase 0)
**Notes:** `src/lockin.py`. Tests C-003, C-005.

### F-011 Full reproducibility
**Priority:** Must
**Acceptance:**
- Every number in the write-up and in CLAIMS.md is regenerated by a saved script with a documented command.
- A single command reruns everything and compares against stored results.
**Status:** Complete (Phase 1)
**Notes:** `reproduce.py` reruns all 84 stored outputs and compares them byte for byte; all matched on 2026-12-01 (about 26 minutes). Exceptions, recorded in ARCHITECTURE.md: the cycle-chart series (`ser*`), whose command was not recorded, the 50% and 70% rows of the write-up's harvest table, and the Lemma 1 large-sample figures, whose seeds were lost (reproduced within sampling error by `lemma1.py`).

### F-012 Multi-seed runs with confidence intervals
**Priority:** Must
**Acceptance:**
- Every simulated figure cited in CLAIMS.md is reported as a mean with an interval over at least 10 seeds.
**Status:** Complete (Phase 1)
**Notes:** Detection for AV-001. Roadmap avenue RM-H2. `src/multiseed.py`, 10 seeds per claim; results in `results/multiseed_*`; outcomes in D-021.

### F-013 Unified simulation engine
**Priority:** Should
**Acceptance:**
- One engine with options replaces the families `cycles*.py`, `res*.py`, `culture*.py` and `pop.py`, and reproduces their stored results.
**Status:** Complete (Phase 1)
**Notes:** IMP-001, D-022. `src/engine.py`; agreement with the old scripts over 10 seeds in `results/engine_check.txt`; invariant 7 tested in `tests/test_engine.py`. The acceptance criterion became statistical agreement rather than reproduction of the stored files (D-022).

### F-014 Automated tests
**Priority:** Should
**Acceptance:**
- The checks of Theorems 1 and 2, Lemma 1 and the lock-in threshold run as tests with pass or fail tolerances.
**Status:** Complete (Phase 1)
**Notes:** `tests/`, run with `pytest` (TESTING.md): Theorems 1, 2 and 5, Corollaries 1 and 2, Lemma 1, Propositions 1 and 2, and exact regeneration of stored results. Invariant 7 is not covered (needs F-013).

## Candidate features (uncommitted)

- Interactive map of populations and societies with sliders for every setting (RM-T1).
- Ensemble forecasting: many runs giving probabilities of breakdown and recovery (RM-T2).
- A faster engine in a compiled language (IMP-005).
