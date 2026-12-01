"""C-025: knowledge that cannot be rebuilt (RM-M4).

Single society as in res3.py (technology, Definition 17), with one change: technologies come in K kinds,
and a kind whose last living instance is destroyed by failure is lost for good.

  institutions: constrained retirement (leaves only, rate 1), k parents, harsh failure rule, cost 1 each
  budget:       B*N0 + b*(living technologies)          (resource held fixed at 1)
  growth:       arrival rate = lam0 * (budget / (B*N0))**eps, floored at 0.05*lam0
  technology:   with probability tau a new institution is a technology, of a kind drawn uniformly from
                the kinds not yet lost; once every kind is lost it is an ordinary institution instead.
                Technologies are retirable like any other institution (tech_retire=True in res3.py).
  loss rule:    retirement never loses a kind; a kind is lost when failure destroys its last living instance.

With K=None the pool is unlimited and nothing is ever lost; the random draws are then identical to
res3.run(3, 600, 0.9, 0.05, 0.0, T, seed, tau, b, static_rho=1.0, eps=eps, tech_retire=True),
which lets the stored results/e3b.txt be reproduced as a check (--check).

Spread between seeds (falsification conditions (b) and (c) of C-025): the two groups are different
societies, so the spread is the larger of the two across-seed standard deviations.

Usage (from src/):
  python3 irrev_tech.py                    # full C-025 run: K = 20, 40, 80 and the baseline, seeds 1-10
  python3 irrev_tech.py --seeds 1 2 --T 4000 --K 20      # smaller run
  python3 irrev_tech.py --check            # reproduce the eps = 0.5, b = 5 line of results/e3b.txt
"""
import argparse, json, math, random, statistics
from multiprocessing import Pool


def run(K, seed, T=40000.0, k=3, N0=600, B=0.9, tau=0.05, b=5.0, eps=0.5, sample=20.0):
    """One society. K = number of kinds (None: unlimited, reversible). Returns crises, series, exhaustion time.

    crises: list of (t, fraction of society lost, technologies lost, kinds lost for good)
    series: list of (t, size/N0, living technologies, budget/N0, kinds lost so far)
    """
    rng = random.Random(seed)
    nu = N0/(k*math.e); lam0 = nu
    alive = []; pos = {}; parents = {}; children = {}; tech = set()
    leaves = []; lpos = {}
    kind = {}                                   # technology id -> its kind
    count = {}                                  # kind -> living instances
    available = list(range(K)) if K else None   # kinds not yet lost
    apos = {x: x for x in available} if K else None
    t_ex = None
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        if i in lpos:
            p = lpos.pop(i); last = leaves.pop()
            if last != i: leaves[p] = last; lpos[last] = p
    def rem_alive(i):
        p = pos.pop(i); last = alive.pop()
        if last != i: alive[p] = last; pos[last] = p
    def lose_kind(c):
        p = apos.pop(c); last = available.pop()
        if last != c: available[p] = last; apos[last] = p
    nid = 0; t = 0.0; crises = []; series = []; nexts = 0.0
    def budget(): return B*N0 + b*len(tech)
    while t < T:
        lam = lam0
        if eps: lam = lam0*max(0.05, budget()/(B*N0))**eps
        nl = len(leaves)
        rate = lam + nl
        dt = rng.expovariate(rate); t += dt
        while t >= nexts:
            series.append((nexts, len(alive)/N0, len(tech), budget()/N0, (K - len(available)) if K else 0)); nexts += sample
        if rng.random() < lam/rate:
            ps = rng.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; children[i] = set()
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i)
            if tau and rng.random() < tau and (not K or available):
                tech.add(i)
                if K:
                    c = available[rng.randrange(len(available))]
                    kind[i] = c; count[c] = count.get(c, 0) + 1
            add_leaf(i)
        elif nl:
            i = leaves[rng.randrange(nl)]; rem_leaf(i); rem_alive(i)
            if i in tech:
                tech.discard(i)
                if K: count[kind.pop(i)] -= 1          # retired: the kind is kept even at zero instances
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]
        if len(alive) > budget():
            n0 = len(alive); t0 = len(tech); kinds_lost = 0
            while len(alive) > budget() and alive:
                j = alive[rng.randrange(len(alive))]
                doomed = {j}; stack = [j]
                while stack:
                    x = stack.pop()
                    for y in children[x]:
                        if y not in doomed: doomed.add(y); stack.append(y)
                for x in doomed:
                    rem_alive(x); rem_leaf(x)
                    if x in tech:
                        tech.discard(x)
                        if K:
                            c = kind.pop(x); count[c] -= 1
                            if count[c] == 0 and c in apos:   # last instance destroyed by failure
                                lose_kind(c); kinds_lost += 1
                for x in doomed:
                    for p in parents[x]:
                        if p not in doomed:
                            children[p].discard(x)
                            if not children[p]: add_leaf(p)
                    del parents[x]; del children[x]
            crises.append((t, 1 - len(alive)/n0, t0 - len(tech), kinds_lost))
            if K and not available and t_ex is None: t_ex = t
    return crises, series, t_ex


def measure(K, crises, t_ex, T, burn=500.0):
    """Per-run quantities used by the falsification conditions of C-025."""
    major = [c for c in crises if c[0] > burn and c[1] >= 0.5]
    out = dict(majors=len(major), rate=len(major)/(T - burn),
               mean_major_loss=statistics.mean(c[1] for c in major) if major else None,
               t_ex=t_ex)
    if not K:
        return out
    before = [c for c in major if t_ex is None or c[0] <= t_ex]
    losing = [c for c in major if c[3] > 0]
    out.update(
        n_to_exhaustion=len(before) if t_ex is not None else None,
        L=statistics.mean(c[3] for c in before) if t_ex is not None and before else None,
        mean_loss_losing=statistics.mean(c[1] for c in losing) if losing else None,
        kinds_lost_in_minor=sum(c[3] for c in crises if c[1] < 0.5))
    if t_ex is not None and out['L']:
        out['K_over_L'] = K/out['L']
    first = next((c[0] for c in major if c[3] > 0), None)
    if first is not None and t_ex is not None and t_ex > first:
        later = [c for c in major if first < c[0] <= t_ex]
        out['window'] = t_ex - first
        out['window_rate'] = len(later)/(t_ex - first)
    return out


def job(args):
    K, seed, T = args
    crises, series, t_ex = run(K, seed, T)
    return K, seed, measure(K, crises, t_ex, T)


def stats(v):
    v = [x for x in v if x is not None]
    if not v: return None, None, 0
    return statistics.mean(v), (statistics.stdev(v) if len(v) > 1 else 0.0), len(v)


def check():
    """Reversible pool must reproduce results/e3b.txt, eps = 0.5, b = 5 (seed 5, 8,000 time units)."""
    crises, series, _ = run(None, 5, T=8000.0)
    cr = [c for c in crises if c[0] > 500.0]
    major = [c for c in cr if c[1] >= 0.5]
    gaps = [y[0] - x[0] for x, y in zip(major[:-1], major[1:])]
    s = [x for x in series if x[0] > 500.0]
    print(f"majors {len(major)}, gap {statistics.mean(gaps):.0f}, crises/time {len(cr)/7500:.3f}, "
          f"mean loss in major {statistics.mean(c[1] for c in major):.2f}, size {statistics.mean(x[1] for x in s):.2f}, "
          f"technologies {statistics.mean(x[2] for x in s):.0f}, lost per major {statistics.mean(c[2] for c in major):.0f}")
    print("stored:  majors 10, gap 768, crises/time 0.005, mean loss in major 0.79, size 1.06, technologies 35, lost per major 26")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--K", type=int, nargs="+", default=[20, 40, 80])
    ap.add_argument("--seeds", type=int, nargs="+", default=list(range(1, 11)))
    ap.add_argument("--T", type=float, default=40000.0)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--out", help="write per-seed results as JSON to this path")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        check(); raise SystemExit
    jobs = [(K, s, a.T) for K in [None] + a.K for s in a.seeds]
    with Pool(a.procs) as pool: res = pool.map(job, jobs, chunksize=1)
    by = {}
    for K, s, m in res: by.setdefault(K, []).append(dict(seed=s, **m))
    base = by[None]
    bl_mu, bl_sd, _ = stats([r['mean_major_loss'] for r in base])
    br_mu, br_sd, _ = stats([r['rate'] for r in base])
    print(f"C-025. k=3, B=0.9, tau=0.05, b=5, eps=0.5, T={a.T:.0f}, seeds {a.seeds}")
    print(f"baseline (no technology): major rate {1000*br_mu:.2f} per 1000 (sd {1000*br_sd:.2f}), mean major loss {bl_mu:.3f} (sd {bl_sd:.3f})")
    for K in a.K:
        r = by[K]
        ex = [x for x in r if x['t_ex'] is not None]
        print(f"\nK={K}: pool used up in {len(ex)} of {len(r)} seeds")
        ratio = [x['n_to_exhaustion']/x['K_over_L'] for x in ex if x.get('K_over_L')]
        if ratio:
            print(f"  (a) major collapses to exhaustion / (K/L): median {statistics.median(ratio):.2f} "
                  f"[per seed: {', '.join(f'{v:.2f}' for v in ratio)}]  fires if outside 0.5-2"
                  + ("; also fires if fewer than half the seeds exhaust" if K == 20 else ""))
        m, sd, n = stats([x['mean_loss_losing'] for x in r])
        if n:
            print(f"  (b) mean loss in majors losing a kind {m:.3f} (sd {sd:.3f}, {n} seeds) vs baseline {bl_mu:.3f}: "
                  f"difference {m - bl_mu:+.3f}, spread {max(sd, bl_sd):.3f}  fires unless difference > spread")
        m, sd, n = stats([x.get('window_rate') for x in r])
        if n:
            print(f"  (c) major rate from first loss to exhaustion {1000*m:.2f} per 1000 (sd {1000*sd:.2f}, {n} seeds) vs baseline {1000*br_mu:.2f}: "
                  f"difference {1000*(m - br_mu):+.2f}, spread {1000*max(sd, br_sd):.2f}  fires unless difference > spread")
    if a.out:
        json.dump({str(K): v for K, v in by.items()}, open(a.out, "w"), indent=1)
