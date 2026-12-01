> **Status:** Active
> **Provenance:** Shane Hartley (direction, questions, adjudication); Claude (derivations, simulation code, analysis, documentation — initial sessions 2026-11-30 to 2026-12-01)
> **Last reviewed:** 2026-12-01
> **Why this status:** Early research. Theorems, simulators and a first comparison with historical data exist; the code is unconsolidated scratch scripts and most simulation figures rest on single runs. Next step is consolidation (ROADMAP Phase 1).

# Civilisation Dynamics

A mathematical model of the rise, growth and fall of societies. A society is a growing graph of institutions that depend on one another, each with a permanent upkeep cost, held against a budget. Institutions that others depend on cannot be retired, so the society ratchets upward. The project proves what follows from that, simulates the cases it cannot prove, and tests the results against the recorded lifespans of pre-modern states.

It is for anyone who wants collapse treated as mathematics with stated assumptions and falsifiable claims. What is distinctive is the dependency structure: a permanent, load-bearing core of old institutions emerges from the model without being put in.

## Quick start

```bash
python3 -m pip install numpy scipy      # needed by the fitting scripts only
cd src
python3 checks.py                       # Monte Carlo checks of Theorems 1 and 2
python3 core.py 2000 1000               # constrained retirement: N/nu -> k*e, leaf fraction -> 1/(k*e)
python3 lockin.py                       # lock-in threshold at a/delta = 1/e
```

Each script prints its results to the terminal. Outputs of the runs reported in the write-up are in `results/`.

## Build requirements

Python 3.10 or later. `numpy` and `scipy` for the fitting scripts. No build step. See [BUILD.md](BUILD.md) for the data files and run times.

## Project structure

```
civilisation-dynamics/
├── src/        simulation and analysis scripts (see ARCHITECTURE.md for the map)
├── results/    text and JSON output of the reported runs
├── tests/      test suite (TESTING.md)
├── docs/       WRITEUP.md, a snapshot of the research write-up (definitions, proofs, results)
└── *.md        project documentation
```

`docs/WRITEUP.md` is the write-up of record (D-018). It began as an export of a Claude document, which is now archived.

## Documentation

- [Write-up](docs/WRITEUP.md) — definitions, proofs and results in full
- [Claims](CLAIMS.md) — what the research asserts, with falsification conditions
- [Features](FEATURES.md) — what the code does
- [Model specification](MODEL.md) — definitions, equations and parameters
- [Architecture](ARCHITECTURE.md) — the scripts and how they relate
- [Decisions](DECISIONS.md)
- [Attack vectors](ATTACK_VECTORS.md) — how the results could be wrong
- [Roadmap](ROADMAP.md)
- [Bugs](BUGS.md) and [Improvements](IMPROVEMENTS.md)
- [Build instructions](BUILD.md) and [testing](TESTING.md)
- [Changelog](CHANGELOG.md)
- [CLAUDE.md](CLAUDE.md) — handoff for AI-assisted sessions

## Licence

The source code in `src/` is under the [MIT License](LICENSE). The write-up, documentation and results are under [CC BY 4.0](LICENSE-DOCS). The historical datasets are not included and are covered by neither (D-017).
