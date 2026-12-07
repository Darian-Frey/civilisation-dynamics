# The ratchet model of civilisational collapse: definitions and first theorems

Nov 30, 2026 · @Shane Hartley

A civilisation is modelled as a growing dependency graph of institutions, each with a permanent maintenance cost, under a fixed energy budget. One dimensionless number, the load factor ρ = λμ/(δĒ), separates collapse in linear time (ρ > 1) from lifetimes that are exponentially long (ρ < 1). When institutions with dependents cannot be retired, the threshold tightens to ρ < 1/(ke): proved in a mean-field model for k = 1, conjectured for k ≥ 2.

Open avenues and what has been done are tracked in [ROADMAP.md](../ROADMAP.md).

## Notation

| Symbol | Meaning | Units |
| --- | --- | --- |
| λ | Rate at which problems arrive | problems per unit time |
| Tᵢ | Arrival time of problem i | time |
| cᵢ | Maintenance cost of institution i | energy per unit time |
| μ | Mean maintenance cost, E\[c\] | energy per unit time |
| δ | Retirement rate of an institution | per unit time |
| Ē | Energy budget available for maintenance | energy per unit time |
| k | Number of existing institutions each new one depends on | count |
| A(t) | Set of institutions alive at time t | set |
| N(t) | Structural complexity: number of living institutions | count |
| M(t) | Maintenance load: total cost of living institutions | energy per unit time |
| τ | Collapse time | time |
| ν | Mean number of institutions at equilibrium, λ/δ | count |
| n̄ | Carrying capacity, Ē/μ | count |
| ρ | Load factor, λμ/(δĒ) = ν/n̄ | dimensionless |
| a | Rate at which a living institution acquires dependents, kλ/N | per unit time |
| ℓ | Leaf fraction: share of living institutions with no dependents | dimensionless |

## Definitions

All random objects live on one probability space. Time is continuous and starts at t = 0 with no institutions.

**Definition 1 (Problem stream).** Problems arrive at the points 0 < T₁ < T₂ < … of a Poisson process with rate λ > 0.

**Definition 2 (Institution).** Problem i is solved at time Tᵢ by creating institution i. It carries a maintenance cost cᵢ > 0, paid continuously for as long as the institution lives. The costs are independent, identically distributed, independent of the arrival times, and have finite mean μ.

**Definition 3 (Lifetime).** Institution i lives on the interval \[Tᵢ, Tᵢ + Lᵢ), where the lifetime Lᵢ may be infinite. The alive set A(t) is the set of institutions i with Tᵢ ≤ t < Tᵢ + Lᵢ.

**Definition 4 (Dependency graph).** At creation, institution i chooses a parent set P(i) of institutions alive at that moment, empty only if none exist. The dependency graph G(t) has the alive set as vertices and an edge from j to i whenever j is in P(i). It is acyclic because edges only run from older to newer. In the base rule R(k), the parents are k institutions chosen uniformly at random without replacement, or all of them if fewer than k are alive.

**Definition 5 (Complexity).** Structural complexity is N(t), the number of living institutions. Maintenance load is M(t), the sum of their costs:

```latex
N(t) = |A(t)|, \qquad M(t) = \sum_{i \in A(t)} c_i
```

**Definition 6 (Budget).** The society has a constant energy flow Ē > 0 available for maintenance. A time-varying budget E(t) is used only in Corollary 1.

**Definition 7 (Collapse).** The collapse time is the first moment the load exceeds the budget:

```latex
\tau = \inf\{\, t \ge 0 : M(t) > \bar{E} \,\}
```

**Definition 8 (Retirement regimes).** Three rules for the lifetimes are studied.

- *Ratchet:* nothing is ever retired, so every Lᵢ is infinite.
- *Free retirement:* the Lᵢ are independent exponential variables with rate δ > 0, independent of everything else.
- *Constrained retirement:* an institution is retired at rate δ only while it is a leaf of G(t), meaning no living institution depends on it.

**Definition 9 (Load factor).** With ν = λ/δ the equilibrium number of institutions and n̄ = Ē/μ the number the budget can carry, the load factor is

```latex
\rho = \frac{\lambda \mu}{\delta \bar{E}} = \frac{\nu}{\bar{n}}
```

**Definition 10 (Cascade).** The dependents D(i) of institution i are all institutions reachable from i along edges of G(t). The cascade size S(i) = 1 + |D(i)| is the number of institutions lost if i fails and takes its dependents with it.

## Theorem 1 (Ratchet)

With no retirement and a fixed budget, collapse is certain and arrives at about Ē/(λμ).

**Theorem 1.** Under the ratchet regime:

1. τ is finite with probability 1.
2. If the costs have finite variance, the expected collapse time satisfies the bounds below.
3. As Ē grows, τ/Ē converges to 1/(λμ) with probability 1.

```latex
\frac{\bar{E}}{\lambda\mu} \;<\; \mathbb{E}[\tau] \;\le\; \frac{\bar{E}}{\lambda\mu} + \frac{\mathbb{E}[c^2]}{\lambda\mu^2}
```

**Proof.** Write Sₙ = c₁ + … + cₙ and let K be the first n with Sₙ > Ē. Under the ratchet, M(t) only changes at arrivals and equals Sₙ after the n-th, so τ is the arrival time of problem K.

*Part 1.* By the strong law of large numbers Sₙ/n tends to μ > 0, so Sₙ tends to infinity and K is finite. The K-th arrival time is then finite.

*Part 2.* K depends only on the costs, which are independent of the arrivals, and the gaps between arrivals have mean 1/λ. Hence E\[τ\] = E\[K\]/λ. K is a stopping time for the cost sequence, so Wald's identity gives E\[S\_K\] = μE\[K\]. Write S\_K = Ē + R, where R > 0 is the overshoot. Then

```latex
\mathbb{E}[\tau] = \frac{\bar{E} + \mathbb{E}[R]}{\lambda\mu}
```

The lower bound follows from R > 0. The upper bound follows from Lorden's inequality, E\[R\] ≤ E\[c²\]/μ.

*Part 3.* By definition S\_(K−1) ≤ Ē < S\_K. Dividing by K and letting Ē grow gives Ē/K → μ. The strong law for the arrival times gives τ/K → 1/λ. Multiplying the two limits gives the claim. ∎

**Corollary 1 (Growing budget).** Let the budget grow linearly, E(t) = Ē + gt, with collapse when M(t) > E(t).

- If g ≤ λμ, collapse is still certain.
- If g > λμ, the civilisation survives forever with probability at least 1 − λμ/g.

**Proof.** The surplus E(t) − M(t) is exactly the Cramér–Lundberg insurance model: premiums arrive at rate g, claims of mean μ arrive at rate λ, and collapse is ruin. Both statements are classical results of ruin theory, where the ruin probability from zero initial capital is λμ/g. ∎

The corollary is Tainter's energy subsidy in exact form: a ratcheting society survives only if its budget grows faster than λμ, forever.

## Theorem 2 (Load factor)

With free retirement, collapse is still certain in the end, but ρ = 1 separates fast collapse from lifetimes that grow exponentially with the carrying capacity.

**Theorem 2.** Under free retirement:

1. *Mean path.* N(t) is Poisson with mean ν(1 − e^(−δt)), and the mean load is E\[M(t)\] = ρĒ(1 − e^(−δt)).
2. *Certainty.* τ is finite with probability 1 for every ρ > 0.
3. *Overloaded, ρ > 1.* In the large-system limit, where λ and Ē are both multiplied by n and n grows, τ converges in probability to t\* below.
4. *Underloaded, ρ < 1.* Let p be the probability that the equilibrium load plus one fresh cost exceeds Ē. If p < 1/2, the expected lifetime is at least (1 − 2p)/(4λp), and p is exponentially small in Ē when costs are light-tailed.
5. *Equal costs.* If every cost equals μ, collapse happens when N(t) first reaches K = ⌊n̄⌋ + 1, the expected lifetime has the exact form below, and its exponential growth rate in n̄ is h(ρ) = ρ − 1 − ln ρ.

The collapse time in the overloaded case:

```latex
t^{*} = \frac{1}{\delta}\,\ln\!\frac{\rho}{\rho-1}
```

The bound in the underloaded case, valid for every θ > 0, with φ(θ) = E\[e^(θc)\]:

```latex
\mathbb{E}[\tau] \;\ge\; \frac{1-2p}{4\lambda p}, \qquad p \;\le\; \varphi(\theta)\,\exp\!\big(-\theta\bar{E} + \nu(\varphi(\theta)-1)\big)
```

The exact lifetime for equal costs:

```latex
\mathbb{E}[\tau] = \frac{1}{\lambda}\sum_{m=0}^{K-1}\sum_{j=0}^{m}\frac{m!}{j!}\,\nu^{\,j-m}, \qquad \lim_{\bar{n}\to\infty}\frac{\ln \mathbb{E}[\tau]}{\bar{n}} = \rho - 1 - \ln\rho \quad (\rho<1)
```

**Proof.**

*Part 1.* An institution created at time s is alive at time t with probability e^(−δ(t−s)), independently of the others. Thinning the Poisson arrivals gives a Poisson count with mean λ∫e^(−δ(t−s))ds = ν(1 − e^(−δt)). Costs are independent of survival, so the mean load is μ times this.

*Part 2.* N(t) is an infinite-server queue, which returns to the empty state infinitely often. The excursions between returns are independent and identically distributed. Each has positive probability of containing enough rapid arrivals to push the load above Ē, because costs are positive. A sequence of independent trials with positive success probability succeeds eventually.

*Part 3.* By the fluid limit for the infinite-server queue, M(t)/n converges uniformly on bounded intervals to the mean path of Part 1. That path crosses the scaled budget when 1 − e^(−δt) = 1/ρ, which gives t\*, and it crosses with positive slope, so the hitting times converge. As δ → 0, t\* tends to Ē/(λμ), which recovers Theorem 1.

*Part 4.* Three steps.

- *Coupling.* Add to the system at time 0 an independent equilibrium population of institutions. The enlarged load is stationary and never smaller than M(t), so its collapse time τ′ satisfies τ′ ≤ τ.
- *Counting crossings.* The stationary load exceeds Ē during \[0, t\] only if it does so at time 0, or some arrival lifts it above Ē. Poisson arrivals see the equilibrium state, so each arrival does this with probability at most p, and the expected number of such arrivals is at most λtp. Hence P(τ′ ≤ t) ≤ (1 + λt)p.
- *Optimising.* E\[τ\] ≥ t·P(τ > t) ≥ t(1 − (1 + λt)p). Choosing t = 1/(2λp) gives the bound.

The bound on p is the Chernoff inequality applied to the equilibrium load, which is a compound Poisson sum with ν terms on average.

*Part 5.* With equal costs, N(t) is a birth–death chain with birth rate λ and death rate δm in state m, and stationary weights π(m) proportional to ν^m/m!. The expected time to step from m to m + 1 is the sum of π(j) for j ≤ m, divided by λπ(m). Summing over m from 0 to K − 1 gives the formula. The largest term is of order 1/π(K − 1), and Stirling's formula gives −ln π(K − 1) ≈ n̄·h(ρ). ∎

**Remark (heavy tails).** Any single cost above Ē causes immediate collapse, so E\[τ\] ≤ 1/(λ·P(c > Ē)) in every regime. If costs are heavy-tailed, this bound is only polynomial in Ē, and the exponential protection of Part 4 is lost: the civilisation dies from one enormous problem, not from accumulation.

**Remark (near the threshold).** Since h(ρ) ≈ (1 − ρ)²/2 near ρ = 1, the lifetime grows like exp(n̄(1 − ρ)²/2). Safety depends on the square of the headroom multiplied by the size of the society.

## Entrenchment and cascades

Under constrained retirement the society settles at N ≈ keν institutions, with a leaf fraction of 1/(ke). This is proved in a mean-field model for k = 1 (Theorem 3) and supported by simulation for k = 2 and 3, where a permanent core of institutions forms that is never retired.

**Proposition 1 (Leaf fraction without retirement).** Under rule R(k) and the ratchet, the fraction of institutions with no dependents converges to 1/(k + 1).

**Proof sketch.** Institution j is still a leaf after n arrivals if none of the later ones chose it. That has probability close to (j/n)^k. Averaging over j gives the integral of x^k on \[0, 1\], which is 1/(k + 1). ∎

**Proposition 2 (Cascade law for trees).** For k = 1 and the ratchet, the cascade size of a uniformly chosen institution satisfies P(S ≥ s) → 1/s. This is the known limit law for subtree sizes in random recursive trees. The mean cascade grows like ln N, so most failures are small and a few are enormous.

**Definition 11 (Mean-field institution).** Fix a rate a > 0. An institution acquires dependents at the points of a Poisson process of rate a for as long as it lives. Each dependent's lifetime is an independent copy of the institution's own lifetime T. The institution is retired at rate δ while it has no living dependents. This is the large-system limit of constrained retirement under rule R(k): each living institution is chosen by a new arrival with probability k/N, so a = kλ/N.

**Lemma 1 (Mean lifetime).** The mean lifetime x = E\[T\] is the smallest root of the equation below. It is finite if and only if a ≤ δ/e, and then ax ≤ 1, with equality only when a = δ/e.

```latex
x = \frac{e^{a x}}{\delta}
```

**Proof.** A lifetime alternates between idle periods, with no living dependents, and busy periods. An idle period ends at rate a + δ, and ends in retirement with probability δ/(a + δ). So the number of idle periods is geometric with mean (a + δ)/δ, the total idle time has mean 1/δ, and the number of busy periods has mean a/δ. A busy period is the busy period of an infinite-server queue with arrival rate a and service time T. Its mean is (e^(ax) − 1)/a, which depends on the service time only through its mean. By Wald's identity

```latex
x = \frac{1}{\delta} + \frac{a}{\delta}\cdot\frac{e^{a x}-1}{a} = \frac{e^{a x}}{\delta}
```

Write f(x) = e^(ax)/δ. Cutting the dependency chain off at depth n gives lifetimes with means x₀ = 1/δ and xₙ = f(xₙ₋₁), which increase to the true mean. Since f is increasing and convex, these converge to its smallest fixed point when one exists and diverge otherwise. The line y = x is tangent to f exactly when a = δ/e, at x = e/δ, so a fixed point exists if and only if a ≤ δ/e. At the smallest fixed point the slope f′(x) = ax is at most 1. ∎

**Theorem 3 (Equilibrium under constrained retirement, mean-field).**

1. For k = 1 there is exactly one equilibrium. It has a = δ/e, mean institutional lifetime e/δ, complexity N = eν and leaf fraction 1/e.
2. For k ≥ 2 there is no equilibrium in which every institution is eventually retired.

**Proof.** Suppose an equilibrium exists in which every institution is retired after a lifetime of finite mean x. Arrivals balance lifetimes, so N = λx. Since a = kλ/N, this gives ax = k. Lemma 1 requires ax ≤ 1.

For k = 1 equality must hold, which forces a = δ/e and x = e/δ, and so N = λx = eν. Retirements balance arrivals, so the number of leaves L satisfies δL = λ, giving L = ν and a leaf fraction ν/N = 1/e.

For k ≥ 2, ax = k > 1 contradicts Lemma 1. ∎

**Remark (self-organised criticality).** The value a = δ/e is the largest rate at which the mean lifetime is finite. The equilibrium therefore sits exactly at the critical point, with no parameter tuned to put it there. Lifetimes at this point are heavy-tailed: the mean is only e/δ ≈ 2.7/δ, yet in simulation about 15% of living institutions were older than 100/δ.

**Simulation.** Constrained retirement with δ = 1 and ν = 2000, averaged over times 625 to 1000:

| k | N/ν predicted (ke) | N/ν simulated | Leaf fraction predicted (1/(ke)) | Leaf fraction simulated | Share older than 100/δ |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.72 | 2.72 | 0.368 | 0.370 | 0.15 |
| 2 | 5.44 | 5.36 | 0.184 | 0.185 | 0.55 |
| 3 | 8.15 | 7.99 | 0.123 | 0.124 | 0.70 |

For k = 2 and 3 the totals were still rising slowly towards the predicted values when the runs ended.

**Conjecture 3 (Entrenchment, revised).**

1. For k = 1, the finite system converges to the equilibrium of Theorem 3 as ν grows.
2. For k ≥ 2, the system settles at the same critical point a = δ/e, so that N = keν and the leaf fraction is 1/(ke). A share (k − 1)/k of institutions forms a core that is never retired, and the remaining 1/k turns over as in the case k = 1.
3. Theorem 2 holds under constrained retirement with ρ replaced by the effective load factor keρ. A society is long-lived only if ρ < 1/(ke).
4. If k grows without bound as N grows, collapse occurs in polynomial time for every value of the nominal ρ.

The reasoning behind part 2 is a feedback loop. If N is below keν then a is above δ/e, some new institutions gain dependents faster than they lose them, and they join the core, which raises N. If N is above keν then a is below δ/e, the youngest layer of the core becomes retirable, and the core erodes. The simulated shares of old institutions, 0.55 and 0.70, match a core of (k − 1)/k plus the 15% heavy tail of the remainder.

For k = 3 the conjecture says the nominal load must stay below 1/(3e) ≈ 12% of capacity, and two-thirds of all institutions are permanent.

**Heuristic (system-wide cascades).** For k ≥ 2, where an institution fails if any parent fails, the probability that one random failure removes a positive fraction of everything appears to scale like N^(−1/k). An institution's dependents grow like a power of the number of later arrivals, and only institutions older than about N^((k−1)/k) reach a positive fraction. In simulation with N = 20,000, about 1% of failures removed more than a tenth of the system for k = 2 and about 6% for k = 3, against none in 300 trials for k = 1.

## The core

For k ≥ 2 the core is a frozen set of mostly founding-era institutions on which a large share of the whole system depends. Its size is N − eν, and its membership is fixed by history. This section is simulation and conjecture; two parts of the conjecture are proved in the section after it.

**What was measured.** Runs started empty, with δ = 1 and ν = 2000, to time 2400. Founders are institutions created before t = 20, the first 0.8% of the run. The surviving share is the fraction of all institutions alive at one moment that were still alive 600 time units later (ν = 1000). Dependence is the share of the living system that would fall if a typical institution older than 100 failed.

| k | Founders alive at t = 300, per ν | Founders alive at t = 2400, per ν | Surviving share after 600 | Predicted core share, (k − 1)/k | Median dependence on an old institution |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.15 | 0.04 | 0.06 | 0 | 2.5% |
| 2 | 1.94 | 1.80 | 0.50 | 0.50 | 17% |
| 3 | 3.76 | 3.73 | 0.67 | 0.67 | 14% |

**Findings.**

- *The core is frozen.* For k = 3 the founders lost under 1% of their number in 2100 time units, against a mean institutional lifetime of 2.7 outside the core. For k = 2 the loss was about 7%. For k = 1 there is no core: the founders dwindle steadily.
- *Its size is N − eν.* Outside the core, institutions turn over as in Theorem 3, with about eν of them alive. For k = 3 the frozen part of the population at t = 300 was 4.95ν, against N − eν = 5.10ν. As N approaches keν the core share approaches (k − 1)/k, and the measured surviving shares agree.
- *It is mostly founders.* About two-thirds of the core was created before t = 20. The rest joined later, while N was still creeping up towards keν.
- *Core members are load-bearing.* A typical old institution for k = 2 has 17% of the living system depending on it. For institutions aged 10 to 100 the figure is 0.2%, and for younger ones it is zero.
- *The size does not depend on the starting point.* Runs started at twice the predicted size shrank to the same N ≈ keν.

**Conjecture 4 (Structure of the core).** For k ≥ 2 and large ν:

1. The living institutions split into a periphery of about eν, which turns over as in Theorem 3, and a core of N − eν, which tends to (k − 1)eν.
2. The core consists of the institutions on which a positive fraction of the system depends.
3. The retirement rate of core members tends to zero as ν grows.
4. An institution can join the core only while a > δ/e, that is, while N < keν.

**Why founders (lock-in).** Early on N is small, so a = kλ/N is far above δ/e and every institution gains dependents faster than it can lose them. Those institutions are locked in. As N grows, a falls to δ/e and the window closes. The lock-in claim is proved as Theorem 5 in the next section.

**Prediction (confirmed in the shock test below).** Part 4 implies the window reopens after a shock. If a disaster removes enough institutions to push N well below keν, then a rises above δ/e and the institutions created during the recovery become the new permanent ones.

## Lock-in and the size of the core: proofs

Two parts of Conjecture 4 are now theorems in the mean-field model. An institution has a positive chance of becoming permanent exactly when a > δ/e, and any steady society with turnover must keep at least (k − 1)/k of its institutions outside that turnover.

**Prior work.** The threshold in Theorem 5 and the lifetime equation of Lemma 1 are not new. [Fayolle, Krikun and Lasgouttes](https://arxiv.org/pdf/1207.3664) studied the same process, a tree in which every vertex gains leaves at rate λ and leaves are deleted at rate μ, and proved that it is stable when λ/μ ≤ 1/e and grows without bound above that. Their mean lifetime satisfies the same equation as Lemma 1. Their paper also gives the stationary size and height of the tree and bounds on the survival probability, none of which is derived here. The results below were found independently and agree with theirs, which is a check on the proofs. What is not in their paper is a vertex with several parents, or a fixed total arrival rate, so Theorem 6 and the conjectures about the core may be new, though no wider search has been made.

**Theorem 5 (Lock-in threshold).** In the mean-field model of Definition 11, an institution has positive probability of never being retired if and only if a > δ/e. Equivalently, in a society of N institutions under rule R(k), a new institution can become permanent if and only if N < keν.

**Proof.** Give each institution an idle clock, exponential with rate δ, and a Poisson stream of births at rate a over its life. It is retired when its accumulated time without living dependents reaches the clock. Its lifetime can only lengthen if its dependents live longer.

*Step 1: retired means a finite family.* If the founder is retired at time τ, every descendant was born and retired before τ, and only finitely many births happen in a finite time. So an infinite family tree means the founder is never retired.

*Step 2: at or below the threshold.* If a ≤ δ/e, the mean lifetime is finite by Lemma 1, so every institution is retired.

*Step 3: truncated blocks.* Fix n, and give every institution n levels below a chosen one a lifetime of zero. Let y(j) be the mean lifetime of an institution with j levels allowed below it. Then y(1) = 1/δ and y(j + 1) = e^(a·y(j))/δ, by the computation in Lemma 1. Births to an institution arrive independently of whether it is still alive, so the expected number of level-n descendants born is the product

```latex
\mathbb{E}[Z_n] = \prod_{j=1}^{n} a\,y_j
```

*Step 4: above the threshold.* If a > δ/e, Lemma 1 gives y(j) → ∞, so E\[Zₙ\] > 1 for some n. The descendants at levels n, 2n, 3n and so on, counted this way, form a Galton–Watson branching process: each block uses only the clocks of the institutions within its own n levels, so the offspring counts are independent and identically distributed. Truncation only shortens lifetimes, so every institution counted is really born. A branching process with mean offspring above 1 survives with positive probability. The family tree is then infinite, and by Step 1 the founder is never retired. ∎

**Corollary 2 (Explicit bound).** If a > δ, the probability of lock-in is at least 1 − δ/a.

**Proof.** Count only the dependents that arrive while an institution is idle. Each idle period ends in an arrival with probability a/(a + δ), independently of everything else, so these counts are independent geometric variables with mean a/δ. The resulting branching process survives with probability 1 − δ/a. ∎

**Simulation of the isolated process**, 6,000 founders at each value, with δ = 1:

| a/δ | Locked in | Bound of Corollary 2 |
| --- | --- | --- |
| 0.30 | 0.0% | 0 |
| 0.368 (the threshold 1/e) | 0.0% | 0 |
| 0.38 | 0.2% | 0 |
| 0.40 | 0.7% | 0 |
| 0.50 | 6.3% | 0 |
| 1.0 | 34% | 0 |
| 2.0 | 60% | 50% |
| 4.0 | 77% | 75% |

Lemma 1 was also rechecked with 150,000 founders at each value: the predicted mean lifetimes for a/δ = 0.10, 0.25, 0.30 and 0.34 are 1.118, 1.430, 1.631 and 1.923, and the simulated ones were 1.113, 1.431, 1.637 and 1.931. Those runs were not saved; `src/lemma1.py` repeats the check with new seeds and gets 1.115, 1.430, 1.632 and 1.927, all within 1.1 standard errors.

**Theorem 6 (Size of the core).** Suppose a society under rule R(k) is in a steady state in which N is constant, every newly created institution is eventually retired, and the living institutions consist of those in turnover and a core that is not retired. Then the core's share of all institutions is

```latex
\frac{C}{N} = 1 - \frac{a\,x(a)}{k} \;\ge\; 1 - \frac{1}{k}
```

where a = kλ/N and x(a) is the mean lifetime of Lemma 1. Equality holds exactly when a = δ/e, and then N = keν, the turnover population is eν, the core is (k − 1)eν and the leaf fraction is 1/(ke).

**Proof.** Institutions arrive at rate λ and those in turnover live x(a) on average, so their number is P = λx(a). This needs x(a) finite, so a ≤ δ/e, and then a·x(a) ≤ 1 with equality only at a = δ/e, by Lemma 1. Since N = kλ/a, the turnover share is P/N = a·x(a)/k, and the core is the rest. At a = δ/e, x = e/δ, which gives the stated sizes. Retirements balance arrivals, so the leaves number ν, and the leaf fraction is ν/N = 1/(ke). ∎

**Corollary 3 (The society must fill up).** In the mean-field model a society cannot stay below N = keν. While N is below that level, a > δ/e, so by Theorem 5 each new institution is locked in with positive probability, permanent institutions accumulate, and N rises.

**What remains conjecture.**

- That N does not overshoot keν. This needs the core to erode when a < δ/e, which the simulations show and the feedback argument explains, but which is not proved.
- That the finite society converges to the mean-field model as it grows.
- The exact probability of lock-in as a function of a. Theorem 5 says only when it is positive.

## Shock test

The prediction holds for k ≥ 2: after a shock the society regrows to the same size, and the institutions created during the recovery become the new permanent core. The test also showed that the core makes the society extremely fragile to random failures.

**Method.** Runs used δ = 1 and ν = 1000, reached equilibrium by t = 700, and were then shocked. Institutions failed at random, each taking all its dependents with it (Definition 10), until at least 50% or 90% of the system was gone. Each shocked case was run twice, and ranges show both runs. The recovery cohort is everything created in the 20 time units after the shock; the table counts how many of them were still alive 300 time units later.

| k | Shock | Share removed | Random failures needed | Recovery cohort alive 300 later, per ν | N/ν at 700 after the shock |
| --- | --- | --- | --- | --- | --- |
| 1 | None | 0 | 0 | 0.003 | 2.72 |
| 1 | Moderate | 51–53% | 70–144 | 0.01–0.05 | 2.73–2.76 |
| 1 | Severe | 90–94% | 138–240 | 0.06–0.07 | 2.74–2.77 |
| 2 | None | 0 | 0 | 0.02 | 5.51 |
| 2 | Moderate | 60–85% | 6–22 | 0.53–1.31 | 5.36–5.40 |
| 2 | Severe | 99% | 23–27 | 1.85–1.95 | 5.30–5.35 |
| 3 | None | 0 | 0 | 0.02 | 8.14 |
| 3 | Moderate | 70–75% | 5–10 | 2.03–2.16 | 7.96–8.08 |
| 3 | Severe | 91–100% | 8–14 | 3.13–3.69 | 7.89–8.20 |

For comparison, the same count for the founding cohort (created before t = 20) was 0.13, 1.9 and 3.9 per ν for k = 1, 2 and 3.

**Findings.**

- *The window reopens.* For k ≥ 2, a 20-unit cohort created in equilibrium leaves about 0.02ν survivors after 300 time units. A cohort created just after a shock leaves 0.5ν to 3.7ν, which is tens to over a hundred times more.
- *The window closes again.* Cohorts created 300 time units after the shock were back to between 0.01ν and 0.05ν survivors.
- *The size is restored.* N returned to about keν in every run. About half the loss was made good within 10 time units and over 90% within 100.
- *Near-total collapse repeats the founding.* After a 99% loss with k = 2, the recovery cohort supplied 1.85ν to 1.95ν permanent institutions, the same as the original founders.
- *Partial collapse gives a mixed core.* Surviving founders stay, and the recovery cohort fills the gap. Some surviving founders lose all their dependents in the shock and are then retired: for k = 3 their number fell from 2.26ν to 1.91ν after one shock.
- *With k = 1 almost nothing happens.* The society regrows, but the recovery cohort leaves under 0.07ν survivors, because there is no core to rebuild.

**Unplanned finding (fragility).** For k ≥ 2, between 5 and 27 random failures, out of 5,300 to 8,000 institutions, removed 60% to 100% of the system. That is at most about 1 institution in 200. For k = 1 it took 70 to 240 failures out of 2,700 to remove 51% to 94%. The reason is the core: about half of all institutions are core members, and each has a large share of the system depending on it. The procedure overshot its 50% target for the same reason, since one core failure removes a large block at once. The core is therefore permanent against retirement and fragile against failure.

**Limits.**

- The failure rule is the harshest possible: a dependent fails if any one of its parents fails. A rule under which it fails only if all its parents fail would be far less fragile.
- The shocks are imposed from outside. The budget plays no part here, so the model does not yet produce its own collapses.

## Collapse from within

When going over budget triggers failures, the model produces repeated cycles with no outside shock: a fast rise, a slow build-up to the budget, and a sudden collapse. The time between major collapses rises steeply with headroom, and for k ≥ 2 none occurred in 6,000 time units once the budget was 5% above the natural size keν.

**Definition 12 (Crisis).** Retirement is constrained, every institution costs 1, and the budget carries n̄ institutions. Whenever N exceeds n̄, institutions fail at random, each taking all its dependents with it, until N ≤ n̄. One such episode is a crisis. A crisis that removes at least half of the society is a major collapse.

*Chart not yet reproduced here (IMP-006): simulation, k = 3, ν = 300, δ = 1, budget at 95% of the natural size keν, lowest value in each 10-unit interval. Data: `results/ser3.json`.*

Each cycle repeats the same shape. A major collapse here is a single crisis that removes at least half of the society; the smaller dips are crises the society survives.

**Mean time between major collapses**, with δ = 1 and ν = 300. Runs lasted 6,000 time units, except the 85% row, which lasted 40,000 and rests on 360 to 600 collapses per column. For scale, an ordinary institution outside the core lives 2.7 time units on average.

| Budget as a share of the natural size keν | k = 1 | k = 2 | k = 3 |
| --- | --- | --- | --- |
| 60% | 16 | 16 | 22 |
| 85% | 67 | 76 | 110 |
| 95% | 160 | 257 | 319 |
| 100% | 428 | 608 | 853 |
| 105% | 723 | none seen | none seen |

**What a crisis looks like**, with the budget at 85% of the natural size:

| k | Crises per time unit | Median loss | Crises losing at least 10% | Crises losing at least 50% |
| --- | --- | --- | --- | --- |
| 1 | 3.5 | 0.3% | 2.6% | 0.4% |
| 2 | 0.21 | 0.7% | 19.5% | 6.2% |
| 3 | 0.071 | 2.4% | 35% | 12.7% |

**Findings.**

- *The cycle has a shape.* After a collapse the society regains about 90% of its budget within 40 time units. It then creeps upward as institutions become entrenched. Crises begin when it reaches the budget.
- *Headroom buys lifespan.* For k = 3, raising the budget from 60% to 100% of the natural size lengthens the mean time between collapses from 22 to 853. This is the threshold of Conjecture 3 seen directly: the society is long-lived when its budget exceeds keν.
- *Interdependence trades frequency for severity.* With k = 1 there are 3.5 crises per time unit and about 1 in 230 is a major collapse. With k = 3 there is one crisis every 14 time units and 1 in 8 is a major collapse.
- *Youth is protected, and after that the risk is constant.* For k ≥ 2 no major collapse occurred before a quarter of the mean lifespan. After that, the chance of collapsing in the next quarter-lifespan stayed between 0.21 and 0.33 whatever the age. Crises were also no more severe in old societies than in young ones: for k = 3, 13% were major against 12%. The model shows no progressive ageing once the budget is reached.
- *Each collapse refounds the society.* By the shock test, the institutions created in each recovery become the next permanent core.

**Limits.**

- The system is small (ν = 300) and the 95% and 100% rows of the first table rest on 5 to 37 collapses per cell.
- Costs are equal, the arrival rate of problems is constant, and the failure rule is the harshest one.
- For k = 1 the society has only about 800 institutions, so random fluctuation alone carries it over a budget set 5% above its natural size.

## Testing the failure rule

The collapse cycle depends on the failure rule. It survives an intermediate rule with lifespans two to three times longer, and it disappears under the fully soft rule, where the only total collapse left is the loss of the last founding institution.

**Definition 13 (Failure rule m).** An institution falls once it has lost m of the institutions it depends on, counted over its whole life. The harsh rule used so far is m = 1. The soft rule is m = k: it falls only when everything it depends on has fallen. An institution created with fewer than m supports is a founder: it stands on its own and falls only if struck directly.

**Results** with the budget at 85% of the natural size, δ = 1 and ν = 300. The weakened share is the fraction of living institutions that are one loss away from falling, measured in mature societies.

| k | Rule | Mean time between major collapses | Crises per time unit | Crises losing at least 1% | Weakened share |
| --- | --- | --- | --- | --- | --- |
| 2 | Any one (harsh) | 76 | 0.21 | 46% | all |
| 2 | Both (soft) | 474 | 3.5 | 1.4% | 31% |
| 3 | Any one (harsh) | 110 | 0.07 | 60% | all |
| 3 | Two of three | 178 | 0.96 | 4.7% | 43% |
| 3 | All three (soft) | 922 | 3.6 | 0.5% | 25% |

With the budget equal to the natural size and k = 3, the mean time between major collapses was 853 under the harsh rule and about 3,200 under the two-of-three rule, the latter from only 6 collapses.

**Proposition 3 (Soft rule).** Under the soft rule, the society is destroyed completely at the moment its last founder fails.

**Proof.** Every living institution that is not a founder has at least one living support, because it falls when it has lost them all. Supports are always older than their dependents. If no founder is alive, the oldest living institution has no living support, so it cannot be alive. Hence nothing is. ∎

**Findings.**

- *The intermediate rule keeps the cycle.* With two losses out of three needed, collapses still come from cascades through weakened institutions. They are rarer: 178 against 110 at a tight budget.
- *The soft rule removes cascade collapse.* Crises become harmless: over 98% lose less than 1% of the society. The society sits at its budget and sheds institutions a few at a time.
- *What remains under the soft rule is the death of the founders.* Founders are struck at random like anything else. If each of the k founders is struck at the per-institution failure rate, the expected time until the last one goes is about 590 for k = 2 and 1,050 for k = 3. The simulated values were 474 and 922.
- *Redundancy erodes.* Under either softer rule, institutions lose supports one at a time and are not repaired. The weakened share climbs from near zero after a collapse to a plateau of 25% to 43%.
- *The soft rule produces real ageing.* For k = 2, the rate of major collapse rose from 0.05 per 100 time units in the first 100 to 0.30 after age 200. This is the opposite of the harsh rule, where risk is constant once the budget is reached. The cause is the founders dying off one by one.

**What this means for the model.** The harsh-rule picture, in which a handful of random failures destroys most of the society, needs institutions that cannot survive losing a minority of their supports. Give them full redundancy and the society becomes robust to everyday failure, and dies only when its last foundations go. Which rule fits real institutions is an empirical question the model cannot answer.

**Limits.** The soft-rule collapse counts are small: 41 for k = 2 and 21 for k = 3 in 20,000 time units. The pattern of risk by age under the two-of-three rule was not clean and is not reported.

## Comparison with historical data

On the raw lifespans of pre-modern states, the soft rule fits as well as any model tested and the harsh rule is rejected. The number of founders needed differs between the two datasets, and the result fails on one subset of the data.

**The data.** The supplementary datasets of [Scheffer and colleagues (2023)](https://www.pnas.org/doi/10.1073/pnas.2218834120): MOROS (731 states) and Seshat (428 polity records). As in the study, only states formed between 2000 BCE and 1800 CE are used. The study reports 324 MOROS states and 291 Seshat polities. Its exact selection could not be reproduced, and the nearest subsets found are used here:

- *MOROS, 321 states:* the window, leaving out 147 Chinese states credited to the source “Xu”. Four are still in existence and are treated as censored.
- *Seshat, 287 polities:* the window, leaving out records flagged as quasi-polities.

On these subsets the study's saturating-risk model, hazard = ct/(h + t), refits to c = 0.0064, h = 62 for MOROS and c = 0.0151, h = 148 for Seshat. The published values are 0.0065, 67.3 and 0.0165, 161.4, so the subsets and the formula are close to the study's.

**Proposition 4 (Lifespan law under the soft rule).** If each of k founders fails independently at rate r, the lifespan T of the society satisfies the law below. Its mean is (1 + 1/2 + … + 1/k)/r, and its hazard rises from zero to the plateau r.

```latex
P(T \le t) = \left(1 - e^{-r t}\right)^{k}
```

**Proof.** By Proposition 3 the society ends when its last founder fails, so T is the largest of k independent exponential times. ∎

**Model comparison** by maximum likelihood. ΔAIC is the gap to the best model for that dataset; a gap under about 2 is a tie, and a gap over 10 is strong evidence against.

| Model | Free parameters | ΔAIC, MOROS (321) | ΔAIC, Seshat (287) |
| --- | --- | --- | --- |
| Soft rule, k = 2 | 1 | 1.2 | 15.5 |
| Soft rule, k = 3 | 1 | 45.5 | 0.0 |
| Soft rule, k free | 2 | 0.6 | 2.0 |
| Saturating risk, as in the study | 2 | 1.6 | 11.8 |
| Recording bias (Wand) | 2 | 2.8 | 15.2 |
| Gamma | 2 | 0.0 | 7.2 |
| Weibull | 2 | 1.1 | 31.4 |
| Harsh rule: no risk in youth, constant after | 2 | 34.8 | 84.8 |
| Constant risk | 1 | 43.4 | 113.6 |

The fitted soft-rule values are k = 1.76, r = 0.0057 per year for MOROS and k = 2.94, r = 0.0106 per year for Seshat.

**Risk by age**, in endings per 1,000 state-years, observed against the soft rule:

| Age in years | MOROS observed | Soft rule, k = 2 | Seshat observed | Soft rule, k = 3 |
| --- | --- | --- | --- | --- |
| 0–50 | 2.0 | 1.4 | 1.4 | 1.5 |
| 50–100 | 2.9 | 3.3 | 4.4 | 5.1 |
| 100–200 | 4.2 | 4.5 | 9.3 | 8.1 |
| 200–300 | 5.8 | 5.4 | 10.2 | 9.8 |
| 300–500 | 5.4 | 5.8 | 10.5 | 10.4 |
| Over 500 | 6.1 | 6.1 | 3.2 | 10.7 |

The last Seshat figure rests on 5 endings.

**Simulated lifespans against the MOROS states.** Lifespans from the full simulation, rescaled in time, compared with the 317 completed MOROS lifespans by a two-sample Kolmogorov–Smirnov test. The p-values are optimistic because the time scale is fitted.

| Simulation | Lifespans | Share ending before a quarter of the mean lifespan | Distance to MOROS | p-value |
| --- | --- | --- | --- | --- |
| MOROS itself | 321 | 11.2% | 0 | not applicable |
| Soft rule, k = 2 | 395 | 11.9% | 0.028 | 1.00 |
| Soft rule, k = 3 | 242 | 6.6% | 0.048 | 0.89 |
| Two-of-three rule, k = 3 | 166 | 3.6% | 0.107 | 0.15 |
| Harsh rule, k = 3 | 262 | 0.0% | 0.122 | 0.03 |

**Findings.**

- *MOROS is fitted by two founders with one parameter.* The soft rule with k = 2 ties with the best two-parameter models. The fitted rate means each foundation is lost about once in 163 years, giving a mean lifespan of 244 years against 242 observed.
- *Seshat is fitted best by three founders.* The soft rule with k = 3 is the best model tested, ahead of the study's saturating curve and the recording-bias model.
- *The harsh rule is rejected on both datasets.* It predicts that no society collapses in early life, and 11% of MOROS states end before a quarter of the mean lifespan.
- *Constant risk is rejected on both datasets.* Over the first 200 to 300 years risk rises about threefold in MOROS and sevenfold in Seshat, then levels off, as the study found.

**Why this is weaker than it looks.**

- *The two datasets want different numbers of founders.* A single model should not need k = 2 for one list of states and k = 3 for another. Seshat samples polities at 100-year points and so under-records short-lived ones, which would push k upward, but this is an excuse, not a test.
- *It fails on the 147 Chinese states left out.* For that group constant risk fits and the soft rule does not (ΔAIC 36 for k = 2). With them included, all 468 MOROS states are fitted best by a Weibull curve, and the soft rule with k = 2 is no better than constant risk.
- *The law is a flexible shape.* On MOROS it cannot be told apart from gamma, Weibull, the study's saturating curve or the recording-bias model. With equal rates, the recording-bias model of [Wand (2024)](https://escholarship.org/content/qt4b11h9k0/qt4b11h9k0_noSplash_2f8fc89001e72728c1261655961e8a48.pdf) is the same formula as Proposition 4 with k = 2.
- *Many Seshat lifespans are rounded.* Durations such as 99, 149, 199 and 299 years recur, which reflects how archaeological periods are dated.
- *Only the lifespan law is tested.* Nothing here checks the dependency graph, the core or the critical point.

**Sources.** [Scheffer et al., PNAS 120(48), 2023](https://www.pnas.org/doi/10.1073/pnas.2218834120), Datasets S01 and S02, with the main text read through the [Europe PMC full text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10691336/fullTextXML) · [Wand, Cliodynamics 15(1), 2024](https://escholarship.org/content/qt4b11h9k0/qt4b11h9k0_noSplash_2f8fc89001e72728c1261655961e8a48.pdf)

## Two kinds of ending in the data

The historical record shows two separate risks: internal collapse, which strikes at a constant rate whatever the state's age, and conquest, whose risk roughly triples with age. A model with a constant background risk plus the soft rule fits every MOROS subset as well as the best curve tested, the Chinese states included.

**The Chinese states are a period effect.** Of the 147, 82 were founded together around 1046 BCE at the Zhou conquest. Their risk depended on the era, not on their age:

| Era | States alive at the start | Endings | Endings per 1,000 state-years |
| --- | --- | --- | --- |
| Western Zhou, 1046–771 BCE | 63 | 6 | 0.25 |
| Spring and Autumn, 771–476 BCE | 93 | 80 | 4.4 |
| Warring States, 476–221 BCE | 25 | 31 | 6.7 |
| Disunion, 220–589 CE | 1 | 17 | 22.7 |
| 589–960 CE | 0 | 4 | 12.2 |

Of the 82 states in the founding cohort, 76 were still alive when the Western Zhou order fell in 771 BCE. Seventeen were left by 476 BCE and two by 221 BCE. Risk rose about 17-fold when the overarching order collapsed. An age-based law cannot describe a cohort like this, because every member has the same age.

**Risk by recorded cause**, for the 321 other MOROS states. Each state's free-text cause of collapse was sorted by keyword into external (conquest, invasion, annexation and similar) or internal (civil war, revolt, coup, succession, fragmentation and similar). The shape is the Weibull shape parameter for that cause alone: 1 means constant risk, and above 1 means risk rising with age.

| Recorded cause | Endings | Risk at age 0–100 | Risk at 100–200 | Risk at 200–300 | Risk over 300 | Shape (95% interval) |
| --- | --- | --- | --- | --- | --- | --- |
| External | 134 | 0.83 | 1.85 | 2.65 | 2.48 | 1.57 (1.38–1.76) |
| Internal | 69 | 0.93 | 0.97 | 1.04 | 0.57 | 0.91 (0.75–1.10) |

Risk is in endings per 1,000 state-years. The remaining 118 states had no cause recorded, a cause matching both lists, or one matching neither. A broader keyword list gave shapes of 1.56 and 0.98.

**Proposition 5 (Background risk plus the soft rule).** If a society also faces an independent constant risk q of ending, its lifespan satisfies

```latex
P(T > t) = e^{-q t}\left[1 - \left(1 - e^{-r t}\right)^{k}\right]
```

**Proof.** The society survives to time t if the background event has not occurred and at least one founder is alive. The two are independent. ∎

**Fit of the combined model.** ΔAIC is the gap to the best model found earlier for that dataset.

| Dataset | k | Background risk q, per 1,000 years | Foundation loss rate r, per year | ΔAIC |
| --- | --- | --- | --- | --- |
| MOROS, 321 states | 2 | 0.71 | 0.0053 | 0.0 |
| MOROS, all 468 states | 3 | 2.33 | 0.0033 | 0.9 |
| Seshat, 287 polities | 3 | 0.17 | 0.0105 | 1.6 |

**Findings.**

- *Internal collapse does not age.* Its risk is flat at about 1 per 1,000 state-years, and constant risk cannot be rejected.
- *Conquest does.* Its risk rises about threefold over the first 300 years, and constant risk is rejected decisively.
- *The combined model recovers the internal rate without being told it.* Fitted to lifespans alone, the background risk for the 321 states comes out at 0.71 per 1,000 years. The rate measured directly from recorded internal collapses is about 0.9 to 1.0.
- *The background term absorbs the Chinese states.* With it, all 468 MOROS states are fitted within 0.9 AIC units of the best curve. Without it, the soft rule did no better than constant risk.

**What this suggests for the model.** The two mechanisms found in simulation may both be real and correspond to different endings. Constant-risk internal collapse matches the harsh rule at maturity, where a failure spreads from within and age makes no difference. Rising risk of conquest matches the soft rule, if founders are read as the defences and foundations whose loss leaves a state open to an outside blow. This is an interpretation, and no test here distinguishes it from others.

**Limits.**

- *The cause coding is crude.* It is a keyword match on short free-text notes, and 53 states have no cause recorded.
- *The record names the final blow.* A state weakened from within and then conquered is recorded as conquered, so the split may say more about how endings are described than about what caused them.
- *The Chinese states still do not fit an age law.* The background term fits their lifespans, but the era table shows their risk followed the calendar.

## A world of competing states

Putting many states side by side, with the stronger able to conquer the weaker, reproduces the two kinds of ending and the full lifespan distribution of the 321 MOROS states. It also produces, without being asked to, empires that build slowly and break up at once, and eras of calm and of mass conquest. It fails to explain the long peace of the Western Zhou.

**Definition 14 (World model).** Sites lie on a square grid that wraps at the edges, and every site belongs to one state.

- Each state starts with k foundations. Each is lost at rate r and never repaired.
- A state with no foundations left collapses. Every state also collapses at a constant background rate q.
- A collapsed state breaks into single-site states, each with k fresh foundations.
- Across each border between two sites, at rate a, the state with strictly more foundations conquers the other whole and keeps its own foundations and age.

**Fit.** Four parameters were chosen by grid search to match eight numbers from the 321 MOROS states: total risk in four age bands, and the conquest share of classified endings in each band. Risk is in endings per 1,000 state-years. The chosen values are k = 4, r = 0.0015, a = 0.002 and q = 0.0014 per year. Values of k from 3 to 6 fit nearly as well when kr is held near 0.006.

| Age in years | Total risk, MOROS | Total risk, model | Conquest share, MOROS | Conquest share, model |
| --- | --- | --- | --- | --- |
| 0–100 | 2.45 | 2.62 | 47% | 47% |
| 100–200 | 4.19 | 4.25 | 66% | 66% |
| 200–300 | 5.78 | 5.17 | 72% | 73% |
| Over 300 | 5.60 | 6.72 | 81% | 77% |

**Checks on things not fitted directly.**

| Quantity | MOROS, 321 states | Model |
| --- | --- | --- |
| Shape of conquest risk (1 = constant) | 1.57 | 1.63 |
| Shape of internal risk | 0.91 | 1.03 |
| Lifespan, 10th percentile | 54 years | 49 years |
| Lifespan, median | 200 years | 200 years |
| Lifespan, 90th percentile | 479 years | 465 years |

The simulated and observed lifespan distributions differ by at most 0.031 in cumulative probability, with no rescaling of time. A difference under 0.076 is within sampling noise for 317 states.

**What the model does on its own.**

*Chart not yet reproduced here (IMP-006): simulation, 576 sites, k = 4, r = 0.0015, a = 0.002, q = 0.0014 per year, a 10,000-year window sampled every 40 years. Data: probably `results/worldseries.json` (not verified).*

- *Empires rise slowly and fall at once.* Conquest gathers territory over roughly a thousand years. When the large state collapses it breaks into many new states, and the process restarts. One state held over half the world 31% of the time.
- *Eras emerge.* Conquests per century varied 19 times more than chance would give. The risk of conquest in a given century ranged from 1.0 to 5.0 per 1,000 state-years between the 5th and 95th percentiles. The cause is the break-ups: each creates a cohort of equally strong new states, which cannot conquer one another until their foundations start to differ.
- *Large states last longer.* Mean lifespan was 202 years for single-site states, 298 for states of 2 to 9 sites, and 402 for larger ones.

**The Zhou test.** The model was run with 81 states founded together and the parameters above, unchanged. The table gives survivors as a share of those alive when the overarching order fell, with conquest switched off in the model for the first 275 years to stand in for that order.

| Years after the order fell | Zhou states surviving | Model |
| --- | --- | --- |
| 71 | 83% | 70% |
| 121 | 62% | 53% |
| 171 | 45% | 39% |
| 221 | 39% | 28% |
| 271 | 30% | 20% |
| 371 | 14% | 9% |
| 471 | 9% | 4% |
| 550 | 3% | 2% |

- *The consolidation is roughly right.* The model's states are absorbed somewhat faster than the Zhou states were, with no parameter refitted.
- *The long peace is not explained.* Without the imposed protection, the model has only 28 of 81 states left after 275 years, where history has 76 of 82. Even with protection it loses a third to internal collapse, where history lost 7%. The Western Zhou order is put in by hand, and the Zhou states were far more stable internally than the model allows.

**Limits.**

- *Four parameters, eight targets.* The fit is not a strong test by itself. The lifespan percentiles and the two shapes are partly implied by the fitted numbers.
- *The timescale of empire is too slow.* Building an empire takes about a thousand years here, and the time depends on the grid size.
- *Conquest is all or nothing.* A state is taken whole in one event, and the conqueror gains no strength and pays no cost.
- *The dependency graph is gone.* A state here is only a count of foundations. The link back to the core and the critical point of the single-society model is by analogy.

## Resources, stores and technology

A depletable resource acts on this model as a lower budget and nothing more, stores protect strongly but only when resource use is sustainable, and technology lengthens a society's life only to the extent that growth does not fill the capacity it creates. All results are simulation, on the single-society model with constrained retirement and the harsh failure rule.

**Definition 15 (Resource).** The society draws on a stock ρ between 0 and 1 that regrows logistically at rate g and is drawn down at rate d in proportion to the society's size relative to its natural size N₀ = keν. The budget is the pristine budget multiplied by ρ.

```latex
\frac{d\rho}{dt} = g\,\rho\,(1-\rho) \;-\; d\,\frac{N}{N_0}\,\rho
```

**Definition 16 (Stores).** When the budget exceeds N the surplus accumulates in a store, up to a cap. When N exceeds the budget the shortfall is drawn from the store, and a crisis happens only once the store is empty. The cap is measured in time units of full upkeep.

**Definition 17 (Technology and growth response).** A fraction of new institutions are technologies. Each adds b to the budget, costs 1 in upkeep like any institution, can be retired or lost like any institution, and takes its dependents with it if it fails. The growth response ε sets how far growth fills new capacity: the arrival rate of new institutions is multiplied by (budget ÷ budget without technology) raised to the power ε. At ε = 0 needs are fixed, and at ε = 1 the society grows in proportion to what it can afford.

**Depletion.** Pristine budget 1.3 times the natural size, slow regrowth (g = 0.005), 6,000 time units. The last two columns give the mean time between major collapses.

| Draw ÷ regrowth, d/g | Mean stock | k = 1 | k = 3 |
| --- | --- | --- | --- |
| 0.1 | 0.90 | none seen | none seen |
| 0.3 | 0.73 | 197 | 576 |
| 0.5 | 0.63 | 55 | 99 |

- *Depletion is a lower budget.* The stock settled at a steady level and stayed there. Rerunning with a fixed budget at that same level gave 281 and 480 in place of 197 and 576, and 58 and 98 in place of 55 and 99, which is within the variation between runs.
- *There is no overshoot.* The society is forced to shed institutions the moment it exceeds its budget, so it never runs far ahead of the resource. Fast regrowth (g = 0.05) gave the same picture.
- *The prediction made beforehand was wrong.* Depletion was expected to hurt the interdependent society more. At equal consumption the society with k = 3 had fewer major collapses than the one with k = 1, as it did with a fixed budget.

**Stores.** Regrowth g = 0.05, 8,000 time units, with the draw taken per institution whatever the stock. Entries are the mean time between major collapses.

| Store cap, in time units of upkeep | k = 1, sustainable draw | k = 3, sustainable draw | k = 3, unsustainable draw |
| --- | --- | --- | --- |
| None | 221 | 391 | 98 |
| 1 | 372 | 1,523 | 133 |
| 5 | 618 | 3,723 | 147 |
| 20 | 512 | none seen | 129 |
| 80 | 512 | none seen | 136 |

- *Small stores remove most crises.* A store worth one time unit of upkeep cut the crisis rate about 15-fold for k = 1 and quadrupled the time between collapses for k = 3. Most crises are set off by brief fluctuations, and a store rides them out.
- *Stores help even under unsustainable use.* When the draw at natural size exceeds what the resource can regrow, the single run above suggested stores add little. Over 10 seeds they cut major collapses by 23% to 34% (from 10.2 to between 6.7 and 7.8 per 1,000 time units), though the stock is run lower: in the single run its minimum fell from 0.64 to 0.53. The earlier claim that stores only delay collapse here was refuted (C-016, D-021).

**Technology.** Budget without technology 0.9 times the natural size, k = 3, 5% of new institutions are technologies, 8,000 time units. Entries are the mean time between major collapses.

| Growth response ε | No technology | Benefit b = 2 | Benefit b = 5 |
| --- | --- | --- | --- |
| 0, needs fixed | 170 | 509 | none seen |
| 0.5 | 170 | 335 | 768 |
| 1, growth fills capacity | 170 | 125 | 151 |

- *Technology helps only if growth leaves headroom.* With fixed needs, technology worth 5 units each ended major collapses altogether. With growth in full proportion, the society became 28% larger and no safer.
- *Collapse destroys most of it.* A major collapse removed 21 to 26 of the 26 to 35 technologies held, because technologies fall with whatever they depend on.
- *It makes collapses slightly deeper.* The share of crises that became major collapses rose from 17% to between 20% and 27% in most runs with technology, since losing a technology during a crisis lowers the budget further.

**Lag between shortfall and shedding.** Instead of shedding at once, a society over budget suffers failures at a rate proportional to its excess. The lag is the time an unfunded institution lasts on average. Runs used the constant draw per institution, g = 0.05 and 8,000 time units. Entries are the lowest level the resource stock reached.

| Lag, in time units | k = 3, sustainable draw | k = 3, unsustainable draw | k = 1, sustainable draw | k = 1, unsustainable draw |
| --- | --- | --- | --- | --- |
| None | 0.75 | 0.64 | 0.75 | 0.62 |
| 2 | 0.75 | 0.63 | 0.74 | 0.61 |
| 20 | 0.75 | 0.62 | 0.73 | 0.55 |
| 100 | 0.74 | 0.60 | 0.72 | destroyed |
| 500 | 0.73 | 0.54 | 0.71 | destroyed |

- *A plausible lag does not produce overshoot.* With lags up to 20 time units, about seven institutional lifetimes, the stock dipped a little lower and the pattern of collapses was unchanged.
- *A very long lag destroys the resource, but only for the loosely connected society.* With k = 1 and an unsustainable draw, lags of 100 or more ran the stock to its floor and it never recovered. With k = 3 this did not happen, because each failure removes a large block of dependents and brings the society back within budget.
- *That outcome exposes a flaw.* After the stock was destroyed the society carried on at 70% to 90% of its natural size, far over budget. In this version being over budget costs only a failure rate, so a slow enough rate lets a society ignore its resources. The result is an artefact of the lag rule and not a finding about societies.
- *Overshoot needs something else.* Classic overshoot comes from growth that continues after resources start to fall. That calls for a population with its own momentum, which the model does not have.
- *Charging the deficit to the resource does not fix the flaw.* In a later test (C-030, refuted; D-023) each unfunded institution drew on the stock as well, over 10 seeds per setting. Once the stock was gone that cost stopped, and the society again sat far over budget at long lags. One unpredicted result: under this rule the society with one dependency per institution destroyed its resource and collapsed at a lag of only 20 time units in all 10 seeds, while the society with three resisted, because its cascades shed load quickly. That is not yet a tested result.
- *The flaw is fixed by shedding at once when the deficit cannot be paid* (C-031, D-024). The lag then holds only while the stock can pay for the deficit; below a stock of 0.05 the society sheds to its budget immediately. Over 10 fresh seeds no society sat over budget with its stock gone. The society with one dependency per institution again overshot at lags of 20 or more, in every seed, but then did not recover: with problems still arriving at the full rate, any regrowth put it over its tiny budget, so it stayed at about a tenth of its natural size with the stock pinned at the threshold, a poverty trap. The society with three dependencies did not overshoot at lags of 20 or 100. Tested on 10 further fresh seeds as C-032, both results held: every k = 1 society overshot and stayed at about 0.11 of its natural size with no recovery of the stock, and no k = 3 society brought its stock below 0.3 (C-032, supported). So a lag does produce overshoot and collapse, as C-019 predicted, for the loosely connected society; the interdependent one is protected by its own cascades. The trap depends on problems arriving at a fixed rate however poor the society is. When new problems arrive in proportion to what the society can afford, it does not occur: a society with that rule, set to run in deficit almost all the time under a long lag, kept its stock at about two-thirds instead of a twentieth, close to the level a simple balance of regrowth and draw predicts (C-034, C-035). The trap is a consequence of the assumption that problems keep coming whatever a society can afford, not of interdependence.
- *With a population, the lag lowers the equilibrium or tips the society over the edge* (C-036). In the population model of Definition 19, without floors, a lagged deficit raises the effective draw per person by about (1 − h)/h. A stable population settles lower (from 0.70 to 0.66 in the steady regime, close to the predicted 0.65), and one that is stable only narrowly is pushed past the stability line of Proposition 7: at a lag of 500 all 10 seeds with k = 1 ended with stock, people and institutions at zero. No society was trapped.
- *Taken together:* how a slow response to shortfall plays out depends on where new problems come from. If they arrive whatever a society can afford, a loosely connected society falls into a lasting poverty trap. If they follow its means, the lag costs it part of its resource. If its population is already near the limit, the lag can cause total, permanent collapse. In every case the interdependent society (k = 3) was protected, because each failure sheds a large block and brings it back within its budget quickly.

**Limits.**

- *No population.* Resource pressure comes from the number of institutions, not people, and the growth response is imposed, not derived.
- *Instant adjustment rules out overshoot.* A lag between shortfall and shedding was then tested and did not produce overshoot either. The missing ingredient is a population whose growth continues after resources begin to fall, which is added in the Population section.
- *One run per cell.* Entries rest on 2 to 100 collapses each and should be read as rough.
- *Technologies that conserve resources, and cultural settings, are not yet tested.*

## Cultural settings

Of four cultural settings tested, willingness to abolish old institutions had by far the largest effect on the collapse rate, adopting technology and restraining growth mattered only together, and repairing lost supports mattered least. The ranking depends on the ranges chosen for each setting, and all results are simulation.

**Definition 18 (Cultural settings).** A culture is four numbers.

- *Retirement:* the rate at which institutions with no dependents are abolished. The baseline is 1.
- *Adoption:* the share of new institutions that are technologies, each adding 3 to the budget.
- *Growth response ε:* how far growth fills new capacity, as in Definition 17. Restraint is ε = 0.
- *Repair:* the rate at which an institution that has lost a support attaches to a new one.

The society has k = 3 under the two-of-three failure rule, with a budget before technology of 0.8 times its natural size at baseline. Each case was run twice for 8,000 time units.

**One setting at a time.** The others are held at retirement 1, adoption 5%, ε = 0.5 and no repair. Entries are major collapses per 1,000 time units, in the order of the values tested.

| Setting | Values tested | Major collapses per 1,000 time units |
| --- | --- | --- |
| Retirement | 0.7, 0.85, 1.0, 1.2, 1.4 | 20.3, 12.5, 4.9, 0.3, 0 |
| Adoption | 0%, 2%, 5%, 10%, 20% | 8.9, 8.3, 4.9, 1.7, 0 |
| Growth response ε | 0, 0.25, 0.5, 0.75, 1 | 3.1, 3.3, 4.9, 7.8, 9.0 |
| Repair | 0, 0.02, 0.05, 0.2, 1.0 | 4.9, 4.0, 4.1, 3.4, 2.9 |

**All sixteen combinations** of a low and a high level of each setting. The effect is the factor by which the collapse rate changes, averaged over the other three settings.

| Change | From | To | Collapse rate multiplied by |
| --- | --- | --- | --- |
| Abolish more readily | 0.8 | 1.25 | 0.03 |
| Restrain growth | ε = 1 | ε = 0 | 0.26 |
| Adopt more technology | 1% | 10% | 0.35 |
| Repair lost supports | 0 | 0.2 | 0.78 |

**Four profiles** from those sixteen:

| Retirement | Adoption | Growth | Repair | Major collapses per 1,000 time units |
| --- | --- | --- | --- | --- |
| Reluctant | Low | Unrestrained | None | 20.9 |
| Reluctant | Low | Restrained | Yes | 15.5 |
| Ready | High | Unrestrained | None | 0.8 |
| Ready | High | Restrained | Either | 0 |

**Findings.**

- *Abolishing old institutions dominates.* A society that retires them at 0.8 of the baseline rate collapses about 30 times more often than one at 1.25. This is Theorem 2 at work: the retirement rate sets the society's natural size, so slower retirement means a larger society against the same budget.
- *Technology and restraint work only together.* With reluctant retirement, high adoption and unrestrained growth gave 18.2 collapses per 1,000 time units, hardly better than low adoption. High adoption with restrained growth gave 2.7.
- *Repair helps least.* Full repair cut the share of weakened institutions from 29% to 1% but lowered major collapses by only about 40%. The society grew slightly larger and had more small crises.
- *Preserving the old is not rewarded here.* The profile that keeps old institutions, adopts little, restrains growth and repairs supports collapsed almost as often as the worst one.

**The same test under the soft rule.** Here k = 3 and an institution falls only when all three supports are lost, so the society ends when its last founder goes (Proposition 3). A fifth setting is added. *Renewal* is the share of new institutions founded to stand alone, with no supports, so that they act as new founders. Each case was run three times for 30,000 time units, at a natural size of 300.

| Setting | Values tested | Major collapses per 1,000 time units |
| --- | --- | --- |
| Retirement | 0.7, 0.85, 1.0, 1.2, 1.4 | 6.5, 3.3, 1.3, 0.1, 0 |
| Adoption | 0%, 2%, 5%, 10%, 20% | 2.6, 2.0, 1.3, 0.5, 0 |
| Growth response ε | 0, 0.25, 0.5, 0.75, 1 | 0.6, 1.1, 1.3, 1.8, 2.4 |
| Repair | 0, 0.02, 0.05, 0.2, 1.0 | 1.3, 1.8, 1.6, 1.8, 1.8 |
| Renewal | 0%, 0.1%, 0.3%, 1%, 3% | 1.3, 1.3, 1.1, 0.3, 0 |

- *The first three settings act as before.* Readier retirement, more adoption and restrained growth each lower the collapse rate, with retirement again the strongest.
- *Repair makes things slightly worse.* Replacing lost supports cannot save a society from losing its founders, by the argument of Proposition 3: the oldest institution has nothing older to attach to. Repair also keeps the society larger, which brings more crises and so more random failures, and the collapse rate rose by about 40%.
- *Renewal of foundations nearly ends collapse.* When 3% of new institutions are founded to stand alone, no major collapse occurred in the 90,000 time units of the runs above, but over 10 seeds of 30,000 there were 2, a cut of over 99% (C-018 refuted on that wording; C-029). At 1% the rate fell fourfold.
- *The prediction was half right.* Care of foundations was expected to matter more under this rule. It does, but only as the founding of new self-standing institutions. Maintaining the supports of existing ones does not help.

**Limits.**

- *The ranges are arbitrary.* Retirement was varied by a factor of about 1.5 and adoption by a factor of 10. A different choice of ranges would change the ranking, so only the direction of each effect is firm.
- *The retirement effect is mechanical.* The model has no cost of abolishing an institution and no benefit from keeping one, beyond its dependents.
- *Repair is free.* A real society pays to maintain its foundations.
- *This uses one failure rule.* The first three tables use the two-of-three rule and the last uses the soft rule. Renewal is free in the model: an institution that depends on nothing costs no more than any other.

## Population

With population as its own variable the model shows overshoot for the first time: when people draw heavily on the resource and their numbers respond slowly, the population overshoots once and destroys the resource for good. In steadier conditions population changes nothing by itself, but sudden harvest failures now hit the interdependent society about three times harder than the loosely connected one.

**Definition 19 (Population).** Let p be the population relative to the pristine capacity of the land, and ρ the resource stock. People multiply at rate r towards the capacity the stock allows, and each person draws a fixed amount d from the stock. The arrival rate of new institutions and the budget are both proportional to p. The budget is set to 1.2 times the natural size at equilibrium, so that a steady society has no crises.

```latex
\frac{dp}{dt} = r\,p\left(1 - \frac{p}{\rho}\right), \qquad \frac{d\rho}{dt} = g\,\rho\,(1-\rho) - d\,p
```

**Proposition 7 (Stability of the population).** The equations have the equilibrium p = ρ = 1 − d/g. It is stable if and only if d < g and 2d < r + g.

**Proof.** At the equilibrium the matrix of partial derivatives has rows (−r, r) and (−d, 2d − g). Its determinant is r(g − d) and its trace is 2d − r − g. The equilibrium is stable exactly when the determinant is positive and the trace negative. ∎

The condition fails when the draw is heavy and the population responds slowly. Then a growing population passes its sustainable level before the falling stock pulls it back.

**Remark (population cancels in steady conditions).** Arrivals and budget are both proportional to p, so the load factor does not depend on p. A steady population of any size leaves the institutional results unchanged.

**Expansion from a small start**, with g = 0.10 and no institutions:

| r | d | Stable by Proposition 7 | Peak population, as a multiple of the sustainable level | Outcome |
| --- | --- | --- | --- | --- |
| 0.05 | 0.03 | Yes | 1.03 | Settles |
| 0.05 | 0.06 | Yes | 1.39 | Overshoots, then settles |
| 0.02 | 0.065 | No | 1.36 | Resource destroyed |
| 0.02 | 0.08 | No | 2.10 | Resource destroyed |
| 0.01 | 0.09 | No | 3.53 | Resource destroyed |

- *Overshoot is real and can be survived.* In the second row the population rises 39% above what the land can sustain, falls back and settles.
- *Past the stability line it is fatal.* In the last three rows the stock is driven to zero and never recovers, and the population follows it down. With institutions added, the original simulation kept the society at 10% to 20% of its potential size, but only because of floors built into it (BUG-004). Integrated without floors, the stock, the population and every institution reach zero and stay there, in every one of 10 seeds for both k (C-033).
- *This is the nearest thing to a great filter in the model.* The collapse is permanent because logistic regrowth starts from what is left, and from nothing it gives nothing. A resource with a refuge that could reseed it would recover.

**Harvest failures.** In the first, steady regime, the stock loses a fixed share at random, on average every 200 time units, for 9,000 time units. Entries are major collapses, with the mean loss per crisis in brackets.

| Share of stock lost | k = 3 | k = 1 |
| --- | --- | --- |
| 30% | 1 (17%) | 0 (no crises) |
| 50% | 8 (27%) | 2 (4%) |
| 70% | 25 (32%) | 10 (6%) |

The 30% row comes from `src/pop.py C` (`results/pop_C.txt`); the 50% and 70% rows and the bracketed losses came from a modified run that was not saved. The multi-seed reruns below cover all three loss sizes over 10 seeds.

- *Sudden shortfalls hit the interdependent society harder.* A harvest failure lowers the population, which lowers the budget, which forces shedding. With k = 3 each crisis removes about a quarter of the society, against about a twentieth with k = 1.
- *This is where the earlier prediction holds.* Steady depletion did not hurt the interdependent society more, but sudden loss does.
- *Institutions that raise the land's capacity deepen the fall.* When institutions add to the capacity for people, losing them lowers that capacity. With this feedback a 30% harvest failure cut the population to 55% of its level, against 70% without it. The number of major collapses was about the same.

**Limits.**

- *Permanent collapse depends on the regrowth law.* It follows from logistic regrowth having no floor, which is a modelling choice.
- *Each person draws a fixed amount.* People who cut consumption as the stock falls would be more stable.
- *The growth response is still imposed.* Institutions and budget are tied to population by assumption, which amounts to full growth response in the sense of Definition 17.
- *One run per cell*, and the population follows smooth equations with no chance variation of its own.

## Irreversible losses

A resource that never regrows produces a slow, predictable decline rather than a cliff, with collapses growing more frequent as the budget falls. Technology that cannot be re-created once destroyed makes the collapses that destroy it deeper, but in these runs it did not clearly make collapse more frequent than never having had it. Results are simulation over 10 or 20 seeds per case, each tested against a prediction recorded before the run.

**A resource that does not regrow** (C-026). Definition 15 with no regrowth (g = 0), N₀ = 600, B = 1.3, d = 0.005. The stock is held at 1 until the society settles, then depletion starts at t₀. While the society is at its natural size the stock falls as e^(−d(t − t₀)), so the budget meets the natural size at t₁ ≈ t₀ + ln(B)/d. From then on crises hold the society at a share β of its budget, and

```latex
\frac{d\rho}{dt} = -d\beta B \rho^{2}, \qquad N(t) \approx \frac{\beta N_0}{1 + d\beta\,(t - t_1)}
```

| | k = 1 | k = 3 | Predicted |
| --- | --- | --- | --- |
| t₁ − t₀ | 53.9 | 55.9 | 52.5 |
| β (size ÷ budget after t₁) | 0.880 | 0.766 | measured |
| Largest deviation from the decline law, windows of 100 over 600 time units | 3.2% | 7.7% | under 15% |
| Major collapses per time unit, first 1/d after t₁ | 0.045 | 0.032 | |
| Major collapses per time unit, second 1/d after t₁ | 0.139 | 0.102 | higher |

- *The decline is hyperbolic.* Size halves roughly every 1/(dβ) time units after t₁, as predicted. The share β is close to constant even as the budget falls to a quarter of the natural size.
- *Collapses become more frequent.* The rate of major collapse roughly triples between the first and second 1/d after t₁, since the budget falls further below the natural size.
- *There is no single permanent collapse.* Unlike Proposition 7, nothing here destroys the society at once. It shrinks without limit and collapses more and more often.

**Knowledge that cannot be rebuilt** (C-025, refuted). Definition 17 at k = 3, budget without technology 0.9 times natural size, 5% technologies, b = 5, ε = 0.5. Technologies come in K kinds; a kind is lost for good when failure destroys its last living copy, though retirement never loses one. Runs of 40,000 time units; the comparison society has no technology.

| | K = 20 | K = 40 | K = 80 | No technology |
| --- | --- | --- | --- | --- |
| Seeds in which every kind was lost | 6 of 10 | 8 of 10 | 9 of 10 | |
| Major collapses to exhaustion ÷ (K/L) | 0.62 | 0.59 | 0.64 | |
| Mean loss in major collapses that lost a kind | 0.84 | 0.81 | 0.81 | 0.73 |
| Major collapses per 1,000 time units while kinds were being lost | 1.09 | 1.40 | 1.07 | 0.86 |

L is the mean number of kinds lost per major collapse in the same run.

- *Knowledge goes in a few collapses.* Every kind was lost within about 0.6 K/L major collapses, faster than predicted, probably because kinds are also lost in minor crises.
- *Its loss deepens collapse.* A major collapse that destroys technology removes about 81% to 84% of the society, against 73% without technology, because losing technology lowers the budget in the middle of the crisis.
- *The prediction that losing it is worse than never having had it failed.* Collapses were more frequent while knowledge was being lost for every K, but by less than the variation between seeds (C-025, condition (c)).
- *A pattern that did not replicate.* In these 10 seeds larger pools were used up more often, which suggested that duplication of knowledge matters more than its quantity. Recorded as C-027 and tested on 20 new seeds with K from 10 to 160, the trend did not appear: the share of seeds that used up the pool was 0.70, 0.85, 0.60, 0.75 and 0.85 (C-027, refuted).
- *Copies are destroyed almost independently.* In a major collapse that destroys a fraction f of the technologies held, a kind with c copies at its onset was lost with probability close to f^c:

| Copies at onset | Kinds | Share lost | Expected, f^c |
| --- | --- | --- | --- |
| 1 | 3,941 | 0.632 | 0.668 |
| 2 | 1,556 | 0.434 | 0.483 |
| 3 | 826 | 0.320 | 0.360 |

  The observed share is below the expected one at every copy count up to about 40, so kinds survive slightly more often than independent destruction implies. The reason is not known.

**Limits.**

- *One setting for each.* The results hold at the parameters above; neither was varied.
- *Technology kinds are interchangeable.* Every kind adds the same benefit, and new ones are drawn uniformly. Real knowledge builds on earlier knowledge.
- *Nothing replaces what is lost.* No new kinds are invented, and the resource has no substitute.

## Multi-seed reruns

Every simulation result above was rerun over 10 seeds against the falsification conditions recorded for it (`src/multiseed.py`, `results/multiseed_*`, D-021). Most held; two claims were stated more strongly than their single runs supported.

| Result | Over 10 seeds | Outcome |
| --- | --- | --- |
| Natural size, k = 1 (ν = 2000) | N/ν = 2.712 (sd 0.016), leaf fraction 0.370 | Held |
| Natural size, k = 2, 3 | 0.994 and 0.992 of keν, still rising slowly at t = 4,000 | Held |
| The core is old and fragile | Median core age 2,393 of 2,400; 30 failures remove 95% (k = 2) and 100% (k = 3) | Held |
| A shock reopens lock-in | Recovery cohort 0.67ν to 3.45ν surviving, equilibrium cohort 0.02ν | Held |
| Collapse from within, budget 0.85 keν | 250 to 397 major collapses per seed; mean gap 78 (k = 2), 112 (k = 3) | Held |
| Depletion acts as a lower budget | Within the spread of the equivalent fixed budget in all four cases | Held (now C-028) |
| Stores only delay collapse under unsustainable use | Stores cut major collapses by 23% to 34% | Refuted (C-016) |
| Technology helps only if growth does not absorb it | ε = 0.5: 7.0 to 4.4 (b = 2) and 1.1 (b = 5) per 1,000; ε = 1: no change | Held |
| Retirement dominates; repair hurts under the soft rule | Retirement factor 0.03 against 0.26 to 0.68; repair raises the rate 1.34 to 1.8 | Held |
| 3% renewal ends collapse | 2 major collapses in 300,000 time units | Refuted (C-018); restated as C-029 |
| Harvest failures hit k = 3 harder | Ratio 5.9 (3.8–12.3) at a 50% loss, 2.7 (2.3–3.3) at 70% | Held |
| World model: conquest risk rises with age | Weibull shape 1.62 (sd 0.02) | Held |
| World model: fitted on half the states, tested on the other | Same parameters chosen; KS distance 0.044 | Held, but the coarse grid weakens the test |

## Numerical checks

Every proved formula agrees with Monte Carlo simulation to within sampling error. Costs are exponential with μ = 1 in the first two rows and equal to 1 in the next three.

| Result | Parameters | Predicted | Simulated |
| --- | --- | --- | --- |
| Theorem 1, E\[τ\] | λ = 1, Ē = 50 | 51.0 | 50.99 |
| Corollary 1, collapse probability | λ = 1, g = 2, Ē = 0 | 0.500 | 0.497 |
| Theorem 2 part 5, E\[τ\] | λ = 1, δ = 0.1, K = 15 | 67.7 | 67.4 |
| Theorem 2 part 5, E\[τ\] | λ = 1, δ = 0.1, K = 18 | 217.2 | 219.5 |
| Theorem 2 part 3, t\* | λ = 2000, δ = 1, Ē = 1000 | 0.6931 | 0.6932 |
| Proposition 1, leaf fraction | k = 2, N = 100,000 | 0.333 | 0.332 |
| Proposition 2, P(S ≥ 10) | k = 1, N = 200,000 | 0.100 | 0.0998 |

In the first row the prediction is exact because exponential costs have a memoryless overshoot, so E\[τ\] = (Ē + μ)/(λμ). Raising K from 15 to 18 with the same λ and δ more than triples the lifetime, which is the exponential regime of Theorem 2 at small scale.

## Open questions

Theorems 1 and 2 are standard renewal, ruin and queueing theory applied to a new setting; new mathematics begins with Theorem 3, Conjecture 3 and the items below.

- **Prove Conjecture 3.** Lock-in and the lower bound on the core are now Theorems 5 and 6. Still open: that the finite system converges to the mean-field model, and that the core erodes when N exceeds keν, which would make N = keν exact.
- **How does k scale?** The ageing statement depends entirely on whether dependencies per institution grow with complexity. This needs a model of why institutions depend on each other, and it is testable against historical data.
- **Cascade law for k ≥ 2.** Turn the N^(−1/k) heuristic into a theorem and find the full size distribution.
- **Endogenous problems.** Here λ is constant. If complexity itself generates problems, so that λ grows with N, the load factor rises with age even under free retirement.
- **The benefit side.** The model does not say why a society solves a given problem or what it gains. Adding a payoff per institution would let diminishing returns be derived instead of assumed.
- **Collapse as a cascade.** Now simulated under Definition 12, and under softer failure rules in Definition 13. Still missing: unequal costs, repair of lost supports, and a principled choice of failure rule.
- **Calibration.** The lifespan law has been compared with the raw state lifespans. Still to do: explain why the two datasets need different k, explain the long peace under an overarching order such as the Western Zhou, which the world model has to impose by hand, and estimate λ, μ, δ and Ē for real polities to test whether lifetimes sort by ρ.
