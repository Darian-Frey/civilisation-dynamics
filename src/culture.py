import random, math, sys, itertools
from multiprocessing import Pool
# Single society, k parents, failure rule m (falls after losing m supports; founders with fewer than m supports stand alone),
# constrained retirement at rate `retire`, fixed budget Bud (in institutions), technology and growth response as in res3.
# Culture settings: retire (willingness to abolish), tau (adoption), eps (growth response), repair (rate at which a lost support is replaced).
def run(args):
    k, m, nu, Bud, retire, tau, b, eps, repair, T, seed = args
    rng = random.Random(seed)
    alive = []; pos = {}; parents = {}; children = {}; lost = {}; thr = {}; tech = set()
    leaves = []; lpos = {}; weak = []; wpos = {}
    def ladd(L, P, i):
        if i not in P: P[i] = len(L); L.append(i)
    def lrem(L, P, i):
        if i in P:
            p = P.pop(i); last = L.pop()
            if last != i: L[p] = last; P[last] = p
    nid = 0; t = 0.0; crises = []; accN = 0.0; accT = 0.0; accW = 0.0; accTech = 0.0; burn = 500.0
    while t < T:
        bud = Bud + b*len(tech)
        lam = nu*(max(0.05, bud/Bud)**eps if eps else 1.0)
        R1 = lam; R2 = retire*len(leaves); R3 = repair*len(weak); R = R1 + R2 + R3
        dt = rng.expovariate(R); t += dt
        if t > burn: accN += len(alive)*dt; accW += len(weak)*dt; accTech += len(tech)*dt; accT += dt
        u = rng.random()*R
        if u < R1:
            ps = rng.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = set(ps); children[i] = set(); lost[i] = 0; thr[i] = m if len(ps) >= m else 10**9
            for p in ps:
                if not children[p]: lrem(leaves, lpos, p)
                children[p].add(i)
            ladd(alive, pos, i); ladd(leaves, lpos, i)
            if tau and rng.random() < tau: tech.add(i)
        elif u < R1 + R2:
            i = leaves[rng.randrange(len(leaves))]
            lrem(leaves, lpos, i); lrem(alive, pos, i); lrem(weak, wpos, i); tech.discard(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: ladd(leaves, lpos, q)
            del children[i]; del lost[i]; del thr[i]
        else:
            y = weak[rng.randrange(len(weak))]
            for _ in range(12):
                p = alive[rng.randrange(len(alive))]
                if p < y and p not in parents[y]:
                    parents[y].add(p)
                    if not children[p]: lrem(leaves, lpos, p)
                    children[p].add(y); lost[y] -= 1
                    if lost[y] == 0: lrem(weak, wpos, y)
                    break
        if len(alive) > Bud + b*len(tech):
            n0 = len(alive)
            while alive and len(alive) > Bud + b*len(tech):
                j = alive[rng.randrange(len(alive))]
                doomed = {j}; stack = [j]
                while stack:
                    x = stack.pop()
                    for y in children[x]:
                        if y not in doomed:
                            lost[y] += 1
                            if lost[y] >= thr[y]: doomed.add(y); stack.append(y)
                for x in doomed:
                    lrem(alive, pos, x); lrem(leaves, lpos, x); lrem(weak, wpos, x); tech.discard(x)
                for x in doomed:
                    for p in parents[x]:
                        if p not in doomed:
                            children[p].discard(x)
                            if not children[p]: ladd(leaves, lpos, p)
                    for y in children[x]:
                        if y not in doomed:
                            parents[y].discard(x); ladd(weak, wpos, y)
                for x in doomed:
                    del parents[x]; del children[x]; del lost[x]; del thr[x]
            if t > burn: crises.append(1 - len(alive)/n0)
    maj = sum(1 for x in crises if x >= 0.5)
    return dict(args=args, majors=maj, rate=1000*maj/(T-burn), crises=len(crises)/(T-burn), size=accN/accT, weak=accW/max(1e-9, accN), tech=accTech/accT)
if __name__ == "__main__":
    k, m = 3, 2; nu = 600/(k*math.e); NAT = 600.0; N0 = NAT*float(sys.argv[2]); T = 8000.0; b = 3.0
    base = dict(retire=1.0, tau=0.05, eps=0.5, repair=0.0)
    mode = sys.argv[1]
    jobs = []; labels = []
    if mode == "one":
        grid = {"retire": (0.7, 0.85, 1.0, 1.2, 1.4), "tau": (0.0, 0.02, 0.05, 0.10, 0.20), "eps": (0.0, 0.25, 0.5, 0.75, 1.0), "repair": (0.0, 0.02, 0.05, 0.2, 1.0)}
        for name, vals in grid.items():
            for v in vals:
                c = dict(base); c[name] = v
                for sd in (1, 2):
                    jobs.append((k, m, nu, N0, c["retire"], c["tau"], b, c["eps"], c["repair"], T, sd)); labels.append((name, v))
    else:
        lv = {"retire": (0.8, 1.25), "tau": (0.01, 0.10), "eps": (1.0, 0.0), "repair": (0.0, 0.2)}
        for combo in itertools.product((0, 1), repeat=4):
            c = {n: lv[n][x] for n, x in zip(("retire", "tau", "eps", "repair"), combo)}
            for sd in (1, 2):
                jobs.append((k, m, nu, N0, c["retire"], c["tau"], b, c["eps"], c["repair"], T, sd)); labels.append(combo)
    with Pool(2) as pool: res = pool.map(run, jobs, chunksize=1)
    agg = {}
    for lab, r in zip(labels, res): agg.setdefault(lab, []).append(r)
    for lab, rs in agg.items():
        f = lambda key: sum(r[key] for r in rs)/len(rs)
        print(lab, f"major collapses per 1000 time units {f('rate'):.2f} (runs: {[r['majors'] for r in rs]}), crises/time {f('crises'):.3f}, size {f('size')/N0:.2f} of budget, weakened share {f('weak'):.2f}, technologies {f('tech'):.0f}")
    if mode != "one":
        import numpy as np
        names = ("retire", "tau", "eps", "repair")
        y = {lab: math.log(sum(r['rate'] for r in rs)/len(rs) + 0.06) for lab, rs in agg.items()}   # 0.06 ~ half a collapse per run
        for i, n in enumerate(names):
            hi = np.mean([v for l, v in y.items() if l[i] == 1]); lo = np.mean([v for l, v in y.items() if l[i] == 0])
            print(f"main effect of {n} (second level vs first): collapse rate multiplied by {math.exp(hi-lo):.2f}")
