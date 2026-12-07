# Testing

How the project's code and claims are checked. There are four levels:

| Level | What it checks | Command | Time |
|---|---|---|---|
| Test suite (`tests/`) | The proved results against simulation and exact formulas, the engine's invariants, and exact regeneration of stored results | `.venv/bin/python -m pytest` | about 8 seconds on all cores (`pytest-xdist`, set in `pytest.ini`) |
| Reproduction (`reproduce.py`) | Every stored output regenerated and compared byte for byte (F-011) | `.venv/bin/python reproduce.py` | about 26 minutes |
| Engine agreement (`src/engine_check.py`) | The engine against each old script family over 10 seeds (F-013) | `cd src && ../.venv/bin/python engine_check.py` | about 6 minutes |
| Multi-seed reruns (`src/multiseed.py`) | Every simulation claim against its own falsification conditions over 10 seeds (F-012) | `cd src && ../.venv/bin/python multiseed.py core structure shock cycles deplete tech culture harvest world c029` | about 12 minutes on 15 processes |

Run the suite after any change to `src/`. Run the multi-seed reruns before changing the status of a simulation claim.

## Setting up

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
```

Tests that need the PNAS data files are skipped when `data/` is absent; BUILD.md says how to get them.

## What the suite covers

| File | Tests | Claim | Tolerance and its source |
|---|---|---|---|
| `test_theorems.py` | Theorem 1: mean collapse time, 10⁵ trials | C-001 | Within the two bounds to three standard errors: C-001 (b) |
| | Corollary 1: ruin probability λμ/g | C-001 | Three standard errors |
| | Theorem 2 part 5: simulated against exact lifetime, K = 15 | C-002 | Three standard errors |
| | Theorem 2 part 3: collapse time for ρ = 2 at n̄ = 1000 | C-002 | 5%: C-002 (b) |
| | Theorem 2 part 5: growth rate of the exact lifetime in n̄ against h(ρ), ρ = 0.5 and 0.7 | C-002 | 10%: C-002 (c) |
| | Proposition 1: leaf fraction 1/(k + 1), k = 1, 2, 3 | | 0.006 absolute |
| | Proposition 2: P(S ≥ s) = 1/s, s = 2, 10, 100 | | 10% relative |
| `test_lockin.py` | Lemma 1: the root solves x = e^(ax), with tangency at a = 1/e | C-003 | Numerical |
| | Lemma 1: simulated mean lifetimes, a = 0.10, 0.25, 0.34 | C-003 | Three standard errors: C-003 (b) |
| | Theorem 5: no lock-in at a = 1/e in 6,000 trials | C-005 | Exact: C-005 (b) |
| | Corollary 2: lock-in probability at least 1 − δ/a, a = 2 | C-005 | Three standard errors |
| `test_engine.py` | Invariant 7 and the graph's bookkeeping after every event, in eight modes of the engine | | Exact |
| | Determinism, cascade rules, natural size for k = 1 | C-004 | 5% on size |
| `test_reproduction.py` | `irrev_tech.py` with an unlimited pool reproduces `results/e3b.txt` | C-017, C-025 | Exact |
| | Floor-free population peaks and stability verdicts | C-020 | Exact to two decimals |
| | Chinese-era table and founding cohort (needs data) | C-013 | Exact |
| | Subset sizes, soft-rule fit and refitted saturating curve on MOROS 321 (needs data) | C-012 | Exact to the reported digits |
| | Proposition 5 fit on MOROS 321 (needs data) | C-014 | Exact to the reported digits |

All random draws use fixed seeds, so a failure is reproducible.

## What is not covered

- **Architectural invariant 7 in the old scripts.** They do not expose their state; it is tested in the engine instead (`test_engine.py`), which replaces them for new work.
- **The simulation claims** are checked by `multiseed.py`, not by the suite: at the sizes their conditions require they take minutes.
- **The world model, cycles, culture and resource scripts** have no fast regression test. Their stored outputs are tied to verified commands in the ARCHITECTURE.md results table and can be regenerated there.
- **The proofs themselves** (AV-007). The tests check that the simulated model agrees with the stated results, not that the proofs are correct.

## Adding a test

Take the tolerance from the claim's falsification condition where there is one, and say so in the docstring. Use a fixed seed. Keep each test under about five seconds; anything longer belongs in `multiseed.py`. Tests run in parallel, so they must not depend on one another or write shared files. The suite and every stored result run on CPython (D-025).
