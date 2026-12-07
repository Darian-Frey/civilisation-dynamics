# Improvements

Catalogue of code-quality improvements, refactors, and architectural
changes proposed during development. Per the project workflow,
improvements are **logged here when noticed, not silently applied**
(see Maintenance Rule 8). The author decides whether to apply, defer,
or decline.

This is the dual of BUGS.md: bugs are things that are broken,
improvements are things that work but could be better.

Status vocabulary: suggested | applied | declined | deferred.
Effort vocabulary: trivial | small | medium | large.

### IMP-001: One simulation engine in place of the script families
**Status:** applied (2026-12-01)
**Found:** 2026-12-01, when packaging the scripts
**Location:** `src/cycles*.py`, `src/res*.py`, `src/lag.py`, `src/culture*.py`, `src/pop.py`
**Effort:** medium
**Description.** The same Gillespie loop and graph bookkeeping are copied across about a dozen scripts with small differences. A fix in one does not reach the others, and it is hard to say which variant produced a number (AV-012).
**Proposal.** A single module with the graph state, the event loop and pluggable options (failure rule, resource, stores, technology, culture, population). Thin scripts per experiment. Accept only when it reproduces the stored results.
**Trade-offs.** Exact reproduction of old output will fail wherever the order of random draws changes, so "reproduces" has to mean statistical agreement, which needs F-012 first. The scratch scripts are easy to read one at a time; a general engine with many switches is harder to follow and easier to misconfigure. It is also time not spent on new results.
**Notes.** F-013, D-022. Applied 2026-12-01 as `src/engine.py`, judged by statistical agreement (`src/engine_check.py`, `results/engine_check.txt`). The old scripts are kept as the source of the stored results.

### IMP-002: Save the inline analyses as scripts
**Status:** applied (2026-12-01)
**Found:** 2026-12-01
**Location:** cross-cutting; new files in `src/`
**Effort:** small
**Description.** Six analyses were run inline and are not in the repository: Chinese states by era; risk by recorded cause with the keyword lists; the Proposition 5 fit; the search for the study's subsets; the large-sample check of Lemma 1; the floor-free population integration. Claims C-013, C-014 and C-020 rest on them.
**Proposal.** Rewrite each as a script taking the data paths as arguments, and store its output in `results/`.
**Trade-offs.** The rewrites will not be the code that produced the published numbers, so small differences are possible and each must be reconciled or explained. The keyword lists have to be reconstructed from the write-up's description.
**Notes.** Blocks F-011. Offered to the author on 2026-12-01; not yet requested. See AV-014.

### IMP-003: Command-line arguments, seeds and a run manifest
**Status:** applied in part (2026-12-01)
**Found:** 2026-12-01
**Location:** all of `src/`; `results/`
**Effort:** small
**Description.** Arguments are positional and differ between scripts; seeds are fixed inside the code; nothing records which command made which results file.
**Proposal.** `argparse` in each script with a `--seed` option; a `results/MANIFEST.md` (or a `make` target per file) listing the command for every output.
**Trade-offs.** Changing how seeds are set changes the numbers unless the defaults are kept exactly. Touching every script before IMP-001 means doing some of the work twice.
**Notes.** Supports F-011 and F-012. As of 2026-12-01 the commands for all stored results except `ser*` and the world-model files are recovered and verified in the ARCHITECTURE.md results table, which can seed the manifest. Most reruns take 1 to 4 minutes; the culture factorial and the `j*` runs take longer. The manifest part is applied: `reproduce.py` lists the command behind every stored output and checks it. Positional arguments and seeds fixed in code remain, except in the newer scripts.

### IMP-004: Turn the numerical checks into tests
**Status:** applied (2026-12-01)
**Found:** 2026-12-01
**Location:** `src/checks.py`, `src/lockin.py`, `src/core.py`
**Effort:** small
**Description.** The checks of Theorems 1 and 2, Lemma 1, the lock-in threshold and the natural size print numbers for a person to compare by eye.
**Proposal.** A `tests/` directory under `pytest`, each check with a tolerance from the falsification conditions in CLAIMS.md. Add TESTING.md when it exists.
**Trade-offs.** Stochastic tests either run long or fail now and then; tolerances wide enough never to flake may be too wide to catch a real error. The full set could take minutes.
**Notes.** F-014. Do before IMP-001.

### IMP-005: A faster engine
**Status:** deferred (until Phase 4 needs it)
**Found:** 2026-12-01
**Location:** cross-cutting
**Effort:** large
**Description.** Pure Python limits runs to a few thousand institutions and makes multi-seed runs slow. The interactive map (RM-T1) will need many societies at once.
**Proposal.** Port the engine to C++ or Rust with Python bindings, or vectorise with numpy where the structure allows.
**Trade-offs.** A second implementation to keep in agreement with the first. Dynamic graph updates do not vectorise well, so the numpy route may gain little. Premature while the model is still changing every session.
**Notes.** Depends on IMP-001. Partly met on 2026-12-07 by running new pure-Python work under PyPy, about 2 to 7 times faster (D-025).

### IMP-006: Rebuild the two charts lost in the export of the write-up
**Status:** suggested
**Found:** 2026-12-01, when making the repository the master copy (D-018)
**Location:** `docs/WRITEUP.md` (Collapse from within; A world of competing states)
**Effort:** small
**Description.** The write-up's two embedded charts, the collapse cycle and the world-model time series, were live widgets in the Claude document and became text placeholders in the export.
**Proposal.** A script that draws each chart from `results/ser3.json` and the world-model series as an SVG in `docs/figures/`, embedded in the write-up.
**Trade-offs.** Adds a plotting dependency (matplotlib) or hand-written SVG. The world chart's source file has not been verified against its command.
**Notes.** Until then the write-up carries a note in place of each chart.
