# Decisions

Append-only log of significant design decisions.
Each entry: D-NNN, with Decided and Recorded dates (ISO 8601; equal for normal entries, divergent for retroactive ones), status, context, alternatives, decision, consequences, and reversal conditions.
Status vocabulary: Proposed | Accepted | Superseded by D-NNN | Deprecated.

Entries D-001 to D-009 were made during the sessions of 2026-11-30 and 2026-12-01 and recorded retroactively on 2026-12-01 when the documentation standard was adopted (D-012). Entries marked **Proposed** were drafted by Claude and await the author's adjudication.

### D-001 Model a society as institutions with permanent costs under a budget
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-001, C-002, MODEL.md §1

**Context.** The project needed one clean definition of rise and fall from which theorems could follow.

**Options.**
- **A. Population and resource equations** (the Lotka–Volterra family, as in HANDY). Well studied; little room for a new theorem.
- **B. Structural-demographic variables** (Turchin). Rich, but many coupled quantities and no single clean definition.
- **C. Tainter's idea made exact:** problems arrive, each is solved by an institution with a permanent upkeep cost, and collapse is the load exceeding the budget. Chosen.

**Decision.** Option C: Definitions 1 to 7.

**Consequences.**
- Collapse time becomes a first-passage problem with known tools.
- Benefits of institutions are absent; diminishing returns are assumed, not derived (RM-M8).
- Population, inequality and geography had to be added later or are still missing (RM-M13).

**Reversal conditions.** Revisit if the benefit side (RM-M8) cannot be added without replacing the cost-only framing.

### D-002 Theory first, simulation second
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** ROADMAP.md

**Context.** Whether to start from a simulator or from definitions and proofs.

**Options.**
- **A. Build a simulator and explore.**
- **B. Find a clean definition and a theorem, then build models to simulate it.** Chosen by the author.

**Decision.** Option B.

**Consequences.** Simulations exist to test stated conjectures. The interactive tool is deferred to Phase 4.

**Reversal conditions.** None foreseen; the order has already been followed.

### D-003 Constrained retirement: only institutions with no dependents can be retired
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-003 to C-008, MODEL.md Definition 8

**Context.** Free retirement (Theorem 2) lets a society shed anything. Real institutions that others rely on are hard to abolish.

**Options.**
- **A. Free retirement only.** Tractable, but no entrenchment.
- **B. Retirement cost rising with the number of dependents.** More realistic; more parameters.
- **C. Hard constraint: leaves only.** Chosen.

**Decision.** Option C.

**Consequences.** Produces the 1/e threshold, the permanent core and the natural size keν. Abolition is free once an institution is a leaf, which tilts the model towards shedding the old (RM-M5).

**Reversal conditions.** Revisit if RM-M5 shows the core result does not survive a graded cost of abolition.

### D-004 Each new institution depends on k living institutions chosen uniformly
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** C-006, C-007, RM-M9

**Context.** A rule was needed for how new institutions attach to old ones.

**Options.**
- **A. Uniform choice of k parents (rule R(k)).** Simplest; gives random recursive structures with known limit laws. Chosen.
- **B. Preferential attachment.** Plausible, but adds a second source of heavy tails.
- **C. k growing with complexity.** Bears on whether ageing is inevitable; deferred to RM-M9.

**Decision.** Option A with fixed k.

**Consequences.** k is a free parameter with no measured counterpart in real societies.

**Reversal conditions.** Revisit if a way is found to estimate attachment from data (RM-D4), or when RM-M9 is taken up.

### D-005 Failure rule m, with founders that stand alone
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-011, C-012, BUG-001, AV-004, F-003

**Context.** Under the harsh rule (an institution falls with any one support) the risk of collapse does not rise with age (C-024). A softer rule was tested. The first, literal version (threshold = min(m, number of parents)) made every collapse hinge on a single root institution.

**Options.**
- **A. Literal threshold.** Rejected: collapses were an artefact of the first institution (BUG-001).
- **B. Institutions created with fewer than m supports cannot fall by cascade ("standalone founders").** Chosen.

**Decision.** Option B (Definition 13).

**Consequences.** Under m = k the society dies exactly when its last founder fails (Proposition 3), which gives the lifespan law that fits the data. That result rests on this convention.

**Reversal conditions.** Revisit when a principled failure rule is available (RM-M10), or if a different treatment of founders gives a lifespan law that fits as well.

### D-006 Data subsets: 321 MOROS states and 287 Seshat polities
**Decided:** 2026-11-30
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** C-012, AV-003, RM-D1

**Context.** Scheffer et al. report 324 MOROS states and 291 Seshat polities. Their selection could not be reproduced exactly from the supplementary files.

**Options.**
- **A. Use every row with usable dates** (468 and 361).
- **B. Use the nearest reproducible subsets:** MOROS states in the window 2000 BCE to 1800 CE excluding the 147 from the source coded "Xu"; Seshat polities not flagged as quasi-polities. Chosen.

**Decision.** Option B, with the mismatch disclosed wherever the numbers are used.

**Consequences.** Refitting the study's own curve on these subsets recovers its published parameters closely, which suggests the subsets are near enough. Exact reproduction remains open.

**Reversal conditions.** Replace when RM-D1 identifies the study's exact subsets.

### D-007 The world of states is a separate, reduced model
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** C-015, F-008, RM-W1

**Context.** Conquest needs many states. Running a full dependency graph in each was too slow for scratch code.

**Options.**
- **A. A full institution graph per state.**
- **B. Each state reduced to a count of foundations, lost at rate r** (the soft rule's summary of a society). Chosen.

**Decision.** Option B (Definition 14).

**Consequences.** The world model and the graph model are linked by analogy only. Nothing proved about one transfers to the other.

**Reversal conditions.** Superseded when RM-W1 joins the two.

### D-008 Technology is a retirable institution, with an explicit growth response
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** C-017, BUG-002, F-005

**Context.** The first technology rule let technologies accumulate without limit, so the budget grew for ever.

**Options.**
- **A. Permanent technologies.** Rejected (BUG-002).
- **B. Technologies cost upkeep and can be retired or lost like any institution; the arrival rate of new institutions responds to the budget with exponent ε.** Chosen.

**Decision.** Option B (Definition 17).

**Consequences.** Whether technology helps turns on ε, which is imposed. Deriving it is RM-M8 and RM-M14.

**Reversal conditions.** Revisit once the growth response is derived from population or benefit.

### D-009 Population as a logistic variable drawing on a logistic resource
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** C-020, C-021, F-007, BUG-004

**Context.** A lag alone did not give overshoot (C-019). Population was added as its own variable.

**Options.**
- **A. HANDY's four equations** (commoners, elites, nature, wealth).
- **B. Two equations: logistic population towards the capacity the resource allows, and a logistic resource drawn down per head.** Chosen for the smallest model that can overshoot.

**Decision.** Option B (Definition 19).

**Consequences.** A stability line in closed form (Proposition 7). No elites or stored wealth (RM-M13).

**Reversal conditions.** Revisit when inequality is added (RM-M13).

### D-010 The write-up lives in a Claude document; the repository holds a snapshot and the roadmap of record
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Superseded by D-018
**Authors:** Claude (awaiting adjudication by Shane Hartley)
**Related:** AV-013, ROADMAP.md, docs/WRITEUP.md

**Context.** Definitions, proofs and results were written in a Claude document with a Roadmap tab. The repository now needs the same content.

**Options.**
- **A. Claude document is the source of truth for everything; the repository links to it.** The repository is then not self-contained.
- **B. Repository is the source of truth for everything; the Claude document is retired.** Loses the live charts and comment threads.
- **C. Split:** the write-up is authored in the Claude document and exported to `docs/WRITEUP.md` at the end of each session; `ROADMAP.md` in the repository is the roadmap of record and the tab mirrors it. Proposed.

**Decision.** Option C, pending the author's choice.

**Consequences.** Two copies that can drift (AV-013). The export drops the two embedded charts.

**Reversal conditions.** Choose B if the write-up is to be published from the repository, or if drift is found twice.

### D-011 Tier 1 exemption: no LICENSE file yet
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Superseded by D-017
**Authors:** Claude (awaiting adjudication by Shane Hartley)
**Related:** README.md §Licence

**Context.** The standard requires a LICENSE. The choice of licence is the author's and has not been made.

**Options.**
- **A. Claude picks one.** Rejected: not Claude's decision.
- **B. Record an exemption until the author chooses.** Proposed.

**Decision.** Option B. The document that does not yet apply is `LICENSE`; the reason is that the repository is private and unpublished and the author has not chosen.

**Consequences.** No rights are granted to anyone. The repository must not be made public in this state.

**Reversal conditions.** The exemption ends at the first public commit, or as soon as the author names a licence, whichever is first.

### D-012 Retroactive adoption of the development documentation standard
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** all documents

**Context.** Two sessions of work existed as a Claude document and scratch scripts, with no project documents.

**Decision.** Apply the author's development documentation standard in its research-driven variation: CLAIMS first, FEATURES for the tooling, MODEL.md as the domain-named SPEC, plus the Tier 2 and Tier 3 documents that already have content. No TESTING.md yet (no tests exist; F-014).

**Consequences.** Dates of decisions D-001 to D-009 are reconstructed from the session record. Maintenance Rule 8 applies from here on: bugs and improvements are logged when found.

**Reversal conditions.** None.

### D-013 Roadmap avenues carry the prefix RM-
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Claude
**Related:** ROADMAP.md

**Context.** The Roadmap tab numbers its data avenues D1 to D5, which collides with decision IDs. This is a project-specific extension to the standard and is recorded as the standard requires.

**Decision.** In the repository every avenue is written RM-H1, RM-P1, RM-M1, RM-W1, RM-D1, RM-T1 and so on. The tab keeps its short forms.

**Consequences.** One extra ID family beside F-, C-, D-, AV-, BUG- and IMP-.

**Reversal conditions.** Drop the prefix if the avenues are folded into FEATURES and CLAIMS entries.

### D-014 The project runs under a working name
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Superseded by D-016
**Authors:** Claude
**Related:** README.md

**Context.** The author names projects himself and has not named this one.

**Decision.** Use the descriptive working name "ratchet model" and the directory `ratchet-model` until the author supplies a name.

**Consequences.** A rename will touch the README title, the directory and CLAUDE.md.

**Reversal conditions.** Superseded when the author names the project.

### D-015 Four predictions recorded as refuted
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-019, C-022, C-023, C-024

**Context.** The standard requires a decision entry when a claim's status changes to Refuted. Four predictions were stated before a run and contradicted by it.

**Decision.** Record all four in CLAIMS.md with status Refuted: a lag yields overshoot (C-019); steady depletion harms the interdependent society more (C-022); the world model explains the Zhou peace (C-023); the harsh rule gives ageing (C-024).

**Consequences.** The failures stay visible. Each has a stated condition for reopening.

**Reversal conditions.** As given in each claim.

### D-016 The project is named civilisation-dynamics
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** D-014, README.md

**Context.** The project needed a permanent name. The author's other projects take names from Greek and Latin mythology.

**Options.**
- **A. A mythological name** (Ananke, Aion and others were considered). Rejected by the author for this research project.
- **B. A name for the mechanism** (`institutional-ratchet`). Accurate today, narrower than the planned scope.
- **C. A descriptive name for the whole scope: `civilisation-dynamics`.** Chosen.

**Decision.** Option C. Repository `civilisation-dynamics`; title "Civilisation Dynamics". "The ratchet model" remains the name of the core model within it.

**Consequences.** The name covers population, war, migration and the interactive map as they arrive. It is generic, so the README must say what is distinctive.

**Reversal conditions.** None foreseen.

### D-017 MIT for the code, CC BY 4.0 for the write-up, documentation and results
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** D-011, README.md §Licence, RM-H1

**Context.** The GitHub repository is public, so a licence was needed before the first push (D-011). The repository holds both code and research writing.

**Options.**
- **A. MIT for everything.** Simple, but MIT is written for software.
- **B. MIT for the code in `src/`, CC BY 4.0 for `docs/`, the root documentation and `results/`.** Chosen.
- **C. GPL-3.0 and CC BY-SA 4.0.** Copyleft; derived work must stay open.
- **D. All rights reserved.** Public to read, no reuse granted.

**Decision.** Option B. `LICENSE` holds the MIT text; `LICENSE-DOCS` states CC BY 4.0 and links to the legal code. Copyright Shane Hartley, 2026.

**Consequences.**
- Anyone may reuse the code and the writing with attribution.
- The Scheffer et al. datasets stay out of the repository and are covered by neither licence (BUILD.md, `.gitignore`).
- Ends the exemption in D-011.

**Reversal conditions.** A change of licence needs the author's decision and a new entry; material already published stays available under the terms it was published with.

### D-018 The repository is the master copy of everything; the Claude document is retired
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** D-010, AV-013, IMP-006, docs/WRITEUP.md, ROADMAP.md

**Context.** D-010 proposed keeping the write-up in a Claude document and exporting it to the repository each session. The repository is now public and under version control (D-017), and two copies can drift (AV-013).

**Options.** As in D-010: A, the Claude document as master; B, the repository as master and the document retired; C, the split proposed in D-010.

**Decision.** Option B. `docs/WRITEUP.md` is the write-up of record and is edited directly. `ROADMAP.md` is the only roadmap. The Claude document (write-up and Roadmap tab) is kept as an archive, marked as no longer updated, and receives no further edits.

**Consequences.**
- The write-up has history and review through git, and the repository is self-contained.
- The two embedded charts did not survive the export; until they are rebuilt from `results/` (IMP-006) the write-up shows a note in their place.
- The document's comment threads are no longer a channel; it had none open on 2026-12-01.
- AV-013 is reduced to the risk that someone edits the archived document.

**Reversal conditions.** Revisit if a document tool that stays in sync with the repository becomes available.

### D-019 RM-M4 results: C-025 refuted, C-026 supported, C-027 proposed
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-025, C-026, C-027, RM-M4, D-015

**Context.** The standard requires a decision entry when a claim is refuted. The two RM-M4 predictions were run over 10 seeds each on 2026-12-01 (`results/irrev_tech.*`, `results/irrev_res.*`).

**Decision.**
- C-025 is Refuted: condition (c) fired for every pool size. Collapses were more frequent while knowledge was being lost, but by less than the spread between seeds. Conditions (a) and (b) held and are recorded in its evidence.
- C-026 is Supported: no condition fired, for k = 1 or k = 3.
- C-027 is added as Proposed, from a pattern in the C-025 runs that was not predicted: larger pools of technology were used up more often. It is to be tested on seeds not yet used.

**Consequences.** The "great filter" reading of irreversible knowledge loss is not supported at this setting: losing technology deepens the collapses in which it is lost, but does not clearly make collapse more frequent than never having had it. A resource that does not regrow produces a predictable slow decline, not a cliff.

**Reversal conditions.** C-025 part 3 may be reopened as a new claim with a test of greater power.

### D-020 C-027 refuted: a pattern seen in 10 seeds did not replicate
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** C-027, C-025, D-019, AV-001

**Context.** C-027 arose from an unpredicted pattern in the C-025 runs: larger pools of technology were used up in more of the 10 seeds. It was recorded before a test on 20 new seeds (commit f7be3a4) and run on 2026-12-01 (`results/irrev_c027.*`).

**Decision.** C-027 is Refuted. Condition (a) fired: the share of seeds that used up the pool showed no consistent trend with K and fell by 0.25 between K = 20 and K = 40. Condition (b) held: copies of a kind are destroyed close to independently, with the share lost within 0.05 of f^c for c = 1 to 3.

**Consequences.**
- The C-025 pattern was most likely noise. A share estimated from 10 or 20 seeds varies by about ±0.1 from chance alone, so patterns of that size across a few settings are not evidence. This is AV-001 in practice: a new hypothesis drawn from a few seeds needs a fresh test before it is reported.
- Independent destruction of copies is a usable approximation for kinds with few copies. Kinds survive slightly more often than it predicts at every copy count, a pattern not yet explained.
- RM-M4 has no further prediction pending.

**Reversal conditions.** As in C-027.

### D-021 Multi-seed reruns (F-012): two claims refuted, four promoted
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** F-012, RM-H2, AV-001, C-004, C-007, C-008, C-009, C-010, C-015, C-016, C-017, C-018, C-021, C-028, C-029

**Context.** Every simulation claim had rested on one or two runs per setting (AV-001). Each was rerun over seeds 1 to 10 against its own falsification conditions (`src/multiseed.py`, `results/multiseed_*`). How ambiguous conditions were read was fixed in the script before the run.

**Decision.**
- C-016 is Refuted: stores reduced the long-run collapse rate under unsustainable draw by 23% to 34%, which its condition said would refute it. Its depletion half held and is kept as C-028, Supported.
- C-018 is Refuted: at 3% renewal 2 major collapses occurred in 300,000 time units, where it said renewal ends collapse. Its parts (a) and (b) held. The renewal finding is restated as C-029, Proposed, for testing on seeds 11 to 30.
- C-007, C-008, C-015 and C-021 move from Proposed to Supported: no condition fired.
- C-004, C-009, C-010 and C-017 stay Supported, now on 10 seeds.
- Follow-up the same day: C-029 was run on seeds 11 to 30 and held (99.5% reduction against a 90% threshold); it is Supported.

**Consequences.**
- No simulation claim now rests on a single run.
- Stores protect even under unsustainable use, against what the write-up said; the write-up is corrected.
- C-007 holds within its tolerance, but the society is still growing slowly at t = 4,000.
- C-015's held-out test is weaker than it looks: the half-data fit chose the same grid point.

**Reversal conditions.** As in each claim.

### D-022 A unified engine, judged by statistical agreement with the scripts it replaces
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** F-013, IMP-001, AV-012, BUG-003, BUG-004, TESTING.md

**Context.** The single-society model existed as about a dozen copied scripts (`cycles*.py`, `res*.py`, `lag.py`, `culture*.py`, `pop.py`) whose event loops differ in small ways (AV-012), and none exposed its state, so architectural invariant 7 could not be tested.

**Options.**
- **A. Statistical agreement:** one clean engine, judged equivalent when its results over 10 seeds agree with each old script's within the spread between seeds. Chosen by the author.
- **B. Exact reproduction:** copy each script's order of random draws and data structures behind switches, to regenerate every stored file byte for byte.
- **C. Both:** a clean core plus compatibility wrappers.

**Decision.** Option A. `src/engine.py` holds the graph (`Society`, with a `check()` of invariant 7) and one event loop with options for every family. `src/engine_check.py` compares it with the old scripts on one setting per family. New single-society work uses the engine. The old scripts stay unchanged as the source of the stored results, which `reproduce.py` still checks.

**Consequences.**
- Invariant 7 is now tested after every event in every mode (`tests/test_engine.py`).
- The engine keeps the two known defects as options so that it can agree with the old scripts: lagged shedding as `lag.py` has it (BUG-003), and the population floors as the default (BUG-004), with `floors=False` for the floor-free equations. Fixing either is a change of model, to be made in the engine with a claim first.
- The comparison found one engine bug before acceptance (the population's stock wrongly scaled the budget), now fixed, and one narrow difference on lagged shedding at 10 seeds that disappeared at 30 (z = 1.4).
- For the failure-rule settings the engine's draws coincide with `cycles4.py`, so it reproduces those runs exactly.

**Reversal conditions.** Revisit if a comparison on a setting not yet checked disagrees beyond the spread.

### D-023 Drawing a lagged deficit from the resource does not fix BUG-003; C-030 refuted
**Decided:** 2026-12-01
**Recorded:** 2026-12-01
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** BUG-003, C-019, C-030, D-022, AV-011

**Context.** BUG-003: under lagged shedding, being over budget costs only a failure rate, so a society can sit far over budget once its resource is gone. The author chose to fix it by making the deficit draw the resource down (engine option `deficit`). C-030 recorded what that rule should do, and was approved before the run.

**Decision.** C-030 is Refuted: conditions (a), (b) and (c) fired over 10 seeds (`results/lagfix.txt`). BUG-003 stays open. The `deficit` option stays in the engine, off by default.

**Consequences.**
- A cost paid only from the stock stops once the stock is gone. The defect lies in the lagged shedding rate itself, which a fix must change, for example by shedding at once whenever the deficit can no longer be paid. That needs a new claim before it is run.
- Unpredicted: with the deficit financed from the resource, the society with one dependency per institution overshoots and destroys its resource at a lag of 20 time units, while the society with three resists. This is the overshoot C-019 looked for, but only for k = 1 and only under this rule. It is not a result until stated as a claim and tested on fresh seeds.
- C-019 stays refuted.

**Reversal conditions.** None for this rule.

### D-024 BUG-003 fixed by shedding at once when the deficit cannot be paid; C-031 refuted; C-032 proposed
**Decided:** 2026-12-07
**Recorded:** 2026-12-07
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** BUG-003, C-019, C-030, C-031, C-032, D-022, D-023

**Context.** After D-023, the author chose to keep lagged shedding while the deficit can be paid from the resource and to shed at once when the stock is below 0.05 (engine option `pay_floor`). C-031 recorded what that should do and was approved before the run on seeds 11 to 20 (`results/lagfix2.txt`).

**Decision.**
- C-031 is Refuted: (a) and (c) fired. (a) fired on samples taken before a step's shedding; a diagnostic after each event found no over-budget step in about 220,000 with the stock below 0.05. (c) fired because the k = 1 society overshoots once and is then trapped, rather than cycling.
- BUG-003 is fixed in the engine (`deficit` with `pay_floor`). The fix is checked after every event in debug mode and by `tests/test_engine.py::test_bug003_no_deficit_once_unpayable`, which fails without the fix. `lag.py` and its stored results are unchanged (invariant 5). The engine keeps `pay_floor` off by default so it still agrees with `lag.py` (D-022); lagged runs should set it from now on.
- C-032 is proposed: overshoot and a lasting poverty trap for k = 1, resistance for k = 3, on seeds 21 to 30.
- Follow-up the same day: C-032 was approved and run on seeds 21 to 30; no condition fired, and it is Supported. This reopens C-019 for k = 1 under the fixed rule (C-019 itself stays Refuted, as tested under the original rule).

**Consequences.**
- Under this rule, a loosely connected society with a slow response to shortfall destroys its resource and stays poor, because problems keep arriving at the same rate however poor it is. An interdependent one sheds large blocks quickly and does not overshoot at moderate lags. This is the overshoot C-019 looked for, but only for k = 1, and it is not yet a result until C-032 is run.
- The trap rests on the fixed arrival rate, which is a modelling choice (RM-M14).

**Reversal conditions.** Reopen BUG-003 if a debug run or the test finds a society over budget with the stock below pay_floor.

### D-025 PyPy for new pure-Python runs; CPython stays the reference for stored results
**Decided:** 2026-12-07
**Recorded:** 2026-12-07
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** F-011, IMP-005, TESTING.md, BUILD.md

**Context.** Full reproduction takes about 26 minutes and the multi-seed reruns about 12. Profiling showed no single hot spot: the time is interpreter overhead. A trial on 2026-12-07 ran `cycles.py 1 300 6000` in 9.4 seconds under PyPy 7.3.15 against 63 under CPython 3.12 (about 6.7 times faster), and the engine about twice as fast. The random-number functions give identical sequences in both, but CPython and PyPy iterate sets in different orders; the scripts and the engine remove failed institutions by iterating a set, so the same seed follows a different path. The PyPy output of `cycles.py` differs from `results/c1.txt`.

**Options.**
- **A. PyPy for new runs; CPython remains the reference for every stored result.** Chosen by the author.
- **B. Also make the engine independent of the interpreter** (iterate removed institutions in sorted order), which changes the engine's path and requires regenerating the engine-based stored results and rechecking C-030 to C-032.
- **C. No PyPy.**

**Decision.** Option A. `reproduce.py`, `multiseed.py` and every stored output stay on CPython (`.venv`). New pure-Python runs (the engine and the stdlib-only scripts) may use PyPy from the `pypy` conda environment, and a new results file records its interpreter (`engine.interpreter()`). New code must also run on Python 3.9, PyPy's version. The test suite runs in parallel (`pytest-xdist`, about 8 seconds instead of 23).

**Consequences.**
- New large runs are several times faster; stored results keep their exact reproducibility.
- A result produced under PyPy is reproducible exactly only under PyPy; under CPython it agrees statistically.
- Scripts using numpy or scipy stay on CPython.

**Reversal conditions.** Revisit (option B) if exact agreement across interpreters becomes necessary, or when a compiled engine is built (IMP-005).

### D-026 BUG-004 fixed in the engine by integrating the population equations without floors; C-033 supported
**Decided:** 2026-12-07
**Recorded:** 2026-12-07
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** BUG-004, C-020, C-021, C-033, D-022, AV-011

**Context.** BUG-004: `pop.py` holds population, stock and capacity above floors and caps the rate of decline, so a collapsed society survives at 10% to 20% of its size. The engine's floor-free mode now uses an exact logistic step for the population and stops the stock only at zero. C-033 recorded what that should do, approved before the run on seeds 1 to 10 (`results/popfix.txt`).

**Decision.**
- C-033 is Supported: no condition fired.
- BUG-004 is fixed in the engine (`population=dict(..., floors=False)`), checked by `tests/test_engine.py::test_bug004_floor_free_population`, which fails with the floors on. `pop.py` and its stored results are unchanged (invariant 5). The engine keeps the floors on by default so that it agrees with `pop.py` (D-022); new population runs should set `floors=False`.

**Consequences.**
- Past the stability line the society disappears for good, with institutions included, as Proposition 7 and the floor-free integration of the bare equations said (C-020).
- Inside the line the floors made no difference; for harvest failures with k = 3 they may have inflated the collapse rate slightly (within the tolerance).

**Reversal conditions.** Reopen BUG-004 if a floor-free run leaves anything alive past the line, or departs from the equilibrium inside it.

### D-027 The study's exact subsets cannot be rebuilt from the published files; RM-D1 parked
**Decided:** 2026-12-07
**Recorded:** 2026-12-07
**Status:** Accepted
**Authors:** Shane Hartley, Claude
**Related:** RM-D1, D-006, AV-003, C-012, F-009

**Context.** Scheffer et al. (2023) analyse 324 MOROS states and 291 Seshat polities "originating in the period between 2000 BCE and 1800 CE"; the supplementary appendix calls the published spreadsheets "the selection of data used in this study". That rule gives 321 and 287 (D-006). The appendix also gives fingerprints of the study's subsets: the mean, standard deviation and skewness of log10 lifespan, and the exponential mean.

**Finding** (`src/subsets_fp.py`, `results/subsets_fp.txt`).
- No choice of formation column (best estimate, low, high, adulthood), lifespan column, exclusion or window convention matches the fingerprints; the stated rule with the Xu entries left out is the closest.
- No way of adding 3 states to our 321 MOROS states matches, from the 256 other non-Xu rows (2.76 million combinations) or from the 154 Xu rows (0.60 million). No way of adding 4 polities to our 287 Seshat polities matches, from 93 quasi-polities and near-window rows (2.92 million).
- All 154 entries from source "Xu" have political type "unknown" and are a separate batch of Zhou-era states, while the major Chinese dynasties come from other sources: most likely added after the study.
- Our subsets are close: log10 mean 2.246 against 2.253 (MOROS) and 2.144 against 2.137 (Seshat); refitted saturating curves c = 0.0064, h = 62 against 0.0065, 67.3, and c = 0.0151, h = 148 against 0.0165, 161.4.

**Decision.** The published files cannot reproduce the study's subsets, most likely because they were revised after the analysis (rows added and probably some values changed). RM-D1 is parked until the authors' own lists are available. D-006 stands: the nearest reproducible subsets remain in use, with the difference disclosed.

**Consequences.**
- C-012 condition (a), which needs the study's exact subsets, cannot be checked from the published files.
- A request to the corresponding authors for their lists, or the file versions they analysed, was drafted for the author to send.

**Reversal conditions.** Unpark RM-D1 if the authors provide their lists or earlier file versions.
