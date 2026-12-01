import random, math, sys
# What is the core? Constrained retirement, uniform attachment, k parents.
# Measures: when living institutions were born, survival of a standing cohort,
# flow into and out of the "old" class, and how much of the system depends on old vs young nodes.
def run(nu, k, T, seed, old=100.0, n0=0):
    random.seed(seed)
    lam, delta = float(nu), 1.0
    alive = []; pos = {}; parents = {}; nchild = {}; born = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    nid = 0
    def birth(t):
        nonlocal nid
        ps = random.sample(alive, min(k, len(alive)))
        i = nid; nid += 1
        parents[i] = ps; nchild[i] = 0; born[i] = t
        for p in ps:
            if nchild[p] == 0: rem_leaf(p)
            nchild[p] += 1
        pos[i] = len(alive); alive.append(i); add_leaf(i)
    for _ in range(n0): birth(0.0)          # optional oversized start
    t = 0.0; t0 = T/2; cohort = None; marks = [1, 3, 10, 30, 100, 300, T/2 - 1e-9]; mi = 0; surv = []
    old_deaths = 0; all_deaths = 0; traj = []; nexttraj = T/6
    while t < T:
        rate = lam + delta*len(leaves)
        t += random.expovariate(rate)
        if cohort is None and t >= t0: cohort = set(alive); c0 = len(cohort)
        if cohort is not None and mi < len(marks) and t >= t0 + marks[mi]:
            surv.append((marks[mi] if mi < len(marks)-1 else round(T/2), round(sum(1 for j in alive if j in cohort)/c0, 3))); mi += 1
        if t >= nexttraj: traj.append(round(len(alive)/nu, 2)); nexttraj += T/6
        if random.random() < lam/rate: birth(t)
        else:
            i = random.choice(leaves); rem_leaf(i)
            p = pos.pop(i); last = alive.pop()
            if last != i: alive[p] = last; pos[last] = p
            for q in parents.pop(i):
                nchild[q] -= 1
                if nchild[q] == 0: add_leaf(q)
            del nchild[i]
            if t > t0:
                all_deaths += 1
                if t - born[i] > old: old_deaths += 1
            del born[i]
    n = len(alive)
    ages = [t - born[j] for j in alive]
    bins = [("founding: born before t=20", lambda a: t - a < 20), ("born t=20 to T-100", lambda a: 20 <= t - a and a > 100),
            ("age 10 to 100", lambda a: 10 < a <= 100), ("age under 10", lambda a: a <= 10)]
    print(f"k={k} nu={nu} T={T} n0={n0}: N/nu path {traj}  (ke={k*math.e:.2f})")
    for name, f in bins: print(f"   {name}: {sum(1 for a in ages if f(a))/n:.3f}")
    print("   standing cohort still alive after s:", surv)
    print(f"   retirements per unit time /lam: all {all_deaths/(T-t0)/lam:.3f}, of institutions older than {old:.0f}: {old_deaths/(T-t0)/lam:.5f}")
    # dependents: share of the living system that depends (directly or not) on a node
    order = sorted(alive); idx = {j: r for r, j in enumerate(order)}
    def dep_frac(j):
        dead = bytearray(len(order)); dead[idx[j]] = 1; c = 0
        for r in range(idx[j]+1, len(order)):
            for p in parents[order[r]]:
                if dead[idx[p]]: dead[r] = 1; c += 1; break
        return c/n
    for name, cond in (("older than 100", lambda a: a > 100), ("age 10 to 100", lambda a: 10 < a <= 100), ("age under 10", lambda a: a <= 10)):
        pool = [j for j in alive if cond(t - born[j])]
        if not pool: continue
        fr = sorted(dep_frac(j) for j in random.sample(pool, min(120, len(pool))))
        print(f"   {name}: median share of system depending on it {fr[len(fr)//2]:.4f}, with more than 1% depending {sum(1 for x in fr if x > 0.01)/len(fr):.2f}, more than 10% {sum(1 for x in fr if x > 0.1)/len(fr):.2f}")
nu = int(sys.argv[1]); T = float(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else "empty"
for k in (1, 2, 3):
    n0 = int(2*k*math.e*nu) if mode == "over" else 0
    run(nu, k, T, 11 + k, n0=n0)
