# Model specification

The domain-named SPEC for this project: what the model is when it is working as intended. Full statements, proofs and results are in [docs/WRITEUP.md](docs/WRITEUP.md); definition numbers match it. Where this file and the write-up disagree, the write-up is right and this file has a bug.

The write-up has no Theorem 4, Proposition 6 or Conjectures 1 and 2. These numbers are absent from the write-up as it stands and from its earliest repository snapshot; why they were skipped was not recorded. They are left unused rather than renumbered, so that references to Theorems 5 and 6, Proposition 7 and Conjectures 3 and 4 across the project stay valid.

## Symbols

| Symbol | Meaning | Unit |
|---|---|---|
| λ | Rate at which problems arrive | per time |
| c, μ | Upkeep cost of an institution; its mean | energy per time |
| Ē | Budget | energy per time |
| δ | Retirement rate | per time |
| ν = λ/δ | Size of a society under free retirement | institutions |
| n̄ = Ē/μ | Institutions the budget can carry | institutions |
| ρ = λμ/(δĒ) = ν/n̄ | Load factor (§1 only) | none |
| k | Dependencies of each new institution | none |
| m | Supports an institution must lose before it falls | none |
| a | Rate at which one institution acquires dependents; a = kλ/N | per time |
| N(t), M(t) | Number of living institutions; their total cost | |
| τ | Collapse time (first time M > Ē) | time |

In the resource and population sections ρ is reused for the resource stock, as in the write-up.

## 1. Core model (Definitions 1–10)

1. **Problem stream.** Problems arrive as a Poisson process of rate λ.
2. **Institution.** Each problem is solved by a new institution with cost c > 0, independent and identically distributed with mean μ, paid for as long as it lives.
3. **Lifetime.** Institution i lives on [Tᵢ, Tᵢ + Lᵢ); Lᵢ may be infinite.
4. **Dependency graph.** At creation an institution chooses a parent set among the living. Rule R(k): k parents chosen uniformly without replacement (all of them if fewer than k exist).
5. **Complexity and load.** N(t) is the number alive; M(t) the sum of their costs.
6. **Budget.** A constant Ē.
7. **Collapse.** τ = inf{t : M(t) > Ē}.
8. **Retirement regimes.** *Ratchet:* never retired. *Free:* each institution retired at rate δ. *Constrained:* each institution with no living dependents retired at rate δ; others cannot be.
9. **Load factor.** ρ = ν/n̄.
10. **Cascade.** The dependents of i are everything reachable from it; if i fails under the harsh rule all are lost.

## 2. Mean-field institution (Definition 11)

An institution acquires dependents at rate a while it lives. Each dependent's lifetime is an independent copy of the institution's own. When it has no living dependents it is retired at rate δ. Mean lifetime x solves x = e^{ax}/δ (smallest root), finite if and only if a ≤ δ/e.

Derived quantities under R(k) and constrained retirement: natural size N₀ = keν; leaf fraction 1/(ke); core share at least 1 − 1/k.

## 3. Crises and failure rules (Definitions 12, 13)

- **Crisis.** Costs are 1; the budget carries n̄ institutions. Whenever N > n̄, institutions chosen uniformly at random fail one after another, each with its cascade, until N ≤ n̄. A crisis that removes at least half the society is a *major collapse*.
- **Failure rule m.** An institution falls once it has lost m of its supports, counted over its life. Harsh rule: m = 1. Soft rule: m = k. An institution created with fewer than m supports cannot fall by cascade (it can still be struck directly).

Lifespan laws that follow, with k founders each lost at rate r and background risk q:

- Proposition 4: P(T ≤ t) = (1 − e^{−rt})^k.
- Proposition 5: P(T > t) = e^{−qt} [1 − (1 − e^{−rt})^k].

## 4. World of states (Definition 14)

Sites on an L × L grid that wraps at the edges; every site belongs to one state.

- A state starts with k foundations; each is lost at rate r and never repaired.
- A state with none left collapses. Every state also collapses at background rate q.
- A collapsed state breaks into single-site states with k fresh foundations each.
- Across each border edge, at rate a, the state with strictly more foundations conquers the other whole, keeping its own foundations and age.

Fitted values (per year): k = 4, r = 0.0015, a = 0.002, q = 0.0014.

## 5. Resource, stores, technology (Definitions 15–17)

- **Resource.** dρ/dt = gρ(1 − ρ) − d(N/N₀)ρ. Budget = pristine budget × ρ.
- **Stores.** Surplus of budget over N accumulates up to a cap (in time units of full upkeep); shortfalls draw on the store; a crisis occurs only when it is empty.
- **Technology.** A share τ of new institutions are technologies; each adds b to the budget, costs 1, and is retired or lost like any institution.
- **Growth response.** The arrival rate is multiplied by (budget ÷ budget without technology)^ε. ε = 0: fixed needs. ε = 1: growth in proportion to means.

## 6. Cultural settings (Definition 18)

Four numbers: retirement rate (baseline 1); adoption (share of new institutions that are technologies, b = 3); growth response ε; repair (rate at which an institution that has lost a support attaches to a new one). Under the soft rule a fifth, *renewal*: the share of new institutions founded with no supports.

## 7. Population (Definition 19)

p is population relative to the land's pristine capacity; ρ the resource stock.

- dp/dt = r p (1 − p/ρ)
- dρ/dt = gρ(1 − ρ) − d p
- Arrival rate and budget are proportional to p. Budget is 1.2 times natural size at equilibrium.

Equilibrium p = ρ = 1 − d/g, stable if and only if d < g and 2d < r + g (Proposition 7).

`src/pop.py` generalises capacity to ρ(1 + γ(N/N₀ − 1)), caps the rate of decline at 5r, and applies floors to p, ρ and capacity. These are implementation devices, not part of the definition (BUG-004).

## Parameter ranges used so far

| Parameter | Values run | Basis |
|---|---|---|
| k | 1, 2, 3 (world: 3–6) | none; free parameter (D-004) |
| ν | 100–2000 | convenience |
| Budget ÷ natural size | 0.6–1.3 | chosen to give some collapses in the run length |
| g | 0.005, 0.05 | arbitrary |
| d/g | 0.1–0.5 | arbitrary |
| τ, b | 0.02–0.05; 3 | arbitrary |
| ε | between 0 and 1 | spans the two extremes |
| r, a, q (world) | fitted | grid search against MOROS (C-015) |

None of the single-society parameters has been estimated from data (RM-D4, AV-010). Time in the single-society model is in units of 1/δ and has no stated correspondence to years.

## Known gaps in the specification

- Costs of abolishing, keeping and repairing institutions are zero (RM-M5).
- Institutions confer no benefit (RM-M8).
- The world model contains no dependency graph (D-007, RM-W1).
- War is free and conquest is total (RM-W3, RM-W6).
- No inequality, trade, migration or reflexivity (RM-M12, RM-M13, RM-W5, RM-W7, RM-W8).
