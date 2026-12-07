# Claims

## Scope

Every mathematical, simulated and empirical assertion the project makes, each with the conditions under which it would be considered refuted. Three domains are used:

- **Mathematical** — a statement with a written proof in [docs/WRITEUP.md](docs/WRITEUP.md). Refuted by an error in the proof or a counterexample.
- **Simulation** — a statement about what the model does, supported by runs of the scripts in `src/`. Refuted by reruns.
- **Empirical** — a statement about the historical record. Refuted by data.

No claim here has been reviewed by anyone outside the sessions that produced it (AV-007). "Supported" means supported by the evidence listed and nothing stronger. On 2026-12-01 every simulation claim was rerun over 10 seeds against its falsification conditions (F-012; `src/multiseed.py`, `results/multiseed_*`); figures cited from the write-up alone may still come from single runs (AV-001).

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

**Current evidence.** Proof in the write-up. Simulated mean lifetimes agree: `src/lemma1.py`, 150,000 founders per value (`results/lemma1.txt`), all within 1.1 standard errors of the root. The lifetime equation and its threshold appear earlier in Fayolle, Krikun and Lasgouttes (arXiv:1207.3664); this is a rediscovery, not a new result.

**Reversal conditions.** Refuted if either condition fires.

### C-004 The finite one-dependency society settles at N = eν
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, C-003, RM-P2

**Statement.** The full finite model with k = 1 and constrained retirement settles at N/ν = e and leaf fraction 1/e, as the mean-field theorem predicts.

**Falsification conditions.** A run of `src/constrained.py` or `src/core.py` at ν ≥ 2000, equilibrated for at least 500 time units, with N/ν outside 2.72 ± 0.05 or leaf fraction outside 0.368 ± 0.01.

**Current evidence.** 10 seeds at ν = 2000, averaged over t = 2,000 to 4,000 (`results/multiseed_core.txt`): N/ν = 2.712 (sd 0.016, range 2.674–2.732), leaf fraction 0.370 (sd 0.002); no seed outside the bounds. An earlier table showing a multiple of about 2.5 came from runs that had not equilibrated and was corrected (AV-005).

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
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, C-006, RM-P1, RM-P2

**Statement.** The full finite model under rule R(k) and constrained retirement settles at N = keν with leaf fraction 1/(ke), so its effective load factor is keρ. Theorem 6 gives this as a lower bound; the conjecture is that the core erodes above that size, making it exact.

**Falsification conditions.** A run of `src/core.py` or `src/core3.py` with k = 2 or 3 at ν ≥ 2000, equilibrated for at least 1,000 time units, with N/(keν) outside 1 ± 0.03.

**Current evidence.** 10 seeds at ν = 2000, averaged over t = 2,000 to 4,000 (`results/multiseed_core.txt`): N/(keν) = 0.994 for k = 2 (range 0.982–1.003) and 0.992 for k = 3 (range 0.984–0.996); no seed outside 1 ± 0.03. Both were still rising slowly (from 5.365 and 8.050 times ν over t = 1,000 to 2,000), so the approach is slow (AV-005). Supported as a simulation result; there is still no proof of erosion (RM-P1).

**Reversal conditions.** Refuted if the condition fires. Promoted to Supported (Mathematical) if RM-P1 is proved.

### C-008 The core is frozen, old and fragile (Conjecture 4)
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-001, F-004, AV-001

**Statement.** For k ≥ 2 the core consists mostly of founders and early institutions and does not turn over; between 5 and 27 random failures with cascade remove 60% to 100% of the society.

**Falsification conditions.** Across 10 or more seeds at ν ≥ 300, (a) the median age of core institutions is less than half the age of the society, or (b) 30 random failures remove less than half the society on average.

**Current evidence.** 10 seeds at ν = 300 to t = 2,400 (`results/multiseed_structure.txt`), the core taken as institutions older than 100: it holds 56% of the society for k = 2 and 70% for k = 3, with median age 2,393 in both, against a society aged 2,400. Thirty random failures with cascade removed 95% (k = 2, minimum 85%) and 100% (k = 3) of the society. Neither condition fired.

**Reversal conditions.** Refuted if either condition fires.

### C-009 A shock reopens the lock-in window
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-004, C-005

**Statement.** After a shock that takes the society well below its natural size, institutions created during the recovery are locked in at a far higher rate than those created at equilibrium, and become the new core.

**Falsification conditions.** Across 10 or more seeds of `src/shock.py`, the survival of the recovery cohort at a fixed age is not higher than that of the equilibrium cohort.

**Current evidence.** 10 seeds of `src/shock.py` at ν = 1000 (`results/multiseed_shock.txt`): a 20-unit cohort created at equilibrium has 0.020ν (k = 2) and 0.021ν (k = 3) alive 300 later; one created just after a 50% or 90% shock has 0.67ν to 3.45ν, an increase of 1.7 to 4.5 standard deviations of the per-seed difference. `results/s*.txt` holds the original single runs. This is what Theorem 5 predicts, since a rises as N falls.

**Reversal conditions.** Refuted if the condition fires.

### Collapse from within

### C-010 The model produces its own cycles of growth and collapse
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-002, MODEL.md Definition 12

**Statement.** With a budget below the natural size and the harsh failure rule, the society repeatedly grows, is pulled back by crises, and suffers major collapses (losses of 50% or more) without any outside shock.

**Falsification conditions.** `src/cycles.py` with k ≥ 2 and a budget of 0.85 times natural size run for 30,000 time units shows no major collapse in any of 10 seeds.

**Current evidence.** 10 seeds at budget 0.85 keν, ν = 300, 30,000 time units (`results/multiseed_cycles.txt`): 366 to 397 major collapses per seed for k = 2 (mean gap 78, sd 2) and 250 to 289 for k = 3 (mean gap 112, sd 4). Original runs: `results/c*.txt`, `results/l*.txt`, `results/gaps_harsh_k3.json`.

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

**Falsification conditions.** (a) On the study's exact subsets (324 and 291) the law is worse than the study's saturating-hazard curve by more than 4 AIC units. (Cannot be checked from the published files, which do not contain those subsets: D-027.) (b) A hand-coded or enlarged dataset of comparable quality on which it is worse than constant risk. (c) The difference in k between the datasets is shown not to arise from how they record short-lived polities, and no other account is found: the law then has no consistent parameter and the claim is withdrawn.

**Current evidence.** `src/lifespans.py` (`results/hist_lifespans.txt`) regenerates the MOROS 321 and Seshat 287 tables of the write-up: model comparison, fitted values, risk by age and the comparison with simulated lifespans. Until 2026-12-01 this entry cited `src/rawfit.py`, which fits all 468 MOROS states and Seshat but never selects the 321; the MOROS 321 analysis had been run inline (IMP-002). Our subsets differ from the study's by three and four states (AV-003). The study's own curve was refitted and matches its published parameters. With equal rates and k = 2 the law is identical to the recording-bias model of Wand (2024), so a good fit does not single out our mechanism (AV-002). The datasets disagree on k.

**Reversal conditions.** Refuted or withdrawn as stated above.

### C-013 The Chinese states follow the calendar, not their age
**Status:** Supported
**Domain:** Empirical
**Authors:** Shane Hartley, Claude
**Related:** F-009, C-012, C-023, RM-W2, RM-D5, IMP-002

**Statement.** The 147 Chinese states in MOROS cannot be described by any law in which risk depends on age alone. Their risk was 0.25 endings per 1,000 state-years in the Western Zhou and 4.4 in the Spring and Autumn period, while 82 of them were the same age.

**Falsification conditions.** A recount from the MOROS file giving risks in the two eras within a factor of three of one another.

**Current evidence.** `src/eras.py` (`results/hist_eras.txt`) reproduces the era table and the founding cohort (82 states formed 1100 to 1000 BCE; 76, 17 and 2 left at 771, 476 and 221 BCE) exactly. The write-up's table omits Qin-Han (221 BCE to 220 CE: 3 states alive at the start, 3 endings, 6.4 per 1,000 state-years). This is a failure of the soft-rule law on these states and is recorded as one.

**Reversal conditions.** Refuted if the condition fires.

### C-014 Internal collapse has constant risk; the risk of conquest rises with age
**Status:** Proposed
**Domain:** Empirical
**Authors:** Shane Hartley, Claude
**Related:** F-009, AV-006, RM-D3, IMP-002

**Statement.** Among the 321 MOROS states, endings recorded as internal have a Weibull shape of 0.91 (95% interval 0.75–1.10), consistent with constant risk; endings recorded as external have shape 1.57 (1.38–1.76), with risk about tripling over the first 300 years. A constant background risk plus the soft rule (Proposition 5) fits all MOROS subsets within 0.9 AIC units of the best curve.

**Falsification conditions.** After hand-coding of causes (RM-D3), (a) the interval for the external shape includes 1, or (b) the interval for the internal shape excludes 1.

**Current evidence.** Keyword classification of free-text causes; 118 of 321 states unclassified in the original analysis. The keyword lists were not saved. `src/causes.py` (`results/hist_causes.txt`) uses lists reconstructed from the write-up's description: 123 external and 68 internal endings (against 134 and 69), with shapes 1.53 (1.34–1.74) and 0.95 (0.77–1.15). The conclusion is the same: the external interval excludes 1 and the internal one includes it. `src/prop5.py` (`results/hist_prop5.txt`) reproduces the Proposition 5 fit (MOROS 321: q = 0.71 per 1,000 years, r = 0.0053, ΔAIC 0.0; MOROS 468: 2.33, 0.0033, ΔAIC 1.0 against 0.9 reported; Seshat: 0.17, 0.0104 against 0.0105, ΔAIC 1.6). The record names the final blow, which may bias the split. Held at Proposed until the causes are hand-coded.

**Reversal conditions.** Refuted if either condition fires.

### A world of states

### C-015 A world of competing states reproduces the lifespan distribution and both kinds of ending
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-008, D-007, AV-002, C-023

**Statement.** The world model (Definition 14) with k = 4, r = 0.0015, a = 0.002, q = 0.0014 gives lifespans within a Kolmogorov–Smirnov distance of 0.031 of the 321 MOROS states, with constant-risk internal endings and age-rising conquest, and with empires that take about 1,000 years to form and then fragment.

**Falsification conditions.** (a) Parameters fitted to a random half of the states give a KS distance above 0.10 on the other half. (b) With the fitted parameters, the Weibull shape of simulated conquests does not exceed 1.2.

**Current evidence.** `src/worldfit.py`, `src/worldrun.py`, `results/worldfit.json`. Four parameters were chosen by grid search to match eight summary numbers from the same 321 states (risk and conquest share in four age bands). The lifespan distribution was not fitted directly, but it is not independent of those numbers, and no held-out test had been run (AV-002). Values of k from 3 to 6 fit nearly as well when kr is near 0.006. Held-out test, 2026-12-01 (`results/multiseed_world.txt`): the grid search rerun on a random half of the 321 states (160, split seed 2026; conquest shares from the reconstructed keyword lists of `src/causes.py`) chose the same parameters, and simulated lifespans differ from the other half's 157 completed lifespans by a KS distance of 0.044, against the limit of 0.10. The conquest Weibull shape at the fitted parameters is 1.62 (sd 0.02) over 10 seeds. Neither condition fired. The half fit landing on the full-data values suggests the grid is coarse, so the held-out test is weaker than it looks.

**Reversal conditions.** Refuted if either condition fires.

### Resources, technology, culture

### C-017 Technology helps only if growth does not absorb it
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, D-008, BUG-002, AV-001

**Statement.** Budget-raising technology lowers the collapse rate only when the growth response ε is below 1. At ε = 1 the society grows into the new headroom and collapses as often as before.

**Falsification conditions.** Across 10 or more seeds of `src/res3.py`, the collapse rate at ε = 1 with technology is lower than without it by more than the spread between seeds; or the rate at ε = 0.5 is not lower.

**Current evidence.** 10 seeds of `src/res3.py` (`results/multiseed_tech.txt`), majors per 1,000 time units against 6.97 (sd 0.83) without technology: at ε = 0.5, 4.37 (b = 2) and 1.05 (b = 5); at ε = 1, 7.07 and 6.71, no reduction beyond the spread. `results/e3b.txt` holds the original single runs. The growth response is imposed, not derived (RM-M8).

**Reversal conditions.** Refuted if the condition fires.

### C-028 Steady depletion acts as a lower budget
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, C-016, C-022, D-021, AV-001

**Statement.** A steadily drawn-down resource changes the collapse rate as an equivalent reduction of the budget would, and no more. Stated on 2026-12-01 as the depletion half of C-016, which predicted it before the multi-seed run.

**Falsification conditions.** Across 10 or more seeds of `src/res.py`, the collapse rate under depletion differs from that at a fixed budget set at the same mean stock by more than the spread between seeds (the larger of the two standard deviations).

**Current evidence.** `src/multiseed.py deplete` (`results/multiseed_deplete.txt`): k = 1 and 3, d/g = 0.3 and 0.5, g = 0.005, pristine budget 1.3 natural size. Differences of −0.47 to +0.18 major collapses per 1,000 time units, all within spreads of 0.66 to 1.73. Related finding, not a prediction: under unsustainable draw a store of 1 to 20 time units of upkeep cuts major collapses by 23% to 34% (C-016).

**Reversal conditions.** Refuted if the condition fires on a rerun or a larger set of settings.

### C-029 Under the soft rule, renewing foundations cuts collapse by over 90%
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude (drafted 2026-12-01)
**Related:** F-006, C-018, D-021, AV-001

**Origin.** Restates part (c) of C-018, which said 3% renewal ends collapse; over 10 seeds it left 2 major collapses in 300,000 time units. To be tested on seeds not yet used.

**Setting.** `src/culture_soft.py`: k = 3, soft rule (m = 3), natural size 300, budget 0.8 natural size, retirement 1, adoption 5%, ε = 0.5, no repair, 30,000 time units. Renewal 0 and 3%. Seeds 11 to 30.

**Statement.** Founding 3% of new institutions with no supports cuts the rate of major collapse by more than 90% against no renewal.

**Falsification conditions.** The mean rate at 3% renewal is above 10% of the mean rate without renewal.

**Current evidence.** `src/multiseed.py c029`, seeds 11 to 30 (`results/multiseed_c029.txt` and `.json`): 1.366 major collapses per 1,000 time units without renewal (sd 0.184) and 0.0068 with 3% renewal (sd 0.014; 4 collapses in 600,000 time units), a ratio of 0.005, a reduction of 99.5%. The condition did not fire. On seeds 1 to 10 the reduction was also over 99% (C-018).

**Reversal conditions.** Refuted if the condition fires.

### C-032 Under a lag with an unpayable deficit shed at once, a loosely connected society overshoots once and is held in a poverty trap; an interdependent one resists
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-019, C-030, C-031, BUG-003, D-024

**Origin.** Restates what C-030 (seeds 1 to 10) and C-031 (seeds 11 to 20) showed under the deficit rules, including the trap that C-031 did not predict, for a test on seeds not yet used. If it holds, it reopens C-019 for k = 1.

**Setting.** As C-031 (`src/engine.py`, `deficit = 1`, `pay_floor = 0.05`, d/g = 0.3, constant draw, natural size 600, pristine budget 1.3, g = 0.05, harsh rule, 8,000 time units), with k = 1 and 3 and lags of 20, 100 and 500. Seeds 21 to 30.

**Statement.**
1. *Overshoot.* For k = 1 at every lag tested, the society runs its stock below 0.05.
2. *Trap.* Having done so, it does not recover: the stock does not return above 0.5 for the rest of the run, and the society averages under 0.2 of its natural size over the last 2,000 time units.
3. *Resistance.* For k = 3 at lags of 20 and 100, the stock does not fall below 0.3.

**Falsification conditions.** Over seeds 21 to 30: (a) for k = 1 at any lag, fewer than 9 of 10 seeds bring the stock below 0.05; (b) any k = 1 seed that does so later has the stock above 0.5, or averages 0.2 or more of its natural size over the last 2,000 time units; (c) for k = 3 at lag 20 or 100, more than 1 of 10 seeds brings the stock below 0.3.

**Measures.** Stock below 0.05 is checked over the whole run; stock above 0.5 after the first fall below 0.05; size averaged over samples with t > 6,000; stock below 0.3 after the burn-in of 500. Script: `src/lagfix2.py --c032`.

**Current evidence.** `src/lagfix2.py --c032`, seeds 21 to 30 (`results/c032.txt` and `.json`). No condition fired. For k = 1, all 10 seeds at each of the lags 20, 100 and 500 ran the stock below 0.05; none recovered above 0.5; the society averaged 0.109 to 0.111 of its natural size over the last 2,000 time units (largest 0.114). For k = 3 no seed fell below 0.3 at any lag; the lowest stock averaged 0.62, 0.57 and 0.40 at lags 20, 100 and 500, and the society averaged 0.74 to 0.76 of its natural size. Earlier, on seeds 1 to 20: overshoot in 20 of 20 k = 1 seeds at each lag; the trap in all 10 seeds of C-031 (not measured in C-030, where there was no instant shedding); k = 3 never below 0.58 at lags 20 and 100.

**Reversal conditions.** Refuted if any condition fires. The trap depends on arrivals continuing at a fixed rate whatever the budget: with arrivals tied to the budget the same society never falls into it, even when in deficit nearly all the time (C-034, C-035). It is a consequence of the assumption that problems keep coming whatever a society can afford (RM-M14), not of interdependence.

### C-033 Without the floors of pop.py, a society past the stability line disappears for good; inside it, nothing changes
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-020, C-021, BUG-004, D-022, D-026, F-007, F-013, AV-011

**Origin.** BUG-004: `pop.py` holds the population, stock and capacity above floors and caps the rate of decline, so after a collapse the stock sits at 0.01 and the society survives at 10% to 20% of its natural size, which the equations do not allow. The engine's floor-free mode (`population=dict(..., floors=False)`) now integrates the equations as they stand: an exact logistic step for the population, the stock stopped only at zero. This claim states what the fix should change and what it should not. One smoke run on seed 99, not used below, showed the expected behaviour in a steady and a boom-and-bust regime.

**Setting.** `src/engine.py`, Definition 19 with institutions: natural size 600, budget 1.2 times natural size at equilibrium, g = 0.10, γ = 0, harsh rule, 9,000 time units, burn-in 1,000. The four regimes of `pop.py A`: steady (r = 0.05, d = 0.03), damped (0.05, 0.06), boom and bust (0.02, 0.08) and strong boom and bust (0.01, 0.09); k = 1 and 3. Harvest failures as C-021: steady regime, a loss of 50% of the stock on average every 200 time units, k = 1 and 3, with and without floors. Seeds 1 to 10.

**Statement.**
1. *Inside the stability line nothing changes.* In the steady and damped regimes the population settles at its equilibrium, and there are no major collapses, as with the floors.
2. *Past the line the collapse is total and permanent.* In both boom-and-bust regimes the stock reaches zero and stays there, and the population and the society fall to zero and stay there. With the floors the society survives at 10% to 20%.
3. *The floors barely affect harvest failures.* In the steady regime with harvest failures, the rate of major collapse is the same with and without floors, for each k.

**Falsification conditions.** Over seeds 1 to 10:
(a) Steady or damped regime, either k: any seed in which the mean of p / p_eq over t > 1,000 differs from 1 by more than 0.02, or any major collapse after the burn-in.
(b) Either boom-and-bust regime, either k: any seed that ends (t = 9,000) with the stock above zero, the population above zero, or any institution alive.
(c) Harvest failures: for k = 1 or k = 3, the mean rate of major collapse without floors differs from that with floors by more than the spread between seeds (the larger of the two standard deviations).

**Measures.** From the series sampled every 2 time units: p / p_eq averaged over t > 1,000; the final sample (t close to 9,000) for (b); major collapses after the burn-in, per 1,000 time units. Script: `src/popfix.py`.

**Current evidence.** `src/popfix.py`, seeds 1 to 10, CPython (`results/popfix.txt` and `.json`). No condition fired. (a) In the steady and damped regimes p / p_eq averaged 1.0000 in every seed for both k, with no major collapse. (b) In both boom-and-bust regimes every seed, for both k, ended with stock, population and institutions at exactly zero; the collapse came before the burn-in. (c) With harvest failures, k = 1 had 0.150 major collapses per 1,000 time units with and without floors; k = 3 had 1.100 with floors and 0.838 without, a difference of 0.263 within the spread of 0.327 (about two standard errors, so the floors may inflate collapses there slightly). Without floors k = 3 still collapses about 5.6 times as often as k = 1 (C-021).

**Reversal conditions.** Refuted if any condition fires. If (a) and (c) hold and (b) fires only because a remnant survives, record how; BUG-004 is fixed if the floor-free mode follows the equations, which (b) tests.

### C-034 With new problems arriving in proportion to the budget, the lag no longer gives overshoot or a poverty trap
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (design chosen: arm A of the arrivals test; reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-032, C-031, C-035, BUG-003, D-024, RM-M14

**Origin.** C-032 found that under a lag with an unpayable deficit shed at once, a society with k = 1 overshoots its resource and is then held in a poverty trap, because new problems keep arriving at the full rate however poor it is. This claim tests whether the trap comes from that fixed arrival rate, by changing only the arrival rule: arm A of the author's design; arm B (the full population model) follows if this holds.

**Setting.** As C-032 (`src/engine.py`, `deficit = 1`, `pay_floor = 0.05`, d/g = 0.3, constant draw, natural size 600, pristine budget 1.3, g = 0.05, harsh rule, 8,000 time units, burn-in 500, sampled every 2), with growth response `eps = 1`: the arrival rate is multiplied by the budget over the pristine budget, here the stock. k = 1 and 3; lag none, 20, 100 and 500. Seeds 31 to 40, none used before.

**Statement.**
1. *No overshoot.* With arrivals falling as the stock falls, the society's natural size moves with its budget and stays about 30% below it, so deficits are rare and the stock is not run down, for either k at any lag.
2. *No trap.* No society is held at a small size.
3. *The lag stops mattering.* The society's size is much the same at every lag as with no lag.

**Falsification conditions.** Over seeds 31 to 40:
(a) For k = 1 at a lag of 20, 100 or 500, any seed brings the stock below 0.05.
(b) For either k at any lag, any seed brings the stock below 0.5 after the burn-in.
(c) For either k, the mean size over t > 6,000 at any lag differs from the no-lag value by more than 0.05 of the natural size.

**Measures.** Stock below 0.05 checked over the whole run; lowest stock after the burn-in; size averaged over samples with t > 6,000. Script: `src/lagfix2.py --c034`.

**Current evidence.** `src/lagfix2.py --c034`, seeds 31 to 40 (`results/c034.txt` and `.json`). No condition fired: no seed brought the stock below 0.05 or 0.5 (lowest 0.672); size over t > 6,000 was 0.698 (k = 1) and 0.679 (k = 3) of the natural size at every lag. **Caveat: the claim holds vacuously.** The results are identical at every lag because the society was never over budget: a diagnostic on seed 31 at lag 100 found no crisis and no sample over budget for either k (largest size 0.92 of the budget for k = 1, 0.88 for k = 3). With arrivals tied to the budget, the 30% headroom moves with the stock, so the lag, deficit and instant-shedding rules are never exercised. This shows the society cannot get into the trap here, not that it escapes it once in deficit; C-035 tests that.

**Reversal conditions.** Refuted if any condition fires. If it holds, the trap of C-032 is attributed to the fixed arrival rate, and arm B tests it with the full population model.

### C-035 With arrivals tied to the budget, a society in chronic deficit settles at a lower stock instead of falling into a poverty trap
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-032, C-034, BUG-003, D-024, RM-M14

**Origin.** C-034 held only because its society never fell into deficit (30% headroom that moved with the stock). This claim puts the pristine budget below the natural size, so that a society whose arrivals follow its means is in deficit all the time, and asks whether it is pulled into the trap of C-032 or settles.

**Reasoning.** With arrivals proportional to the stock ρ, the natural size is about ρN₀ and the budget 0.85ρN₀. Under a long lag the society runs about 15% over budget, the deficit adds about 0.15dρ to the draw, and the stock settles where g(1 − ρ) = 1.15d, ρ ≈ 0.66, against about 0.76 with no lag (where the society is held at its budget). Every term scales with ρ, so at a low stock regrowth (gρ) exceeds the draw (1.15dρ): the stock cannot be held near zero.

**Setting.** As C-034 (`src/engine.py`, `eps = 1`, `deficit = 1`, `pay_floor = 0.05`, d/g = 0.3, constant draw, natural size 600, g = 0.05, harsh rule, 8,000 time units, burn-in 500, sampled every 2), with pristine budget 0.85 of the natural size. k = 1 and 3; lag none, 20, 100 and 500. Seeds 41 to 50.

**Statement.**
1. *No trap.* No society runs its stock down to the threshold at which it can no longer pay.
2. *A lower stable stock.* The stock stays well above zero throughout.
3. *The deficit costs something.* With a long lag the stock settles lower than with no lag.

**Falsification conditions.** Over seeds 41 to 50:
(a) Any seed, either k, any lag, brings the stock below 0.05.
(b) Any seed brings the stock below 0.5 after the burn-in.
(c) For k = 1 at a lag of 500, the mean stock over t > 6,000 is not lower than the no-lag mean by more than 0.03.

**Measures.** Stock below 0.05 checked over the whole run; lowest stock after the burn-in; stock averaged over samples with t > 6,000. Also reported, not tested: share of samples over budget and number of crises. Script: `src/lagfix2.py --c035`.

**Current evidence.** `src/lagfix2.py --c035`, seeds 41 to 50 (`results/c035.txt` and `.json`). No condition fired, and the deficit was exercised: for k = 1 the society was over budget 75%, 91% and 97% of the time at lags 20, 100 and 500. No seed brought the stock below 0.05 or 0.5 (lowest 0.626). The stock over t > 6,000 fell with the lag: k = 1, 0.767 with no lag, 0.726, 0.696 and 0.672; k = 3, 0.787 to 0.745. The reasoning above predicted about 0.76 and 0.66 for k = 1.

**Reversal conditions.** Refuted if any condition fires. Holding, it attributes the trap of C-032 to the fixed arrival rate; arm B (the full population model) is C-036.

### C-036 In the population model a lagged deficit raises the effective draw: it lowers a stable equilibrium, and near the stability line tips the society into total collapse, not a trap
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (arm B of the arrivals test; reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-020, C-032, C-033, C-035, BUG-003, BUG-004, D-024, D-026

**Origin.** Arm B of the author's design: the trap of C-032 needs arrivals fixed whatever the society can afford (C-034, C-035). Here arrivals and budget follow a population with its own momentum (Definition 19, no floors: C-033), with the lag, the deficit and instant shedding below a stock of 0.05. The question is whether the population's momentum brings a trap back.

**Rule.** In the population model institutions do not draw on the stock, so the deficit is costed as the people needed to fund it: each institution over budget adds κ·d·p_eq/(hN₀) to the draw (engine option `deficit` with `population`).

**Reasoning.** Arrivals and budget are both proportional to p, so under a long lag the society runs about (1 − h)/h over budget, and the deficit raises the effective draw per person from d to d′ = d(1 + κ(1 − h)/h); with h = 0.85 and κ = 1, d′ = 1.176d. The equilibrium becomes p = ρ = 1 − d′/g, and Proposition 7's stability line applies to d′. The deficit stops when the stock falls below 0.05, but by then a population with momentum is well above what the stock supports, so the stock goes to zero as in C-033.

**Setting.** `src/engine.py`, population model without floors, budget h = 0.85 of the natural size at equilibrium, g = 0.10, γ = 0, `deficit = 1`, `pay_floor = 0.05`, harsh rule, 9,000 time units, burn-in 1,000, sampled every 2. Regimes: steady (r = 0.05, d = 0.03), damped (0.05, 0.06), and tipping (0.05, 0.065), which is stable with d (2d = 0.13 < r + g = 0.15) but not with d′ (2d′ = 0.153). k = 1 and 3; lag none, 20, 100 and 500. Seeds 51 to 60.

**Statement.**
1. *No trap.* No society is held at a small size with its stock near the threshold.
2. *A lower equilibrium.* In the steady and damped regimes with a long lag, the stock settles near 1 − d′/g (0.647 and 0.294), below its no-lag level (0.70 and 0.40).
3. *Tipping.* In the tipping regime the society settles with no lag, but with a long lag it overshoots and collapses totally: stock, population and institutions all reach zero.

**Falsification conditions.** Over seeds 51 to 60, for k = 1 (k = 3 reported):
(a) In any regime at any lag, any seed whose stock averages between 0 and 0.1 over t > 6,000 while its population is above zero.
(b) Steady or damped regime, lag 500: the mean stock over t > 6,000 is not below the no-lag mean, or differs from 1 − d′/g by more than 0.05.
(c) Tipping regime: with no lag any seed ends (t = 9,000) with the stock at zero; or at lag 500 fewer than 8 of 10 seeds end with stock, population and institutions all at zero.

**Measures.** Stock and population averaged over samples with t > 6,000; the final sample for (c). Script: `src/popdeficit.py`.

**Current evidence.** `src/popdeficit.py`, seeds 51 to 60, CPython (`results/popdeficit.txt` and `.json`). No condition fired. (a) No seed was trapped in any regime at any lag. (b) For k = 1 the stock over t > 6,000 fell with the lag: steady 0.700 (no lag), 0.685, 0.670, 0.658 against 0.647 predicted; damped 0.400, 0.370, 0.338, 0.317 against 0.294. (c) Tipping regime: 0.350 with no lag and no seed at zero; at lag 100 one seed of 10 collapsed totally; at lag 500 all 10 ended with stock, population and institutions at zero. For k = 3 the lag barely mattered: the stock fell by at most 0.021 and no seed collapsed, because its cascades keep it near its budget.

**Reversal conditions.** Refuted if any condition fires. If (a) holds the trap does not come back with population momentum; (b) and (c) test the effective-draw reasoning.

### Population

### C-020 Past a stability line the population destroys its resource for good (Proposition 7)
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley, Claude
**Related:** F-007, BUG-004, D-009

**Statement.** The population equations of Definition 19 have the equilibrium p = ρ = 1 − d/g, stable if and only if d < g and 2d < r + g. Beyond the line the population overshoots and the resource collapses and does not recover.

**Falsification conditions.** (a) An error in the linear stability calculation. (b) Numerical integration without floors showing recovery of the resource beyond the line.

**Current evidence.** Proof in the write-up. `src/pop.py` agrees but uses floors that distort the collapsed state (BUG-004); with institutions included and no floors, the society past the line ends at exactly zero in every seed (C-033); permanence of the bare equations is confirmed by `src/popfree.py` (`results/hist_popfree.txt`), which integrates the equations with no floors: the three cases beyond the line exhaust the resource in finite time, and the peaks match the write-up (1.03, 1.39, 1.36, 2.10, 3.53) for any starting population tried.

**Reversal conditions.** Refuted if either condition fires.

### C-021 Sudden harvest failures hit the interdependent society harder
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-007, C-022, AV-001

**Statement.** Random harvest failures of the same size and frequency cause about three times as many major collapses with k = 3 as with k = 1.

**Falsification conditions.** Across 10 or more seeds of `src/pop.py`, the ratio of major-collapse rates between k = 3 and k = 1 has an interval that includes 1.

**Current evidence.** 10 seeds of `src/pop.py`, steady regime, harvest failures every 200 time units on average (`results/multiseed_harvest.txt`): the ratio of major-collapse rates for k = 3 to k = 1 is 5.9 (95% bootstrap interval 3.8–12.3) at a 50% loss and 2.7 (2.3–3.3) at 70%. At a 30% loss k = 1 had no major collapse and k = 3 had 0.09 per 1,000, so no ratio is defined. The populations still use the floors of BUG-004, which matter little in this steady regime.

**Reversal conditions.** Refuted if the condition fires.

### Irreversible losses

Predictions for roadmap avenue RM-M4, each recorded before the run that tests it. C-025 and C-026 were drafted by Claude on 2026-12-01, revised after review by the author and run the same day; C-025 was refuted, and so was C-027, which arose from it. Both are under Withdrawn / refuted claims.

### C-026 A resource that does not regrow gives a slow decline, not a cliff
**Status:** Supported
**Domain:** Simulation
**Authors:** Shane Hartley (review), Claude (drafted and revised 2026-12-01)
**Related:** RM-M4, C-016, C-020, F-005, MODEL.md Definition 15

**Setting.** Definition 15 as in `src/res.py`, with no regrowth (g = 0) and draw proportional to size: natural size N₀ = 600, pristine budget B = 1.3 times N₀, d = 0.005, k = 1 and k = 3, harsh failure rule. The stock is held at 1 for 1,000 time units so that the society settles at its natural size, and depletion starts at t₀ = 1,000.

**Statement.**
1. *First phase.* While the society is at its natural size the stock falls as e^(−d(t − t₀)), so the budget meets the natural size at t₁ ≈ t₀ + ln(B)/d ≈ t₀ + 52.
2. *Decline.* From t₁ crises hold the society at a roughly constant share β of its budget, measured as the time average of size over budget after t₁. Then dρ/dt = −dβBρ², and the size declines hyperbolically as βN₀/(1 + dβ(t − t₁)), halving roughly every 1/(dβ). There is no single permanent collapse as in Proposition 7.
3. *More frequent collapses.* As the budget falls further below the natural size, major collapses become more frequent.

**Falsification conditions.** Across 10 or more seeds for each k: (a) the measured t₁ − t₀ differs from ln(B)/d by more than 15%; (b) the time-averaged size over any window of length 1/(2d) between t₁ and t₁ + 3/d differs from βN₀/(1 + dβ(t − t₁)) by more than 15%; (c) the rate of major collapse in the second interval of length 1/d after t₁ is not higher than in the first by more than the spread between seeds. Conditions (a) and (b) compare the mean over seeds (of t₁ − t₀, of β and of each window's size) with the prediction. For (c) the two intervals come from the same runs, so the comparison is paired: the condition fires unless the mean of the per-seed increase exceeds its standard deviation across seeds.

**Current evidence.** `src/irrev_res.py`, 10 seeds for each k, `results/irrev_res.txt` and `.json`. No condition fired. (a) t₁ − t₀ was 53.9 for k = 1 and 55.9 for k = 3 against 52.5 (+2.7%, +6.5%). (b) β was 0.880 and 0.766 (across-seed sd 0.007), and the size in every window stayed within 3.2% (k = 1) and 7.7% (k = 3) of the hyperbolic curve; the largest deviation, in the first window for k = 3, probably reflects that society having settled only to 0.96 of its natural size by t₀. (c) The rate of major collapse rose from 0.045 to 0.139 per time unit for k = 1 and from 0.032 to 0.102 for k = 3, increases of 4 to 5 standard deviations. The decline law assumes β constant; agreement within 8% suggests it nearly is over three 1/d.

**Reversal conditions.** Refuted if any condition fires.

## Withdrawn / refuted claims

Predictions made before a run and contradicted by it. Recorded in D-015, D-019, D-020, D-021, D-023 and D-024.

### C-031 If a lagged deficit is paid from the resource and shed at once when it cannot be paid, unsustainable use under long lags gives repeated overshoot and collapse
**Status:** Refuted (2026-12-07)
**Domain:** Simulation
**Authors:** Shane Hartley (rule and threshold chosen; reviewed and approved 2026-12-07), Claude (drafted)
**Related:** C-019, C-030, C-032, BUG-003, D-023, D-024, F-013

**Origin.** C-030 showed that charging a lagged deficit to the resource does not remove BUG-003: once the stock is gone the cost stops (D-023). The author chose the next fix: the lag holds only while the deficit can be paid; once the stock is below 0.05 it cannot, and the society sheds to its budget at once. This claim states what that rule should do, and also tests on fresh seeds the unpredicted finding of C-030 that the society with k = 1 overshoots at a lag of 20.

**Setting.** As C-030 (`src/engine.py`, natural size 600, pristine budget 1.3 natural size, g = 0.05, constant draw, harsh rule, 8,000 time units, burn-in 500, series sampled every 2 time units), with `deficit = 1` and `pay_floor = 0.05`. Draw d/g = 0.2 and 0.3; k = 1 and 3; lag none, 2, 20, 100 and 500. Seeds 11 to 20, none of which was used for C-030.

**Statement.**
1. *The defect is gone.* No society sits over budget once its stock is below 0.05.
2. *Very short lags change nothing.* At a lag of 2 the lowest stock is as without a lag.
3. *The loosely connected society overshoots, repeatedly.* For k = 1 with unsustainable draw and lags of 20 or more, the society runs its stock below 0.05, collapses to its budget, regrows as the stock recovers, and does so again: repeated cycles of overshoot and collapse.
4. *The interdependent society resists at moderate lags.* For k = 3 with unsustainable draw and lags of 20 and 100, cascades keep the society near its budget, and the stock does not fall far.
5. *Sustainable draw is safe at any lag.*

**Falsification conditions.** Over seeds 11 to 20:
(a) In any setting, two consecutive samples both have the stock below 0.05 and a size above 0.1 of the natural size. (Two, because the engine records a sample before that step's shedding, so a single sample can catch the moment between the stock falling below 0.05 and the shedding it triggers.)
(b) At a lag of 2, the mean lowest stock differs from the no-lag value by more than 0.05, in any setting.
(c) For k = 1, d/g = 0.3 and each of the lags 20, 100 and 500: fewer than half the seeds bring the stock below 0.05, or fewer than half of the seeds that do show at least 3 cycles. A cycle is the stock falling below 0.05 after having been above 0.5 (the first fall counts, since the stock starts at 1).
(d) For k = 3, d/g = 0.3 and lags of 20 and 100: more than 2 of the 10 seeds bring the stock below 0.3.
(e) For d/g = 0.2: any seed at any lag brings the stock below 0.5.

**Current evidence.** Fired on (a) and (c). `src/lagfix2.py`, seeds 11 to 20 (`results/lagfix2.txt` and `.json`).
(a) fired as written: 8 to 13 pairs of consecutive samples per long-lag k = 1 setting, and 1 for k = 3 at lag 500, show the stock below 0.05 and the society above 0.1 of its natural size. A diagnostic run after the event (not part of the test) found the society over budget after shedding in none of about 220,000 steps with the stock below 0.05, in 9 runs (k = 1 at lags 20 and 500, k = 3 at lag 500, seeds 11 to 13). The breaches are samples taken before a step's shedding, made frequent by the behaviour below; the defect is gone.
(b), (d) and (e) held: at a lag of 2 the lowest stock is within 0.03 of the no-lag value; for k = 3 at lags of 20 and 100 the stock never fell below 0.58; with sustainable draw it never fell below 0.64.
(c) fired: for k = 1 with unsustainable draw and lags of 20 or more, all 10 seeds ran the stock below 0.05, as C-030 found on seeds 1 to 10, but each did so once. The society did not regrow: it stayed at about 0.11 of its natural size with the stock pinned at 0.05, crossing the threshold constantly (about 16,500 major collapses per run). Arrivals continue at the full rate however small the budget, so any growth puts it over budget again, the deficit pushes the stock back below 0.05, and it sheds at once. This poverty trap was not predicted. Recorded in D-024.

**Reversal conditions.** None. BUG-003 is recorded as fixed on the diagnostic and a direct test (D-024). The overshoot and trap for k = 1 and the resistance of k = 3 are restated as C-032 for a test on fresh seeds.

### C-030 When a lagged deficit draws down the resource, long lags give overshoot and collapse; short lags change nothing
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley (rule chosen, reviewed and approved 2026-12-01), Claude (drafted)
**Related:** C-019, BUG-003, D-022, D-023, F-013, AV-011

**Origin.** C-019 (a lag produces overshoot) was refuted under a lag rule in which being over budget cost nothing (BUG-003): with the resource destroyed, the society sat at 70% to 90% of its natural size, far over budget, indefinitely. The fix chosen by the author makes the deficit draw down the resource. This claim reopens C-019 under that rule, as C-019's reversal condition allows.

**Setting.** `src/engine.py` with `lag` (failures at rate σ per institution over budget, lag = 1/σ) and `deficit = 1`: while over budget, each unfunded institution draws on the stock at the normal rate per institution in addition to everyone's normal draw. As `lag.py`: natural size 600, pristine budget 1.3 natural size, regrowth g = 0.05, constant draw per institution, harsh rule, 8,000 time units, burn-in 500. Draw d/g = 0.2 (sustainable) and 0.3 (unsustainable); k = 1 and 3; lag none, 2, 20, 100 and 500. Seeds 1 to 10.

**Statement.**
1. *The defect is gone.* Over-spending now costs the resource, so no society can sit far over budget once its stock is gone.
2. *Short lags change nothing.* With lags of up to 20 time units (about seven institutional lifetimes) the lowest stock reached is as without a lag, as C-019 found.
3. *Long lags with unsustainable draw give overshoot and collapse.* With d/g = 0.3 and lags of 100 or more, the society runs its stock down while over budget, and the stock's collapse is followed by a collapse of the society.
4. *Sustainable draw is safe at any lag.* With d/g = 0.2 the stock never falls far, whatever the lag.

**Falsification conditions.** Across 10 seeds per setting, means over seeds:
(a) In any setting, the time-averaged size over the periods when the stock is below 0.05 exceeds 0.1 of the natural size.
(b) For a lag of 2 or 20, the lowest stock reached differs from the no-lag value by more than 0.05.
(c) For d/g = 0.3 and a lag of 100 or 500, for either k, fewer than half the seeds bring the stock below 0.3, or fewer than half of the seeds that do so see the society fall below a quarter of its natural size within 200 time units of the stock first going below 0.3.
(d) For d/g = 0.2, any seed at any lag brings the stock below 0.5.

**Sensitivity check, not a condition.** The cost multiplier of 1 is a modelling guess. For d/g = 0.3 and lags of 100 and 500, the measures of (a) and (c) are also reported for deficit = 0.5 and 2, and for deficit = 0 (the old rule, to show the defect). These do not decide the claim.

**Measures.** From the series sampled every 2 time units after the burn-in: the lowest stock; the time-averaged size over samples with the stock below 0.05; the first time the stock goes below 0.3, and whether the size falls below a quarter of the natural size within 200 time units after it. Script: `src/lagfix.py`.

**Current evidence.** Fired on (a), (b) and (c). `src/lagfix.py`, seeds 1 to 10 (`results/lagfix.txt` and `.json`).
(a) With the stock below 0.05 the society still averaged 0.45 to 0.89 of its natural size (k = 1, d/g = 0.3, lags 20 to 500) and 0.41 (k = 3, lag 500, one seed). The deficit costs something only through the stock; once the stock is at its floor the extra draw has nothing to take, and the lagged shedding rate (about one failure per time unit at lag 500, against about 220 arrivals for k = 1) cannot bring the society down. The sensitivity check agrees: for k = 1 the result barely moves between deficit = 0, 0.5, 1 and 2.
(b) For k = 1 and d/g = 0.3 a lag of 20 now destroys the stock in all 10 seeds (lowest stock 0.001 against 0.62 with no lag), and in all 10 the society fell below a quarter of its natural size within 200 time units.
(c) For k = 1 at lag 500 only 4 of the 10 seeds that ran the stock below 0.3 collapsed within 200 time units; for k = 3 the stock stayed above 0.58 at lag 100 and fell below 0.3 in 1 seed of 10 at lag 500 (10 of 10 with deficit = 2).
(d) held: with sustainable draw the stock never fell below 0.62.
Unpredicted, and not yet tested on fresh seeds: under deficit financing the loosely connected society (k = 1) overshoots and destroys its resource at a lag of 20 time units, about seven institutional lifetimes, while the interdependent one (k = 3) resists, because each failure removes a large block and quickly brings it back within budget. Recorded in D-023.

**Reversal conditions.** None for this rule. C-019 stays refuted. A lag rule that removes BUG-003 must act on the shedding itself (BUG-003); the k = 1 overshoot at lag 20 may be stated as a new claim and tested on fresh seeds.

### C-016 Steady depletion acts as a lower budget; stores help only when use is sustainable
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, C-022, C-028, D-021, AV-001

**Statement.** A steadily drawn-down resource changes the collapse rate as an equivalent reduction of the budget would, and no more. A store reduces collapses when the draw is below regrowth and only delays them when it is not.

**Falsification conditions.** Across 10 or more seeds of `src/res.py` and `src/res2.py store`, the collapse rate under depletion differs from that at the equivalent fixed budget by more than the spread between seeds; or stores reduce the long-run collapse rate under unsustainable draw.

**Current evidence.** Fired on the stores part. 10 seeds (`results/multiseed_deplete.txt`). Depletion held: for k = 1 and 3 at d/g = 0.3 and 0.5 the collapse rate under depletion was within the spread of the rate at a fixed budget at the same mean stock (differences −0.47 to +0.18 per 1,000 against spreads of 0.66 to 1.73). Stores did not: under unsustainable draw (k = 3, d/g = 0.3) stores of 1, 5 and 20 time units of upkeep cut major collapses from 10.16 to 7.83, 6.89 and 6.71 per 1,000, reductions of 3 to 5 times the spread. The original single run (`results/e2b.txt`, mean gap 98 rising to 133–147) already pointed this way. The depletion half is restated as C-028. Recorded in D-021.

**Reversal conditions.** None; the stores finding is recorded in C-028's evidence.

### C-018 Readiness to retire institutions dominates the cultural settings; under the soft rule renewal, not repair, prevents collapse
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-006, C-029, D-021, AV-001, AV-010, RM-M5

**Statement.** Of the cultural settings, the retirement rate has the largest effect on the collapse rate under the two-of-three rule. Under the soft rule, repairing lost supports raises the collapse rate (by about 40% in the run reported), while making 3% of new institutions self-standing ends collapse.

**Falsification conditions.** Across 10 or more seeds, (a) another setting has a larger effect than retirement over the same relative range, or (b) repair lowers the collapse rate under the soft rule, or (c) collapses continue at a renewal share of 3%.

**Current evidence.** Fired on (c). 10 seeds (`results/multiseed_culture.txt`). (a) held as far as it was tested: in the factorial, going from the low to the high level multiplied the collapse rate by 0.030 for retirement (0.8 to 1.25), 0.26 for restraint (ε 1 to 0), 0.37 for adoption (1% to 10%) and 0.68 for repair (0 to 0.2); the ranges are not the same relative range, as the condition asks (AV-010). (b) held: under the soft rule repair raised the rate from 1.34 to 1.82 (repair 0.2) and 1.86 (repair 1.0) per 1,000. (c) fired: at 3% renewal there were 2 major collapses in 300,000 time units (seeds 5 and 8), a reduction of over 99% but not an end to collapse. The renewal finding is restated as C-029. Recorded in D-021.

**Reversal conditions.** None; parts (a) and (b) can be restated as their own claims if needed.

### C-027 How widely knowledge is duplicated, not how much there is, decides how soon it is lost
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley (direction), Claude (drafted 2026-12-01)
**Related:** RM-M4, C-025, D-019, D-020, AV-001

**Origin.** An unpredicted pattern in the C-025 runs: with about 35 technologies held, a pool of 80 kinds was used up in 9 of 10 seeds and a pool of 20 in only 6. The claim is stated before any run designed to test it, and is tested on new seeds only.

**Setting.** As C-025 (`src/irrev_tech.py`): k = 3, budget without technology 0.9 times natural size, 5% technologies, b = 5, ε = 0.5, 40,000 time units. K = 10, 20, 40, 80 and 160. Seeds 11 to 30, none of which was used for C-025.

**Statement.**
1. *Larger pools are lost more often.* The share of seeds whose pool is used up within 40,000 time units rises with K, because the same number of technologies spread over more kinds leaves fewer copies of each.
2. *Copies are destroyed independently.* In a major collapse that destroys a fraction f of the technologies held, a kind with c living copies at its onset is lost with probability close to f^c.

**Falsification conditions.** (a) The share of seeds that use up the pool is not higher at K = 160 than at K = 10, or falls between two successive values of K by more than 0.2. (b) Pooling all major collapses across seeds and K, for c = 1, 2 and 3 the observed share of kinds lost differs from the expected share by more than 0.1. The expected share is the mean of f^c over those collapses, weighted by the number of kinds with c copies in each, which is the exact expectation if copies are destroyed independently. Major collapses are counted after a burn-in of 500 time units, as for C-025.

**Current evidence.** Fired. `src/irrev_tech.py --c027`, 20 seeds (11 to 30) per K, `results/irrev_c027.txt` and `.json`; the script and this statement were committed before the run (f7be3a4). Condition (a) fired: the share of seeds that used up the pool was 0.70, 0.85, 0.60, 0.75 and 0.85 for K = 10, 20, 40, 80 and 160, higher at K = 160 than at K = 10 but falling by 0.25 between K = 20 and K = 40. There is no consistent trend; the rise seen in the C-025 runs on 10 seeds did not replicate. Condition (b) did not fire: for c = 1, 2 and 3 the share of kinds lost was 0.632, 0.434 and 0.320 against 0.668, 0.483 and 0.360 expected (differences −0.036, −0.049, −0.041, over 3,941, 1,556 and 826 kinds). Unpredicted: the observed share lies below the independent expectation at every copy count from 1 to about 40, by 0.02 to 0.08, so kinds survive slightly more often than independent destruction implies. Recorded in D-020.

**Reversal conditions.** Part 1 could be reopened only with a mechanism that predicts a trend and enough seeds to detect it; part 2 could be restated as its own claim, including the systematic shortfall.

### C-025 Knowledge that cannot be rebuilt is lost in a few collapses, and losing it is worse than never having had it
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley (review), Claude (drafted and revised 2026-12-01)
**Related:** RM-M4, C-017, C-027, F-005, D-008, D-019, AV-001

**Setting.** Definition 17 as in `src/res3.py tech`: k = 3, harsh failure rule, budget without technology 0.9 times natural size, 5% of new institutions are technologies, b = 5, ε = 0.5, technologies retirable. Changed in one respect: there is a finite pool of K kinds of technology. Each new technology is of a kind drawn uniformly from the kinds not yet lost. A kind is lost for good when its last living instance is destroyed by failure; retirement never loses a kind. Once every kind is lost, arrivals that would have been technologies are ordinary institutions. K = 20, 40 and 80. Runs of 40,000 time units. The comparison society has no technology (b = 0), same seeds.

In the reversible runs at this setting (`results/e3b.txt`, one run) the mean gap between major collapses was 768 with technology and 170 without, and a major collapse destroyed about 26 of the 35 technologies held.

**Statement.**
1. *Exhaustion.* The pool is used up within about K/L major collapses, where L is the mean number of kinds lost per major collapse, measured in the same run.
2. *Deeper collapses.* Major collapses in which kinds are lost are deeper than major collapses in the society without technology, because losing technology lowers the budget during the crisis below the size the society grew to under ε = 0.5.
3. *Worse than never having had it.* From the first major collapse that loses a kind until the pool is used up, major collapses are more frequent than in the society without technology.

After the pool is used up the society is identical to the one without technology by construction, so nothing is predicted for that period.

**Falsification conditions.** Across 10 or more seeds for each K: (a) the median number of major collapses to exhaustion lies outside 0.5 to 2 times K/L, or for K = 20 fewer than half the seeds use up the pool within 40,000 time units; (b) the mean loss in major collapses that lose at least one kind does not exceed the mean loss in major collapses of the society without technology by more than the spread between seeds; (c) the rate of major collapse between the first loss of a kind and exhaustion does not exceed that of the society without technology by more than the spread between seeds. The spread is the larger of the two across-seed standard deviations, since the two groups are different societies. Major collapses are counted after a burn-in of 500 time units, as in `src/res3.py`.

**Current evidence.** Fired. `src/irrev_tech.py`, 10 seeds per K, `results/irrev_tech.txt` and `.json`. Condition (c) fired for every K: the rate of major collapse while kinds were being lost exceeded the baseline (0.86 per 1,000 time units) by +0.23, +0.54 and +0.21 for K = 20, 40 and 80, each less than the spread (0.48, 0.60, 0.33). Conditions (a) and (b) did not fire. (a) The pool was used up in 6, 8 and 9 of 10 seeds; the median ratio of major collapses to exhaustion over K/L was 0.62, 0.59 and 0.64, inside the bounds but consistently below 1, probably because kinds are also lost in minor crises, which L does not count. (b) Major collapses that lost a kind removed 0.84, 0.81 and 0.81 of the society against 0.725 without technology, exceeding the spread of 0.063, 0.082 and 0.047 (K = 40 only narrowly). Unpredicted: a larger pool was used up in more seeds, which led to C-027. Recorded in D-019.

**Reversal conditions.** Part 3 could be reopened as a new claim with a test that has more power, such as more seeds or longer windows; the direction of the effect was as predicted for every K.

### C-019 A lag between shortfall and shedding produces overshoot and collapse
**Status:** Refuted (2026-12-01)
**Domain:** Simulation
**Authors:** Shane Hartley, Claude
**Related:** F-005, BUG-003, C-020

**Statement.** If the society sheds institutions only after a delay, it will overshoot its budget and collapse.

**Falsification conditions.** No overshoot-and-collapse pattern at lags of plausible length in `src/lag.py`.

**Current evidence.** Fired. Plausible lags gave no overshoot. Very long lags gave collapses that trace to a defect in the lag rule (BUG-003), not to the mechanism. Overshoot was later obtained through population dynamics (C-020).

**Reversal conditions.** Could be reopened with a corrected lag rule. Tried on 2026-12-01 with the deficit drawn from the resource (C-030), which did not remove the defect; C-019 stays refuted. With the fixed rule (C-031) the k = 1 society overshoots at lags of 20 or more on 20 of 20 seeds; C-032 restated this and held on seeds 21 to 30, so for k = 1 the overshoot C-019 predicted does occur under the fixed lag rule, followed by a lasting poverty trap. C-019 stays recorded as refuted under the original rule; the reopened result is C-032.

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
