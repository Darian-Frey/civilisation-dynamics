# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com). No version has been released.

## [Unreleased]

### Added
- 2026-12-07 — C-034 and C-035 (arrivals tied to the budget), both supported, with the `--c034` and `--c035` modes of `lagfix2.py`; engine deficit for the population model; C-036 (arm B) proposed.
- 2026-12-07 — `src/subsets_fp.py` and `results/subsets_fp.txt`: the study's subsets cannot be rebuilt from the published files (RM-D1 parked, D-027).
- 2026-12-07 — `src/popfix.py` and `results/popfix.*` for C-033; a test of the BUG-004 fix.
- 2026-12-07 — `pytest-xdist` (suite in about 8 seconds instead of 23); PyPy for new pure-Python runs, with `engine.interpreter()` to record which interpreter produced a result (D-025).
- 2026-12-07 — Engine option `pay_floor`; `src/lagfix2.py` and `results/lagfix2.*` for C-031; a test of the BUG-003 fix; C-032 proposed.
- 2026-12-06 — Roadmap avenue RM-M15, compounding technology.
- 2026-12-01 — Engine option `deficit`; `src/lagfix.py` and `results/lagfix.*` for C-030 (BUG-003 fix attempt).
- 2026-12-01 — F-013: `src/engine.py`, `src/engine_check.py`, `tests/test_engine.py` (invariant 7 now tested), `results/engine_check.txt` and `engine_check_lag30.txt` (D-022, IMP-001).
- 2026-12-01 — F-011: `reproduce.py`, rerunning and comparing all 84 stored outputs; saved output for the write-up's core, lock-in, depletion, lag, soft-culture, population, numerical-check and world-model runs (`results/checks.txt`, `core*.txt`, `lockin.txt`, `res.txt`, `lag.txt`, `culture_soft.txt`, `pop_*.txt`, `worldrun.txt`).
- 2026-12-01 — F-014: `tests/` (24 tests, about 15 seconds), `pytest.ini`, `requirements-dev.txt`, TESTING.md (IMP-004).
- 2026-12-01 — F-012: `src/multiseed.py` and `results/multiseed_*`; C-028 (Supported) and C-029 (Proposed).
- 2026-12-01 — IMP-002: `src/histdata.py`, `lifespans.py`, `eras.py`, `causes.py`, `prop5.py`, `subsets.py`, `lemma1.py`, `popfree.py`, with outputs in `results/hist_*.txt` and `results/lemma1.txt`; `requirements.txt` pinning numpy 2.5.5 and scipy 1.18.1; F-009 complete.
- 2026-12-01 — `results/irrev_c027.*`; `irrev_tech.py` records copies per kind at the onset of each crisis (`--c027`).
- 2026-12-01 — RM-M4 results: `results/irrev_tech.*` and `results/irrev_res.*` (10 seeds each); write-up section "Irreversible losses"; C-027 proposed (D-019).
- 2026-12-01 — `src/irrev_tech.py` (C-025) and `src/irrev_res.py` (C-026) for RM-M4, not yet run; how seeds are compared is written into both claims.
- 2026-12-01 — `LICENSE` (MIT, code) and `LICENSE-DOCS` (CC BY 4.0, write-up, documentation and results) (D-017, superseding D-011); `.gitignore` for `data/` and Python caches.
- 2026-12-01 — C-025 and C-026, the predictions for RM-M4 (irreversible losses), drafted as Proposed before any run.
- 2026-12-01 — MODEL.md note on the unused numbers Theorem 4, Proposition 6 and Conjectures 1 and 2.
- 2026-12-01 — Project documentation under the development documentation standard (D-012): README, CLAIMS, FEATURES, ROADMAP, DECISIONS, ARCHITECTURE, MODEL, ATTACK_VECTORS, BUGS, IMPROVEMENTS, BUILD, CLAUDE, CHANGELOG.
- 2026-12-01 — `docs/WRITEUP.md`, an export of the research write-up (D-010).
- 2026-12-01 — Roadmap avenues RM-M12 to RM-M14, RM-W5 to RM-W8, RM-T1, RM-T2.
- 2026-12-01 — F-007 population dynamics (`src/pop.py`); C-020, C-021.
- 2026-12-01 — F-006 cultural settings (`src/culture.py`, `src/culture_soft.py`); C-018.
- 2026-12-01 — F-005 resource, stores, technology, lag (`src/res.py`, `src/res2.py`, `src/res3.py`, `src/lag.py`); C-016, C-017.
- 2026-12-01 — F-008 world of competing states (`src/world.py`, `src/worldfit.py`, `src/worldrun.py`); C-015.
- 2026-11-30 — F-009 historical lifespan fitting (`src/rawfit.py`, `src/fitref.py`); C-012, C-013, C-014.
- 2026-11-30 — F-003 failure rule m (`src/cycles4.py`, `src/cycles5.py`); C-011.
- 2026-11-30 — F-002 crises and cycles (`src/cycles.py`, `src/life.py`, `src/harshgaps.py`); C-010.
- 2026-11-30 — F-004 shock experiments (`src/shock.py`); C-009.
- 2026-11-30 — F-001 and F-010 dependency-graph and mean-field simulators (`src/constrained.py`, `src/core*.py`, `src/lockin.py`); C-003 to C-008.
- 2026-11-30 — Theorems 1 and 2 and their checks (`src/checks.py`); C-001, C-002.

### Changed
- 2026-12-07 — C-036 Supported: in the population model a lagged deficit lowers the equilibrium and can tip a near-limit society into total collapse, with no trap; write-up lag section gains the overall picture.
- 2026-12-07 — C-032's poverty trap attributed to the fixed arrival rate (C-034, C-035); write-up lag paragraph updated.
- 2026-12-07 — C-032 Supported on seeds 21 to 30: under the fixed lag rule a k = 1 society overshoots into a lasting poverty trap and a k = 3 society resists; C-019 reopened for k = 1 through it (D-024).
- 2026-12-01 — C-030 Refuted: drawing a lagged deficit from the resource does not fix BUG-003, which stays open (D-023); write-up lag section updated.
- 2026-12-01 — `results/irrev_tech.json` regenerated with the per-kind copy counts added for C-027 (otherwise identical); `multiseed.py` output directory can be redirected (`RESULTS_OUT`); write-up notes the figures that cannot be regenerated exactly.
- 2026-12-01 — C-029 Supported on seeds 11 to 30 (`results/multiseed_c029.*`).
- 2026-12-01 — After the multi-seed reruns (D-021): C-016 and C-018 Refuted; C-007, C-008, C-015, C-021 Supported; write-up corrected on stores and renewal.
- 2026-12-01 — C-027 Refuted on 20 new seeds (D-020); write-up updated with the result and the near-independent destruction of copies.
- 2026-12-01 — C-026 Supported; C-025 Refuted, moved to refuted claims (D-019).
- 2026-12-01 — C-025 and C-026 revised after review: C-025 moved to a setting that has crises (ε = 0.5), with K = 20, 40, 80 and a part true by construction dropped; C-026 starts depletion from a settled society and allows for the society sitting below its budget.
- 2026-12-01 — The repository is the master copy of the write-up and roadmap; the Claude document is archived (D-018, superseding D-010). `docs/WRITEUP.md` now points to ROADMAP.md and marks the two missing charts (IMP-006).
- 2026-12-01 — Project named `civilisation-dynamics` (D-016, superseding D-014).
- 2026-12-01 — C-005 (Theorem 5) reattributed: the threshold was proved earlier by Fayolle, Krikun and Lasgouttes (AV-008).
- 2026-12-01 — C-019, C-022, C-023, C-024 recorded as Refuted (D-015).
- 2026-11-30 — Constrained-retirement multiple corrected from about 2.5 to e after equilibrated runs (AV-005).

### Fixed
- 2026-12-07 — BUG-004, in the engine: `floors=False` integrates the population equations without floors (exact logistic step); C-033 supported (D-026).
- 2026-12-07 — BUG-003, in the engine: with `deficit` and `pay_floor` a society sheds at once when its deficit can no longer be paid (D-024). C-031 refuted on its predictions; the k = 1 poverty trap restated as C-032.
- 2026-12-01 — C-012 evidence: `rawfit.py` never selected the 321 MOROS states it was cited for; `lifespans.py` now regenerates those numbers (AV-014).
- 2026-12-01 — Results index in ARCHITECTURE.md: the command behind each stored file was verified by rerunning and matching byte for byte (all except `ser*` and the world-model files). `g22.txt` and `g33.txt` turned out to come from the superseded `cycles3.py`, not `cycles4.py`; removed from the evidence for C-011 and recorded under AV-012.
- 2026-12-01 — Stray "k" in the Seshat 300–500 cell of the risk-by-age table, fixed in the Claude document and re-exported to `docs/WRITEUP.md` (the export differed from the old snapshot in that cell only).
- 2026-12-01 — RM-H1 description in ROADMAP.md brought up to date: the files are on disk in a git repository with no commits.
- 2026-12-01 — BUG-002: unbounded technology; replaced by retirable technology in `src/res3.py` (D-008).
- 2026-11-30 — BUG-001: literal soft rule; replaced by standalone founders in `src/cycles4.py` (D-005).

### Known issues
- BUG-003 (lag rule) and BUG-004 (population floors) are open.
