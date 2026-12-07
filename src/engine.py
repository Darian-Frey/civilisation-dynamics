"""Unified simulation engine for a single society (F-013, IMP-001).

One dependency graph and one event loop, with options in place of the script families cycles*.py, res*.py,
lag.py, culture*.py and pop.py. Definitions follow MODEL.md; option names follow the scripts they replace.
The old scripts stay as the source of the stored results; this engine agrees with them statistically, not draw
for draw (engine_check.py, D-022).

  Society     the graph: alive set, parents, children, leaves, supports lost, technologies, weakened set.
              check() verifies architectural invariant 7 and the bookkeeping behind it.
  simulate()  the Gillespie loop over a Config; returns a Result with crises, a sampled series and averages.

Event rates in the loop:
  arrival   nu * popfactor * max(0.05, budget / base)^eps     (base: the budget with no technology and full stock)
  retire    retire * number of leaves                        (constrained retirement, Definition 8)
  repair    repair * number of weakened institutions         (Definition 18)
  shed      lag * max(0, N - budget)                          (lagged shedding, lag.py; with deficit = 0 BUG-003 applies)
  tick      1 when a population is modelled, so its equations advance even when little else happens (pop.py)
Continuous variables (resource stock, stores, population) are advanced by an Euler step over each waiting time.
Unless lag is set, after every event institutions fail at random, with their cascades, until N <= budget
(Definition 12), and only once the store is empty (Definition 16). With lag and pay_floor, the same instant shedding
applies whenever the stock is below pay_floor, since the deficit can no longer be paid (C-031).

Usage:
  from engine import Config, simulate
  r = simulate(Config(k=3, budget=0.85, T=6000), seed=1)
  print(r.summary())
"""
import math, random
from dataclasses import dataclass, field

INF = 10**9


def interpreter():
    """The Python running this process, e.g. 'CPython 3.12.3' or 'PyPy 3.9.18 (PyPy 7.3.15)'. New results files record
    it (D-025): CPython and PyPy iterate sets in different orders, so the same seed gives a different, statistically
    equivalent, run."""
    import platform, sys
    s = f"{platform.python_implementation()} {platform.python_version()}"
    if hasattr(sys, "pypy_version_info"): s += f" (PyPy {'.'.join(map(str, sys.pypy_version_info[:3]))})"
    return s


class Society:
    """Dependency graph under constrained retirement and failure rule m (Definitions 4, 8, 10, 13)."""

    def __init__(self, k, m=1):
        self.k, self.m = k, m
        self.alive, self.pos = [], {}
        self.leaves, self.lpos = [], {}
        self.weak, self.wpos = [], {}
        self.parents, self.children, self.lost, self.thr = {}, {}, {}, {}
        self.tech = set(); self.nid = 0

    @staticmethod
    def _add(L, P, i):
        if i not in P: P[i] = len(L); L.append(i)

    @staticmethod
    def _rem(L, P, i):
        if i in P:
            p = P.pop(i); last = L.pop()
            if last != i: L[p] = last; P[last] = p

    def __len__(self): return len(self.alive)

    def add(self, rng, renew=False, tech=False):
        """A new institution with k parents chosen uniformly among the living (none if renew). An institution with
        fewer than m supports cannot fall by cascade (standalone founders, D-005)."""
        ps = [] if renew else rng.sample(self.alive, min(self.k, len(self.alive)))
        i = self.nid; self.nid += 1
        self.parents[i] = set(ps); self.children[i] = set(); self.lost[i] = 0
        self.thr[i] = self.m if len(ps) >= self.m else INF
        for p in ps:
            if not self.children[p]: self._rem(self.leaves, self.lpos, p)
            self.children[p].add(i)
        self._add(self.alive, self.pos, i); self._add(self.leaves, self.lpos, i)
        if tech: self.tech.add(i)
        return i

    def _remove(self, i):
        self._rem(self.alive, self.pos, i); self._rem(self.leaves, self.lpos, i); self._rem(self.weak, self.wpos, i)
        self.tech.discard(i)

    def retire(self, rng):
        """Retire a uniformly chosen leaf."""
        i = self.leaves[rng.randrange(len(self.leaves))]
        self._remove(i)
        for q in self.parents.pop(i):
            self.children[q].discard(i)
            if not self.children[q]: self._add(self.leaves, self.lpos, q)
        del self.children[i], self.lost[i], self.thr[i]

    def fail(self, j):
        """Institution j fails; every dependent that has now lost m supports falls with it. Returns the number lost."""
        doomed = {j}; stack = [j]
        while stack:
            x = stack.pop()
            for y in self.children[x]:
                if y not in doomed:
                    self.lost[y] += 1
                    if self.lost[y] >= self.thr[y]: doomed.add(y); stack.append(y)
        for x in doomed: self._remove(x)
        for x in doomed:
            for p in self.parents[x]:
                if p not in doomed:
                    self.children[p].discard(x)
                    if not self.children[p]: self._add(self.leaves, self.lpos, p)
            for y in self.children[x]:
                if y not in doomed:
                    self.parents[y].discard(x); self._add(self.weak, self.wpos, y)
        for x in doomed:
            del self.parents[x], self.children[x], self.lost[x], self.thr[x]
        return len(doomed)

    def fail_random(self, rng):
        return self.fail(self.alive[rng.randrange(len(self.alive))])

    def repair(self, rng, tries=12):
        """A weakened institution attaches to an older living one it does not already depend on (Definition 18)."""
        y = self.weak[rng.randrange(len(self.weak))]
        for _ in range(tries):
            p = self.alive[rng.randrange(len(self.alive))]
            if p < y and p not in self.parents[y]:
                self.parents[y].add(p)
                if not self.children[p]: self._rem(self.leaves, self.lpos, p)
                self.children[p].add(y); self.lost[y] -= 1
                if self.lost[y] == 0: self._rem(self.weak, self.wpos, y)
                return

    def check(self):
        """Architectural invariant 7 and the bookkeeping it rests on. Raises AssertionError on any breach."""
        A = set(self.alive)
        assert len(A) == len(self.alive) and all(self.alive[self.pos[i]] == i for i in A) and set(self.pos) == A
        assert set(self.parents) == A == set(self.children) == set(self.lost) == set(self.thr)
        assert set(self.leaves) == {i for i in A if not self.children[i]}, "invariant 7: leaves are not the childless living"
        assert all(self.leaves[self.lpos[i]] == i for i in self.leaves) and len(self.lpos) == len(self.leaves)
        for i in A:
            assert self.parents[i] <= A, "a living institution lists a dead parent"
            assert all(i in self.children[p] for p in self.parents[i])
            assert all(i in self.parents[c] for c in self.children[i])
            assert all(p < i for p in self.parents[i]), "supports must be older"
            assert self.lost[i] >= 0 and self.lost[i] < self.thr[i]
        assert set(self.weak) == {i for i in A if self.lost[i] > 0} and all(self.weak[self.wpos[i]] == i for i in self.weak)
        assert self.tech <= A


@dataclass
class Config:
    k: int = 3                  # dependencies per new institution (rule R(k))
    m: int = 1                  # failure rule: falls after losing m supports (1 harsh, k soft)
    natural: float = 600.0      # natural size N0 = k e nu, which sets the arrival rate nu = N0/(k e)
    budget: float = 0.85        # budget with no technology and a full stock, as a share of N0 (B; h for a population)
    retire: float = 1.0         # retirement rate per leaf
    repair: float = 0.0         # repair rate per weakened institution
    renew: float = 0.0          # share of new institutions founded with no supports
    tau: float = 0.0            # share of new institutions that are technologies
    b: float = 0.0              # budget added by each living technology
    eps: float = 0.0            # growth response
    resource: dict = None       # dict(g=, d=, draw='prop' | 'const', static=None): Definition 15
    stores: float = 0.0         # store cap, in time units of upkeep at the natural size (Definition 16)
    lag: float = None           # shedding rate per institution over budget, instead of instant shedding
    deficit: float = 0.0        # over budget, each unfunded institution draws the resource at deficit x the normal
                                # rate per institution (BUG-003 fix, C-030); 0 keeps lag.py's free deficit
    pay_floor: float = None     # with lag: once the stock is below this, the deficit cannot be paid and the society
                                # sheds to its budget at once (BUG-003 fix, C-031); None keeps lag.py's rule
    population: dict = None     # dict(r=, g=, d=, gamma=0.0, floors=True): Definition 19. floors=True is pop.py with its
                                # floors (BUG-004); floors=False integrates the equations as they stand (C-033)
    harvest: tuple = None       # (mean interval, share of stock lost) for random harvest failures
    T: float = 6000.0
    burn: float = 500.0
    sample: float = 5.0
    rho_floor: float = 1e-3


@dataclass
class Result:
    config: Config
    crises: list = field(default_factory=list)   # (t, share of society lost, technologies lost)
    series: list = field(default_factory=list)   # (t, N, budget, stock, population, technologies, store)
    avg: dict = field(default_factory=dict)       # time averages after burn-in, sizes as shares of N0

    def summary(self):
        c = self.config; cr = [x for x in self.crises if x[0] > c.burn]
        major = [x for x in cr if x[1] >= 0.5]; times = [x[0] for x in major]
        gaps = [b - a for a, b in zip(times[:-1], times[1:])]
        return dict(majors=len(major), rate=1000*len(major)/(c.T - c.burn), crises_per_time=len(cr)/(c.T - c.burn),
                    gap=sum(gaps)/len(gaps) if gaps else float("nan"),
                    major_loss=sum(x[1] for x in major)/len(major) if major else float("nan"), **self.avg)


def simulate(cfg, seed, debug=False):
    """Run one society. With debug=True the graph is checked after every event (slow)."""
    rng = random.Random(seed)
    S = Society(cfg.k, cfg.m); N0 = cfg.natural; nu = N0/(cfg.k*math.e)
    res = cfg.resource or {}; pop = cfg.population
    rho = res.get("static", 1.0) if res.get("static") is not None else 1.0
    p = peq = None
    if pop:
        peq = 1 - pop["d"]/pop["g"]; p = 0.1*peq; rho = 1.0
    W = 0.0; t = 0.0; nexts = 0.0
    next_shock = rng.expovariate(1/cfg.harvest[0]) if cfg.harvest else None
    out = Result(cfg); acc = dict(T=0.0, N=0.0, weak=0.0, tech=0.0, rho=0.0, budget=0.0)

    def popfactor(): return p/peq if pop else 1.0
    def base(): return cfg.budget*N0*popfactor()
    def budget():                                    # a population's stock acts through people, not on the budget (pop.py)
        return (base() + cfg.b*len(S.tech))*(1.0 if pop else rho)

    while t < cfg.T:
        bud = budget()
        lam = nu*popfactor()
        if cfg.eps: lam *= max(0.05, bud/base())**cfg.eps
        R = [lam, cfg.retire*len(S.leaves), cfg.repair*len(S.weak) if S.alive else 0.0,
             cfg.lag*max(0.0, len(S) - bud) if cfg.lag else 0.0, 1.0 if pop else 0.0]
        total = sum(R)
        dt = rng.expovariate(total); t += dt
        # continuous variables
        if pop:
            fl = pop.get("floors", True); r_, g_, d_, gm = pop["r"], pop["g"], pop["d"], pop.get("gamma", 0.0)
            cap = rho*(1 + gm*(len(S)/N0 - 1))
            # deficit (C-036): each unfunded institution eats what the people needed to fund it would draw,
            # p_eq/(h N0) of population each, so cfg.deficit * d * p_eq/(h N0) per institution over budget
            extra = cfg.deficit*d_*max(0.0, len(S) - bud)*peq/(cfg.budget*N0) if cfg.deficit else 0.0
            if fl:
                cap = max(0.02, cap); gr = max(-5*r_, r_*(1 - p/cap))
                p = max(1e-4, p + gr*p*dt); rho = min(1.0, max(0.01, rho + (g_*rho*(1 - rho) - d_*p - extra)*dt))
            else:                                    # BUG-004 fix (C-033): no floors and no cap on decline
                # population: the exact logistic step over dt with the capacity held fixed, stable at any dt
                p = cap*p/(p + (cap - p)*math.exp(-r_*dt)) if cap > 0.0 and p > 0.0 else 0.0
                # stock: Euler step, stopped at zero (it cannot be negative, and logistic regrowth from zero gives zero)
                rho = min(1.0, max(0.0, rho + (g_*rho*(1 - rho) - d_*p - extra)*dt))
        elif res and res.get("static") is None:
            draw = rho if res.get("draw", "prop") == "prop" else 1.0
            unfunded = max(0.0, len(S) - bud) if cfg.deficit else 0.0
            rho = min(1.0, max(cfg.rho_floor, rho + (res["g"]*rho*(1 - rho) - res["d"]*((len(S) + cfg.deficit*unfunded)/N0)*draw)*dt))
        if cfg.harvest and t >= next_shock:
            rho *= 1 - cfg.harvest[1]; next_shock = t + rng.expovariate(1/cfg.harvest[0])
        if cfg.stores:
            W = min(cfg.stores*N0, max(0.0, W + (budget() - len(S))*dt))
        if t > cfg.burn:
            acc["T"] += dt; acc["N"] += len(S)*dt; acc["weak"] += len(S.weak)*dt; acc["tech"] += len(S.tech)*dt
            acc["rho"] += rho*dt; acc["budget"] += budget()*dt
        while t >= nexts:
            out.series.append((nexts, len(S), budget(), rho, p, len(S.tech), W)); nexts += cfg.sample
        # the event
        u = rng.random()*total
        if u < R[0]:
            renew = bool(cfg.renew) and rng.random() < cfg.renew
            tech = bool(cfg.tau) and rng.random() < cfg.tau
            S.add(rng, renew=renew, tech=tech)
        elif u < R[0] + R[1]:
            S.retire(rng)
        elif u < R[0] + R[1] + R[2]:
            S.repair(rng)
        elif u < R[0] + R[1] + R[2] + R[3]:
            n0, t0 = len(S), len(S.tech); S.fail_random(rng)
            out.crises.append((t, 1 - len(S)/n0, t0 - len(S.tech)))
        # instant shedding (Definition 12), once the store is empty
        unpayable = cfg.lag and cfg.pay_floor is not None and rho < cfg.pay_floor
        if (not cfg.lag or unpayable) and S.alive and len(S) > budget() and W <= 0.0:
            n0, t0 = len(S), len(S.tech)
            while S.alive and len(S) > budget():
                S.fail_random(rng)
            out.crises.append((t, 1 - len(S)/n0, t0 - len(S.tech)))
        if debug:
            S.check()
            if cfg.lag and cfg.pay_floor is not None and rho < cfg.pay_floor:     # BUG-003: no deficit once it cannot be paid
                assert len(S) <= budget() or not S.alive, "over budget with the stock below pay_floor"
    T = acc["T"] or 1.0
    out.avg = dict(size=acc["N"]/T/N0, weak=acc["weak"]/max(acc["N"], 1e-9), tech=acc["tech"]/T, rho=acc["rho"]/T,
                   budget=acc["budget"]/T/N0)
    return out
