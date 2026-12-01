"""C-026: a resource that does not regrow (RM-M4).

Single society as in res.py (Definition 15) with no regrowth and draw proportional to size:

  institutions: constrained retirement (leaves only, rate 1), k parents, harsh failure rule, cost 1 each
  resource:     d rho/dt = -d * (N/N0) * rho   from t0 on; rho held at 1 before t0 so the society can settle
  budget:       B * N0 * rho  (institutions the society can carry)

Measured, as in the claim:
  t1    first time the budget is at or below the natural size N0 (B*rho <= 1); predicted t0 + ln(B)/d
  beta  time average of size / budget over [t1, t1 + 3/d]
  size  averaged over windows of length 1/(2d) from t1 to t1 + 3/d, against the window average of
        beta*N0/(1 + d*beta*(t - t1)), which is N0/(d*w) * ln((1 + d*beta*(t_b - t1)) / (1 + d*beta*(t_a - t1)))
  rate  major collapses (a crisis losing at least half the society) in [t1, t1 + 1/d] and [t1 + 1/d, t1 + 2/d]

Seed aggregation (falsification conditions of C-026):
  (a) the mean over seeds of t1 - t0 against ln(B)/d, 15% tolerance
  (b) the mean over seeds of each window's average size against the curve with the mean beta, 15% tolerance
  (c) paired per seed: the condition fires unless the mean of (second rate - first rate) exceeds the
      standard deviation of that difference across seeds

Usage (from src/):
  python3 irrev_res.py                      # full C-026 run: k = 1 and 3, seeds 1-10
  python3 irrev_res.py --k 3 --seeds 1 2    # smaller run
"""
import argparse, json, math, random, statistics
from multiprocessing import Pool


def run(k, seed, N0=600, B=1.3, d=0.005, t0=1000.0, T=None, sample=1.0):
    """One society. Returns crises [(t, fraction lost)] and series [(t, size, budget, rho)]."""
    if T is None: T = t0 + math.log(B)/d + 3/d + 200.0
    rng = random.Random(seed)
    nu = N0/(k*math.e); lam = nu
    alive = []; pos = {}; parents = {}; children = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        if i in lpos:
            p = lpos.pop(i); last = leaves.pop()
            if last != i: leaves[p] = last; lpos[last] = p
    def rem_alive(i):
        p = pos.pop(i); last = alive.pop()
        if last != i: alive[p] = last; pos[last] = p
    rho = 1.0; nid = 0; t = 0.0; crises = []; series = []; nexts = 0.0
    def budget(): return B*N0*rho
    while t < T:
        nl = len(leaves)
        rate = lam + nl
        dt = rng.expovariate(rate)
        if t + dt > t0:                                   # draw only after t0, Euler step over the waiting time
            rho -= d*(len(alive)/N0)*rho*(t + dt - max(t, t0)); rho = max(1e-9, rho)
        t += dt
        while t >= nexts:
            series.append((nexts, len(alive), budget(), rho)); nexts += sample
        if rng.random() < lam/rate:
            ps = rng.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; children[i] = set()
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i); add_leaf(i)
        elif nl:
            i = leaves[rng.randrange(nl)]; rem_leaf(i); rem_alive(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]
        if len(alive) > budget():
            n0 = len(alive)
            while len(alive) > budget() and alive:
                j = alive[rng.randrange(len(alive))]
                doomed = {j}; stack = [j]
                while stack:
                    x = stack.pop()
                    for y in children[x]:
                        if y not in doomed: doomed.add(y); stack.append(y)
                for x in doomed:
                    rem_alive(x); rem_leaf(x)
                for x in doomed:
                    for p in parents[x]:
                        if p not in doomed:
                            children[p].discard(x)
                            if not children[p]: add_leaf(p)
                    del parents[x]; del children[x]
            crises.append((t, 1 - len(alive)/n0))
    return crises, series


def measure(crises, series, N0=600, B=1.3, d=0.005, t0=1000.0):
    t1 = next(s[0] for s in series if s[0] >= t0 and s[2] <= N0)
    span = [s for s in series if t1 <= s[0] < t1 + 3/d]
    beta = statistics.mean(s[1]/s[2] for s in span)
    w = 1/(2*d); windows = []
    for j in range(6):
        a, b_ = t1 + j*w, t1 + (j + 1)*w
        windows.append(statistics.mean(s[1] for s in series if a <= s[0] < b_))
    major = [c[0] for c in crises if c[1] >= 0.5]
    r1 = sum(1 for x in major if t1 <= x < t1 + 1/d)*d
    r2 = sum(1 for x in major if t1 + 1/d <= x < t1 + 2/d)*d
    settled = statistics.mean(s[1] for s in series if t0 - 100 <= s[0] < t0)/N0
    return dict(t1_minus_t0=t1 - t0, beta=beta, windows=windows, rate1=r1, rate2=r2,
                settled=settled, majors_after_t1=sum(1 for x in major if x >= t1))


def job(args):
    k, seed = args
    crises, series = run(k, seed)
    return k, seed, measure(crises, series)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--k", type=int, nargs="+", default=[1, 3])
    ap.add_argument("--seeds", type=int, nargs="+", default=list(range(1, 11)))
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--out", help="write per-seed results as JSON to this path")
    a = ap.parse_args()
    N0, B, d = 600, 1.3, 0.005
    res = Pool(a.procs).map(job, [(k, s) for k in a.k for s in a.seeds], chunksize=1)
    by = {}
    for k, s, m in res: by.setdefault(k, []).append(dict(seed=s, **m))
    print(f"C-026. N0={N0}, B={B}, d={d}, g=0, depletion from t0=1000, seeds {a.seeds}")
    for k in a.k:
        r = by[k]
        print(f"\nk={k}: size at t0 {statistics.mean(x['settled'] for x in r):.3f} of N0; major collapses after t1 per seed {[x['majors_after_t1'] for x in r]}")
        dt1 = statistics.mean(x['t1_minus_t0'] for x in r); pred = math.log(B)/d
        print(f"  (a) t1 - t0 = {dt1:.1f} vs ln(B)/d = {pred:.1f}: off by {100*(dt1/pred - 1):+.1f}%  fires if beyond 15%")
        beta = statistics.mean(x['beta'] for x in r)
        print(f"  (b) beta = {beta:.3f} (per seed sd {statistics.stdev(x['beta'] for x in r) if len(r) > 1 else 0:.3f})")
        w = 1/(2*d); worst = 0.0
        for j in range(6):
            obs = statistics.mean(x['windows'][j] for x in r)
            pr = N0/(d*w)*math.log((1 + d*beta*(j + 1)*w)/(1 + d*beta*j*w))
            dev = obs/pr - 1; worst = max(worst, abs(dev))
            print(f"      window {j*w:.0f}-{(j+1)*w:.0f} after t1: size {obs:.1f} vs {pr:.1f} ({100*dev:+.1f}%)")
        print(f"      largest deviation {100*worst:.1f}%  fires if beyond 15%")
        diff = [x['rate2'] - x['rate1'] for x in r]
        sd = statistics.stdev(diff) if len(diff) > 1 else 0.0
        print(f"  (c) major rate first 1/d {statistics.mean(x['rate1'] for x in r):.4f}, second {statistics.mean(x['rate2'] for x in r):.4f} per time; "
              f"mean increase {statistics.mean(diff):+.4f}, sd {sd:.4f}  fires unless increase > sd")
    if a.out:
        json.dump({str(k): v for k, v in by.items()}, open(a.out, "w"), indent=1)
