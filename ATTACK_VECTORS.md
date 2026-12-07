# Attack Vectors

Project-specific failure modes the project must be resilient against.
Grouped by category. Each vector lists detection method and severity.
Severity: Critical (must hold) | Major (regression on release blocks) | Minor (track only).

Most detection here is not yet implemented. That is stated on each entry and is the main work of ROADMAP Phase 1.

## Statistical validity

### AV-001 A single run reported as a result
**Severity:** Critical
**Description.** Most simulated tables come from one run, or two, per setting. A difference between settings may be no larger than the difference between seeds. One comparison in the write-up already shows run-to-run variation of about 40% in the mean gap between collapses.
**Detection.** Implemented 2026-12-01: `src/multiseed.py` reruns every simulation claim over 10 seeds against its falsification conditions (F-012). New simulation claims must be run to the same standard before they are marked Supported.
**Related decisions.** D-012.
**Related claims.** C-008, C-016, C-017, C-018, C-021.
**History.** Fired twice when the reruns were made, 2026-12-01: C-016 and C-018 each made a statement stronger than their single runs supported (D-021). Also C-027 (D-020).

### AV-002 A good fit mistaken for evidence of the mechanism
**Severity:** Critical
**Description.** A lifespan law can fit for reasons other than ours. With equal rates and k = 2 the soft-rule law is identical to the recording-bias model of Wand (2024). The world model has four parameters chosen against eight numbers from the same states it is then compared with, and k from 3 to 6 fits about as well.
**Detection.** Not implemented (would require a held-out test: fit on a random half, compare on the other; and a prediction that separates our mechanism from recording bias). Manual: every Empirical claim must name the rival explanations in its evidence.
**Related decisions.** D-005, D-007.
**Related claims.** C-012, C-014, C-015.

### AV-010 Rankings that depend on arbitrary ranges
**Severity:** Major
**Description.** "Retirement matters most" compares settings over ranges chosen by hand. A wider range for another setting could reverse the order. No single-society parameter has been estimated from data, and model time has no stated link to years.
**Detection.** Manual review: any ranking of effects must state the ranges and say they are arbitrary. A proper check needs elasticities at a common baseline (not implemented).
**Related claims.** C-018.

## Data

### AV-003 Subsets that differ from the published study
**Severity:** Major
**Description.** Our MOROS and Seshat subsets hold 321 and 287 cases; the study reports 324 and 291. Conclusions could rest on the missing or extra cases.
**Detection.** Partly implemented: `src/subsets.py` and `src/lifespans.py` refit the study's own curve on our subsets and recover c = 0.0064, h = 62 against the published 0.0065 and 67.3. `src/subsets_fp.py` shows the exact subsets cannot be rebuilt from the published files (D-027); full detection needs the authors' lists (RM-D1, parked).
**Related decisions.** D-006.
**Related claims.** C-012.

### AV-006 Causes of collapse assigned by keyword
**Severity:** Major
**Description.** The internal and external split rests on keyword matches in short free-text notes; 118 of 321 states are unclassified, and the record tends to name the final blow.
**Detection.** Partly implemented: a broader keyword list was tried and gave shapes of 1.56 and 0.98 against 1.57 and 0.91. The original lists were lost; `src/causes.py` reconstructs two (shapes 1.53 and 0.95; broad 1.51 and 0.99), which agree in conclusion. Real detection is hand-coding (RM-D3).
**Related claims.** C-014.

## Modelling artefacts

### AV-004 A result produced by a convention about founders
**Severity:** Critical
**Description.** Under failure rule m, what happens to institutions created with fewer than m supports is a convention. The first convention made every collapse hinge on one root institution (BUG-001). The present one makes the society die with its last founder. The lifespan law that fits the data follows directly from it.
**Detection.** Not implemented (would require rerunning the failure-rule experiments under at least two other conventions and comparing). Manual: claims resting on the convention say so.
**Related decisions.** D-005.
**Related claims.** C-011, C-012.

### AV-005 Measuring before the system has equilibrated
**Severity:** Major
**Description.** Constrained-retirement systems approach their natural size slowly. An early table reported a multiple of about 2.5 per dependency where the equilibrated value is e.
**Detection.** Manual: equilibrium claims state the equilibration time in their falsification conditions. An automated check (size stationary over the measuring window) is not implemented.
**Related claims.** C-004, C-007.
**History.** Occurred once on 2026-11-30; corrected after longer runs.

### AV-011 Floors, caps and rules of convenience driving a result
**Severity:** Major
**Description.** Numerical floors and simplified rules can create behaviour. The lag rule lets a society sit over budget indefinitely (BUG-003); floors in `pop.py` pin the collapsed resource (BUG-004); the first technology rule let the budget grow without limit (BUG-002).
**Detection.** Manual: any surprising result is checked against a version without the device before it is reported. This was done for BUG-004 with a floor-free integration. No automated check.
**Related claims.** C-019, C-020.

### AV-009 Mean-field theorems read as statements about the finite model
**Severity:** Major
**Description.** Theorems 3, 5 and 6 are proved for the mean-field institution of Definition 11, where dependents are independent copies. The finite graph has correlations. Agreement in simulation is not proof.
**Detection.** Manual: Mathematical claims state which model they are about; the finite versions are separate Simulation claims (C-004, C-007). Closing the gap is RM-P2.
**Related claims.** C-003 to C-007.

## Proof and priority

### AV-007 Unreviewed proofs
**Severity:** Critical
**Description.** Every proof was written by Claude in conversation and has been checked by nobody else. One check against the literature has been made (Theorem 5), and it agreed.
**Detection.** Not implemented (would require independent review of each proof by a mathematician or a second tool). Partial: the test suite (`tests/`, TESTING.md) checks each proved result against simulation or exact formulas on every run.
**Related claims.** C-001, C-002, C-003, C-005, C-006, C-011, C-020.

### AV-008 Claiming as new what is already known
**Severity:** Critical
**Description.** The 1/e threshold and the lifetime equation were found in Fayolle, Krikun and Lasgouttes (arXiv:1207.3664) after we had derived them. Other results may have precedents too. No wide literature search has been made.
**Detection.** Not implemented (would require a literature search for each Mathematical claim before any statement of novelty). Rule in force: nothing is called new in any document unless a search is recorded against it.
**Related claims.** C-003, C-005, C-006.
**History.** Fired once, 2026-12-01 (RM-P6).

## Reproducibility and drift

### AV-012 Results produced by a script variant that is no longer the current one
**Severity:** Major
**Description.** Scripts were copied and changed (`cycles` to `cycles5`, `res` to `res3` to `lag`). A number in the write-up may come from a superseded variant.
**Detection.** Implemented: `reproduce.py` ties every stored file to the command that makes it and checks they still agree (F-011). Not covered: the `ser*` files.
**Related decisions.** D-012.
**History.** Fired once, found 2026-12-01: `results/g22.txt` and `results/g33.txt` had been attributed to `cycles4.py` and cited for C-011, but come from the superseded `cycles3.py`.

### AV-013 The write-up and the repository drifting apart
**Severity:** Major
**Description.** Until 2026-12-01 the write-up was authored outside the repository and exported into `docs/`, and the roadmap existed both as `ROADMAP.md` and as a tab. Since D-018 the repository is the only master copy; the remaining risk is that someone edits the archived Claude document and expects the change to count.
**Detection.** Structural: the archived document carries a notice pointing to the repository. Manual: nothing in the project cites the document as a source.
**Related decisions.** D-010, D-018.

### AV-014 Numbers with no saved script or output
**Severity:** Major
**Description.** Several analyses were run inline and existed only as numbers in the write-up. The historical analyses, the Lemma 1 check and the floor-free population integration are now saved scripts (IMP-002, applied 2026-12-01). The simulation runs behind the write-up's tables were saved for F-011. Still without a source: the cycle chart's series and two rows of the harvest table.
**Detection.** Implemented: `reproduce.py` reruns every stored output and compares it with the file in `results/` (F-011). Manual: CLAIMS.md marks each affected claim.
**Related claims.** C-007, C-008, C-018.
**History.** Fired once, found 2026-12-01: C-012 cited `src/rawfit.py`, which does not produce the MOROS 321 numbers it was cited for.
