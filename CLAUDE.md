# CLAUDE.md

Handoff for AI-assisted sessions. Current state, not history. Refresh at the end of every significant session.

Last refreshed: 2026-12-07.

## Project summary

A mathematical model of the rise and fall of societies: a growing dependency graph of institutions with permanent upkeep costs under a budget. The project proves what it can, simulates the rest, and tests against the recorded lifespans of pre-modern states.

## Current state

**Works**
- Theorems 1, 2, 3, 5, 6 and Propositions 1–5, 7, with proofs in `docs/WRITEUP.md`.
- Irreversible losses (RM-M4): C-026 supported, C-025 and C-027 refuted, over 10 to 20 seeds each, the first claims run to the multi-seed standard.
- `src/engine.py`: the unified single-society engine for new work (F-013, D-022), agreeing with the old scripts over 10 seeds. The standalone scripts in `src/` remain the source of every stored result (map in ARCHITECTURE.md).
- Historical analyses (fits, eras, causes, Proposition 5, subsets) in `src/lifespans.py` and siblings, sharing `src/histdata.py`; data in `data/` (BUILD.md), Python env in `.venv/`.

**Partial**
- `reproduce.py` reruns every stored result and compares it with `results/` (84 outputs, all matching, about 26 minutes). Only the cycle-chart series (`ser*`) has no known command.

**Broken or superseded**
- `src/lag.py`: lag rule lets the society sit over budget (BUG-003, fixed in the engine with `deficit` and `pay_floor`, D-024; `lag.py` kept as it was).
- `src/pop.py`: floors pin the collapsed state (BUG-004, fixed in the engine with `floors=False`, D-026; `pop.py` kept as it was).
- `src/cycles2.py`, `src/cycles3.py`, technology part of `src/res2.py`: superseded, kept on purpose (BUG-001, BUG-002).

**Does not exist**
- The study's exact subsets (RM-D1): not rebuildable from the published files (D-027); parked until the authors supply their lists.

## Active task / next milestone

**Phase 1: Consolidation** (ROADMAP.md). In order:

1. RM-H1 — done 2026-12-01: committed and pushed to the public GitHub repository, MIT for code and CC BY 4.0 for documents (D-017). D-010 is settled: the repository is the master copy (D-018).
2. IMP-002 — done 2026-12-01: era table and Proposition 5 fit reproduced; cause shapes reconstructed (1.53 and 0.95 against 1.57 and 0.91, keyword lists lost). See IMPROVEMENTS.md.
3. F-012 / RM-H2 — done 2026-12-01 (D-021): C-016 and C-018 refuted, C-007, C-008, C-015, C-021 supported, C-029 supported on seeds 11 to 30.
4. F-014 / IMP-004 — done 2026-12-01: `tests/`, 24 tests, tolerances from the falsification conditions (TESTING.md). Invariant 7 is not yet tested (needs F-013).
5. F-013 / IMP-001 — done 2026-12-01 (D-022): `src/engine.py`; use it for new single-society work. BUG-003 fixed 2026-12-07 (D-024): use `deficit` and `pay_floor` in any lagged run. BUG-004 fixed 2026-12-07 (D-026): use `floors=False` in new population runs. RM-D1 parked 2026-12-07 (D-027). Phase 1 is complete apart from waiting for the authors' lists. C-032 (k = 1 poverty trap, k = 3 resists) supported on seeds 21 to 30. The trap needs arrivals fixed whatever the society can afford: with arrivals tied to the budget it never forms (C-034, C-035, supported). C-036 (arm B, population model) supported: no trap, a lower equilibrium, and total collapse near the stability line; k = 3 protected throughout.

In parallel, on the research side, **RM-M4 (irreversible losses)** is in progress with no prediction pending: C-026 supported, C-025 and C-027 refuted (D-019, D-020). Any further RM-M4 claim needs a prediction recorded first; patterns seen in a few seeds need fresh seeds to test them (D-020).

## Architectural invariants

1. Nothing is called new without a recorded literature search (AV-008). The 1/e threshold is due to Fayolle, Krikun and Lasgouttes.
2. Every claim has falsification conditions. A prediction is written down before the run that tests it, and a failed prediction is kept as Refuted, with a DECISIONS entry.
3. Mathematical claims are about the model they were proved for. Mean-field results are not restated for the finite graph (AV-009).
4. A simulated number from fewer than 10 seeds is labelled as such wherever it appears (AV-001).
5. Superseded scripts and their results are not deleted.
6. IDs are append-only: F-, C-, D-, AV-, BUG-, IMP-, and RM- for roadmap avenues (D-013).
7. `leaves` must equal the set of living institutions with no living children after every event.

## Build & test commands

```bash
cd src
python3 checks.py            # Theorems 1 and 2, seconds
python3 lockin.py            # lock-in threshold
python3 core.py 2000 1000    # N/nu -> k*e, leaf fraction -> 1/(k*e)
```

Tests: `.venv/bin/python -m pytest` from the repository root (about 8 seconds on all cores; TESTING.md). Claim-level reruns: `src/multiseed.py`. Data files and all other commands: BUILD.md.

## Conventions

- British English. ISO 8601 dates. Plain language in anything the author will read; state results with their caveats.
- Bugs and improvements are **logged when found, not silently acted on** (BUGS.md, IMPROVEMENTS.md). The author decides.
- Decisions drafted by an AI partner go in as **Proposed** and wait for the author.
- New work on the model: add or update the claim first, then the script, then the write-up, then ROADMAP.md and CHANGELOG.md.
- `docs/WRITEUP.md` is the write-up of record and is edited directly; `ROADMAP.md` is the only roadmap (D-018). The Claude document is an archive: do not edit it or sync to it.
- Python: standard library where possible; fixed seeds; one `run(...)` function per script.
- New pure-Python runs may use PyPy (`~/miniconda3/envs/pypy/bin/pypy3`), several times faster; stored results and `reproduce.py` stay on CPython, and new results record their interpreter with `engine.interpreter()`. New code must run on Python 3.9 too (D-025).
- Commit messages: imperative summary line, with the IDs touched (for example `Add era analysis script (IMP-002, C-013)`).

## Known pitfalls

The canonical list is ATTACK_VECTORS.md. The ones that have already bitten:

- Reporting before the system has equilibrated (AV-005).
- A founder convention producing the result (AV-004, BUG-001).
- Floors and convenience rules creating behaviour (AV-011, BUG-002 to BUG-004).
- Deriving a known theorem and calling it ours (AV-008).
- The symbol ρ means the load factor in the fixed-budget theorems and the resource stock from Definition 15 on.
- Model time is in units of 1/δ, not years. Only the world model and the lifespan fits are in years.

## Out of scope

Do not do these without asking:

- Change the licence (D-017) or rename the project (D-016).
- Delete or rewrite superseded scripts or stored results.
- Change a claim's status to Supported on the strength of a single run.
- Add the data files to the repository.
- Start the interactive map (RM-T1) or any Phase 4 work.
- Edit the development documentation standard itself.
