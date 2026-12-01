# Claims

## Scope

Every mathematical, simulated and empirical assertion the project makes, each with the conditions under which it would be considered refuted. Three domains are used:

- **Mathematical** — a statement with a written proof in [docs/WRITEUP.md](docs/WRITEUP.md). Refuted by an error in the proof or a counterexample.
- **Simulation** — a statement about what the model does, supported by runs of the scripts in `src/`. Refuted by reruns.
- **Empirical** — a statement about the historical record. Refuted by data.

No claim here has been reviewed by anyone outside the sessions that produced it (AV-007). "Supported" means supported by the evidence listed and nothing stronger. Unless an entry says otherwise, simulated figures come from a single run or a handful of seeds and carry no confidence interval (AV-001).

Status vocabulary: Proposed | Supported | Refuted | Withdrawn.

Authors, unless an entry says otherwise: Shane Hartley (direction and adjudication) and Claude (derivation, simulation and analysis), 2026-11-30 to 2026-12-01.

## Claims

### Fixed budget

### C-001 Collapse is certain under the ratchet (Theorem 1)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-014, MODEL.md §1, AV-007

**Statement.** If institutions are never retired, the load exceeds any fixed budget with probability 1, and the expected collapse time satisfies Ē/(λμ) < E[τ] ≤ Ē/(λμ) + E[c²]/(λμ²). With a budget growing at rate g, the society survives for ever with probability at least 1 − λμ/g if g > λμ and with probability 0 otherwise (Corollary 1).

**Falsification conditions.** (a) An error found in the proof. (b) `src/checks.py` with 10⁵ or more trials gives a mean collapse time outside the two bounds by more than three standard errors.

**Current evidence.** Proof in the write-up (renewal theory and the Cramér–Lundberg ruin bound, both standard). Monte Carlo agreement in `src/checks.py`.

**Reversal conditions.** Refuted if either condition fires.

### C-002 The load factor separates short from long lives (Theorem 2)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-014, MODEL.md §1

**Statement.** Under free retirement at rate δ, with ρ = λμ/(δĒ): if ρ > 1 the collapse time converges to t* = (1/δ) ln(ρ/(ρ − 1)) as the system grows; if ρ < 1 the expected collapse time grows exponentially in the budget, at rate h(ρ) = ρ − 1 − ln ρ per institution the budget can carry.

**Falsification conditions.** (a) An error in the proof. (b) Simulated collapse times for ρ > 1 at n̄ ≥ 1000 that differ from t* by more than 5%. (c) For ρ < 1, a fitted exponential rate differing from h(ρ) by more than 10% at large n̄.

**Current evidence.** Proof in the write-up. `src/checks.py` agrees in both regimes.

**Reversal conditions.** Refuted if any condition fires.

### Entrenchment and the core

### C-003 Mean lifetime and the one-dependency equilibrium (Lemma 1, Theorem 3)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-010, C-005, AV-008

**Statement.** In the mean-field model (Definition 11) the mean lifetime x of an institution is the smallest root of x = e^{ax}/δ, finite if and only if a ≤ δ/e. With one dependency per institution the self-consistent equilibrium is a = δ/e, mean lifetime e/δ, size N = eν and leaf fraction 1/e.

**Falsification conditions.** (a) An error in the proof. (b) `src/lockin.py` mean lifetimes differing from the root of the equation by more than three standard errors for a < δ/e.

**Current evidence.** Proof in the write-up. Simulated mean lifetimes agree. The lifetime equation and its threshold appear earlier in Fayolle, Krikun and Lasgouttes (arXiv:1207.3664); this is a rediscovery, not a new result.

**Reversal conditions.** Refuted if either condition fires.

### C-004 The finite one-dependency society settles at N = eν
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, C-003, RM-P2

**Statement.** The full finite model with k = 1 and constrained retirement settles at N/ν = e and leaf fraction 1/e, as the mean-field theorem predicts.

**Falsification conditions.** A run of `src/constrained.py` or `src/core.py` at ν ≥ 2000, equilibrated for at least 500 time units, with N/ν outside 2.72 ± 0.05 or leaf fraction outside 0.368 ± 0.01.

**Current evidence.** Agreement to about 1% at ν = 2000. An earlier table showing a multiple of about 2.5 came from runs that had not equilibrated and was corrected (AV-005).

**Reversal conditions.** Refuted if the condition fires. Would move to Mathematical if RM-P2 is proved.

### C-005 Lock-in is possible only below the threshold a > δ/e (Theorem 5)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude; result due to Fayolle, Krikun and Lasgouttes
**Related:** F-010, C-003, AV-008, RM-P3

**Statement.** In the mean-field model an institution has positive probability of never being retired if and only if a > δ/e; for a > δ that probability is at least 1 − δ/a (Corollary 2).

**Falsification conditions.** (a) An error in the proof. (b) `src/lockin.py` showing lock-in at a/δ ≤ 1/e, or none at a/δ well above it, in 6,000 or more trials.

**Current evidence.** Our proof (comparison with a truncated-block Galton–Watson process) and the earlier, independent proof by Fayolle, Krikun and Lasgouttes agree. No lock-in in 6,000 trials at the threshold. **The threshold is a known result and must not be presented as new.**

**Reversal conditions.** Refuted if either condition fires.

### C-006 At least (k − 1)/k of institutions sit outside turnover (Theorem 6)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** C-007, AV-007, AV-008, AV-009

**Statement.** In a steady state of the mean-field model under rule R(k), where every new institution is eventually retired, the permanent core is a share C/N = 1 − a·x(a)/k ≥ 1 − 1/k of the society, with equality only at a = δ/e, where N = keν and the leaf fraction is 1/(ke). A society below N = keν cannot stay there (Corollary 3).

**Falsification conditions.** (a) An error in the proof. (b) A steady state of the mean-field model exhibited with a smaller core. (c) Prior publication found, which would change the claim of novelty, not of truth.

**Current evidence.** Proof in the write-up. The multi-parent case was not found in Fayolle, Krikun and Lasgouttes, but no wide literature search has been made. The steady-state assumption is part of the hypothesis, not proved.

**Reversal conditions.** Refuted if (a) or (b) fires. Novelty withdrawn if (c) fires.

### C-007 The finite society settles at N = keν (Conjecture 3)
**Status:** Proposed
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, C-006, RM-P1, RM-P2

**Statement.** The full finite model under rule R(k) and constrained retirement settles at N = keν with leaf fraction 1/(ke), so its effective load factor is keρ. Theorem 6 gives this as a lower bound; the conjecture is that the core erodes above that size, making it exact.

**Falsification conditions.** A run of `src/core.py` or `src/core3.py` with k = 2 or 3 at ν ≥ 2000, equilibrated for at least 1,000 time units, with N/(keν) outside 1 ± 0.03.

**Current evidence.** Agreement for k = 1, 2, 3 in runs of `src/core.py` reported in the write-up; the output was not saved (AV-014). No proof of erosion.

**Reversal conditions.** Refuted if the condition fires. Promoted to Supported (Mathematical) if RM-P1 is proved.

### C-008 The core is frozen, old and fragile (Conjecture 4)
**Status:** Proposed
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, F-004, AV-001

**Statement.** For k ≥ 2 the core consists mostly of founders and early institutions and does not turn over; between 5 and 27 random failures with cascade remove 60% to 100% of the society.

**Falsification conditions.** Across 10 or more seeds at ν ≥ 300, (a) the median age of core institutions is less than half the age of the society, or (b) 30 random failures remove less than half the society on average.

**Current evidence.** `src/core2.py`, `src/core3.py`, as reported in the write-up; output not saved (AV-014). Few seeds.

**Reversal conditions.** Refuted if either condition fires.

### C-009 A shock reopens the lock-in window
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-004, C-005

**Statement.** After a shock that takes the society well below its natural size, institutions created during the recovery are locked in at a far higher rate than those created at equilibrium, and become the new core.

**Falsification conditions.** Across 10 or more seeds of `src/shock.py`, the survival of the recovery cohort at a fixed age is not higher than that of the equilibrium cohort.

**Current evidence.** `results/s*.txt`. This is what Theorem 5 predicts, since a rises as N falls.

**Reversal conditions.** Refuted if the condition fires.

### Collapse from within

### C-010 The model produces its own cycles of growth and collapse
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-002, MODEL.md Definition 12

**Statement.** With a budget below the natural size and the harsh failure rule, the society repeatedly grows, is pulled back by crises, and suffers major collapses (losses of 50% or more) without any outside shock.

**Falsification conditions.** `src/cycles.py` with k ≥ 2 and a budget of 0.85 times natural size run for 30,000 time units shows no major collapse in any of 10 seeds.

**Current evidence.** `results/c*.txt`, `results/l*.txt`, `results/gaps_harsh_k3.json`.

**Reversal conditions.** Refuted if the condition fires.

### C-011 Under the soft rule the society dies with its last founder (Proposition 3)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-003, D-005, AV-004, BUG-001

**Statement.** Under failure rule m = k with standalone founders, the whole society is destroyed at the moment its last founder fails, and at no earlier moment by cascade. Its lifespan with k founders each failing at rate r satisfies P(T ≤ t) = (1 − e^{−rt})^k (Proposition 4).

**Falsification conditions.** (a) An error in the proof. (b) `src/cycles4.py` with m = k showing a total collapse while a founder lives, or survival after the last founder falls.

**Current evidence.** Proof in the write-up; `results/h*.txt` and `results/j*.txt` (`src/cycles4.py`, `src/cycles5.py`). `results/g22.txt` and `results/g33.txt` were listed here until 2026-12-01, but a rerun showed they come from the literal-threshold rule of `src/cycles3.py` (BUG-001) and are not evidence for this claim. The result depends on the standalone-founders convention (D-005), which is a modelling choice.

**Reversal conditions.** Refuted if either condition fires.

### Historical lifespans

Data: Scheffer et al. (2023), *PNAS* 120(48), supplementary files sd01 (Seshat) and sd02 (MOROS). The files are not redistributed here (BUILD.md).

### C-012 The soft-rule lifespan law fits pre-modern states; constant risk and the harsh rule do not
**Status:** Supported
**Domain:** Empirical
**Authors:** Shane Hartley, Claude
**Related:** F-009, C-011, C-013, D-006, AV-002, AV-003, RM-D1, RM-D2

**Statement.** The law of Proposition 4 fits the lifespans of 321 MOROS states with k = 2 (r = 0.00615 per year, within 1.2 AIC units of the best curve tested) and of 287 Seshat polities with k = 3. Constant risk and the lifespan distribution simulated under the harsh rule are both rejected.

**Falsification conditions.** (a) On the study's exact subsets (324 and 291) the law is worse than the study's saturating-hazard curve by more than 4 AIC units. (b) A hand-coded or enlarged dataset of comparable quality on which it is worse than constant risk. (c) The difference in k between the datasets is shown not to arise from how they record short-lived polities, and no other account is found: the law then has no consistent parameter and the claim is withdrawn.

**Current evidence.** `src/rawfit.py`. Our subsets differ from the study's by three and four states (AV-003). The study's own curve was refitted and matches its published parameters. With equal rates and k = 2 the law is identical to the recording-bias model of Wand (2024), so a good fit does not single out our mechanism (AV-002). The datasets disagree on k.

**Reversal conditions.** Refuted or withdrawn as stated above.

### C-013 The Chinese states follow the calendar, not their age
**Status:** Supported
**Domain:** Empirical
**Authors:** Shane Hartley, Claude
**Related:** F-009, C-012, C-023, RM-W2, RM-D5, IMP-002

**Statement.** The 147 Chinese states in MOROS cannot be described by any law in which risk depends on age alone. Their risk was 0.25 endings per 1,000 state-years in the Western Zhou and 4.4 in the Spring and Autumn period, while 82 of them were the same age.

**Falsification conditions.** A recount from the MOROS file giving risks in the two eras within a factor of three of one another.

**Current evidence.** Era table in the write-up. The analysis was run inline and is not yet a saved script (IMP-002). This is a failure of the soft-rule law on these states and is recorded as one.

**Reversal conditions.** Refuted if the condition fires.

### C-014 Internal collapse has constant risk; the risk of conquest rises with age
**Status:** Proposed
**Domain:** Empirical
**Authors:** Shane Hartley, Claude
**Related:** F-009, AV-006, RM-D3, IMP-002

**Statement.** Among the 321 MOROS states, endings recorded as internal have a Weibull shape of 0.91 (95% interval 0.75–1.10), consistent with constant risk; endings recorded as external have shape 1.57 (1.38–1.76), with risk about tripling over the first 300 years. A constant background risk plus the soft rule (Proposition 5) fits all MOROS subsets within 0.9 AIC units of the best curve.

**Falsification conditions.** After hand-coding of causes (RM-D3), (a) the interval for the external shape includes 1, or (b) the interval for the internal shape excludes 1.

**Current evidence.** Keyword classification of free-text causes; 118 of 321 states unclassified. The record names the final blow, which may bias the split. Held at Proposed until the causes are hand-coded.

**Reversal conditions.** Refuted if either condition fires.

### A world of states

### C-015 A world of competing states reproduces the lifespan distribution and both kinds of ending
**Status:** Proposed
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-008, D-007, AV-002, C-023

**Statement.** The world model (Definition 14) with k = 4, r = 0.0015, a = 0.002, q = 0.0014 gives lifespans within a Kolmogorov–Smirnov distance of 0.031 of the 321 MOROS states, with constant-risk internal endings and age-rising conquest, and with empires that take about 1,000 years to form and then fragment.

**Falsification conditions.** (a) Parameters fitted to a random half of the states give a KS distance above 0.10 on the other half. (b) With the fitted parameters, the Weibull shape of simulated conquests does not exceed 1.2.

**Current evidence.** `src/worldfit.py`, `src/worldrun.py`, `results/worldfit.json`. Four parameters were chosen by grid search to match eight summary numbers from the same 321 states (risk and conquest share in four age bands). The lifespan distribution was not fitted directly, but it is not independent of those numbers, and no held-out test has been run (AV-002). Values of k from 3 to 6 fit nearly as well when kr is near 0.006. Held at Proposed for these reasons.

**Reversal conditions.** Refuted if either condition fires.

### Resources, technology, culture

### C-016 Steady depletion acts as a lower budget; stores help only when use is sustainable
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, C-022, AV-001

**Statement.** A steadily drawn-down resource changes the collapse rate as an equivalent reduction of the budget would, and no more. A store reduces collapses when the draw is below regrowth and only delays them when it is not.

**Falsification conditions.** Across 10 or more seeds of `src/res.py` and `src/res2.py store`, the collapse rate under depletion differs from that at the equivalent fixed budget by more than the spread between seeds; or stores reduce the long-run collapse rate under unsustainable draw.

**Current evidence.** Depletion table in the write-up and `results/e2.txt`, `results/e2b.txt`; single runs per setting.

**Reversal conditions.** Refuted if the condition fires.

### C-017 Technology helps only if growth does not absorb it
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, D-008, BUG-002, AV-001

**Statement.** Budget-raising technology lowers the collapse rate only when the growth response ε is below 1. At ε = 1 the society grows into the new headroom and collapses as often as before.

**Falsification conditions.** Across 10 or more seeds of `src/res3.py`, the collapse rate at ε = 1 with technology is lower than without it by more than the spread between seeds; or the rate at ε = 0.5 is not lower.

**Current evidence.** `results/e3b.txt` and the write-up; single runs per setting. The growth response is imposed, not derived (RM-M8).

**Reversal conditions.** Refuted if the condition fires.

### C-018 Readiness to retire institutions dominates the cultural settings; under the soft rule renewal, not repair, prevents collapse
**Status:** Proposed
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-006, AV-001, AV-010, RM-M5

**Statement.** Of the cultural settings, the retirement rate has the largest effect on the collapse rate under the two-of-three rule. Under the soft rule, repairing lost supports raises the collapse rate (by about 40% in the run reported), while making 3% of new institutions self-standing ends collapse.

**Falsification conditions.** Across 10 or more seeds, (a) another setting has a larger effect than retirement over the same relative range, or (b) repair lowers the collapse rate under the soft rule, or (c) collapses continue at a renewal share of 3%.

**Current evidence.** `src/culture.py`, `src/culture_soft.py`, `results/cu*.txt` (soft-rule output not saved, AV-014). Each case was run twice; the ranges compared are arbitrary (AV-010); abolishing institutions is free in the model (RM-M5).

**Reversal conditions.** Refuted if any condition fires.

### Population

### C-020 Past a stability line the population destroys its resource for good (Proposition 7)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-007, BUG-004, D-009

**Statement.** The population equations of Definition 19 have the equilibrium p = ρ = 1 − d/g, stable if and only if d < g and 2d < r + g. Beyond the line the population overshoots and the resource collapses and does not recover.

**Falsification conditions.** (a) An error in the linear stability calculation. (b) Numerical integration without floors showing recovery of the resource beyond the line.

**Current evidence.** Proof in the write-up. `src/pop.py` agrees but uses floors that distort the collapsed state (BUG-004); permanence was confirmed with a separate floor-free integration run inline (IMP-002).

**Reversal conditions.** Refuted if either condition fires.

### C-021 Sudden harvest failures hit the interdependent society harder
**Status:** Proposed
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-007, C-022, AV-001

**Statement.** Random harvest failures of the same size and frequency cause about three times as many major collapses with k = 3 as with k = 1.

**Falsification conditions.** Across 10 or more seeds of `src/pop.py`, the ratio of major-collapse rates between k = 3 and k = 1 has an interval that includes 1.

**Current evidence.** Single runs.

**Reversal conditions.** Refuted if the condition fires.

### Irreversible losses

Predictions for roadmap avenue RM-M4, recorded before any run. Drafted by Claude on 2026-12-01 and awaiting the author's review; the wording, parameters and tolerances may be amended until the first run, and not after.

### C-025 Knowledge that cannot be rebuilt drives the society to its technology-free collapse rate
**Status:** Proposed
**Domain:** Simulation
**Authors:** Claude (drafted 2026-12-01; awaiting review by Shane Hartley)
**Related:** RM-M4, C-017, F-005, D-008, AV-001

**Setting.** Definition 17 (as in `src/res3.py tech`) with k = 3, budget without technology 0.9 times natural size, ε = 0 and b = 5, changed in one respect: technologies come from a finite pool of K = 40 distinct kinds, and a kind whose last instance is destroyed by failure (not by retirement) can never be created again. In the reversible baseline this setting had no major collapse in 8,000 time units.

**Statement.** Each major collapse destroys most of the technology held (21 to 26 of 26 to 35 in the reversible runs), so the pool is exhausted within a few major collapses. After that the society's major-collapse rate returns to that of the society without technology (mean gap about 170 time units in the reversible runs), whatever the value of b. Irreversibility turns a society that technology had made safe into one that collapses as often as if it had never had technology.

**Falsification conditions.** Across 10 or more seeds: (a) fewer than half the seeds exhaust 90% of the pool within 10 major collapses or 20,000 time units; or (b) after exhaustion, the mean gap between major collapses differs from the no-technology mean gap by more than the spread between seeds.

**Current evidence.** None. No script exists.

**Reversal conditions.** Refuted if either condition fires.

### C-026 A resource that does not regrow gives a slow decline, not a cliff
**Status:** Proposed
**Domain:** Simulation
**Authors:** Claude (drafted 2026-12-01; awaiting review by Shane Hartley)
**Related:** RM-M4, C-016, C-020, F-005, MODEL.md Definition 15

**Setting.** Definition 15 with no regrowth (g = 0), draw proportional to size, pristine budget B = 1.3 times natural size N₀, d = 0.005, k = 1 and k = 3, harsh failure rule.

**Statement.** The stock falls as e^(−dt) until the budget meets the natural size at t₁ = ln(B)/d. From then on the society is held at its budget, so the stock follows dρ/dt = −dBρ² and the size declines hyperbolically as N₀/(1 + d(t − t₁)), halving every further 1/d. There is no single permanent collapse as in Proposition 7. Instead, as the budget falls further below the natural size, major collapses become steadily more frequent, approaching the rates of the 60% row of the collapse-from-within table.

**Falsification conditions.** Across 10 or more seeds: (a) the time-averaged size over any window of length 1/(2d) after t₁ differs from N₀/(1 + d(t − t₁)) by more than 15%; or (b) the major-collapse rate in the second 1/d after t₁ is not higher than in the first by more than the spread between seeds.

**Current evidence.** None. The decline law is derived from Definition 15 under the assumption that size tracks the budget; that assumption is part of what is tested.

**Reversal conditions.** Refuted if either condition fires.

## Withdrawn / refuted claims

Predictions made before a run and contradicted by it. Recorded in D-015.

### C-019 A lag between shortfall and shedding produces overshoot and collapse
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, BUG-003, C-020

**Statement.** If the society sheds institutions only after a delay, it will overshoot its budget and collapse.

**Falsification conditions.** No overshoot-and-collapse pattern at lags of plausible length in `src/lag.py`.

**Current evidence.** Fired. Plausible lags gave no overshoot. Very long lags gave collapses that trace to a defect in the lag rule (BUG-003), not to the mechanism. Overshoot was later obtained through population dynamics (C-020).

**Reversal conditions.** Could be reopened with a corrected lag rule.

### C-022 Steady depletion harms the interdependent society more
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, C-016, C-021

**Statement.** A society with more dependencies per institution suffers more from the same steady depletion.

**Falsification conditions.** No greater proportional rise in collapse rate for k = 3 than for k = 1 in `src/res.py`.

**Current evidence.** Fired. Depletion acted as a lower budget for both (C-016). The asymmetry appears only for sudden shocks (C-021).

**Reversal conditions.** Could be reopened by multi-seed runs showing a difference beyond the spread.

### C-023 The world model explains the long Western Zhou peace
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-008, C-013, C-015, RM-W2

**Statement.** A cohort of states founded together in the world model will show a long calm followed by a violent era, as the Chinese states did, without the calm being imposed.

**Falsification conditions.** The cohort's early risk in `src/worldrun.py` is not well below its later risk unless conquest is suppressed by hand.

**Current evidence.** Fired. The calm appeared only when conquest was switched off for the initial period. An overarching order that protects its members is not in the model (RM-W2).

**Reversal conditions.** Would be replaced by a new claim if RM-W2 is built.

### C-024 Under the harsh rule a society becomes more fragile with age
**Status:** Refuted (2026-11-30)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-002, F-003, C-010, C-012

**Statement.** Under the harsh failure rule the risk of major collapse rises with time since the last one.

**Falsification conditions.** Gaps between major collapses in `src/harshgaps.py` consistent with a constant rate.

**Current evidence.** Fired. Gaps were close to exponential once the society had regrown (`results/gaps_harsh_k3.json`). This is why the harsh rule cannot give the rising risk seen in the historical data (C-012).

**Reversal conditions.** Could be reopened if dependencies are made to grow with complexity (RM-M9).
