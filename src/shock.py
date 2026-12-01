import random, math, sys
# Shock test. Constrained retirement, k parents. At time ts, institutions fail at random, each taking all
# its dependents with it, until at least a fraction f of the living system is gone.
# Question: do institutions created during the recovery become permanent, as founders did?
def run(nu, k, f, seed, ts=700.0, T=1400.0):
    random.seed(seed)
    lam = float(nu)
    alive = []; pos = {}; parents = {}; nchild = {}; born = {}
    leaves = []; lpos = {}
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    nid = 0; t = 0.0
    wins = {"founding 0-20": (0, 20, 320), "equilibrium 380-400": (380, 400, 700), "recovery 700-720": (700, 720, 1020), "late 1000-1020": (1000, 1020, 1320)}
    res = {}; checks = [699.999, 700.0001, 702, 705, 710, 720, 750, 800, 1000, 1399.9]; ci = 0; path = []
    shocked = False; info = ""
    while t < T:
        rate = lam + len(leaves)
        t_new = t + random.expovariate(rate)
        if not shocked and t_new >= ts:
            # measure the equilibrium window just before the shock
            for name, (a, b, tm) in wins.items():
                if tm == ts: res[name] = sum(1 for j in alive if a <= born[j] < b)/nu
            n_before = len(alive); founders_before = sum(1 for j in alive if born[j] < 20)
            path.append(("before", round(n_before/nu, 2)))
            if f > 0:
                order = sorted(alive); idx = {j: r for r, j in enumerate(order)}
                dead = bytearray(len(order)); gone = 0; hits = 0
                while gone < f*n_before:
                    j = random.choice(order)
                    if dead[idx[j]]: continue
                    hits += 1; dead[idx[j]] = 1; gone += 1
                    for r in range(idx[j]+1, len(order)):
                        if not dead[r]:
                            for p in parents[order[r]]:
                                if dead[idx[p]]: dead[r] = 1; gone += 1; break
                surv = [j for r, j in enumerate(order) if not dead[r]]
                sset = set(surv)
                for j in order:
                    if j not in sset: del parents[j]; del nchild[j]; del born[j]
                for j in surv: nchild[j] = 0
                for j in surv:
                    for p in parents[j]: nchild[p] += 1
                alive = surv; pos = {j: r for r, j in enumerate(alive)}
                leaves = [j for j in alive if nchild[j] == 0]; lpos = {j: r for r, j in enumerate(leaves)}
                info = f"failures {hits}, removed {gone/n_before:.2f}, founders {founders_before/nu:.2f} -> {sum(1 for j in alive if born[j] < 20)/nu:.2f} per nu"
            path.append(("after", round(len(alive)/nu, 2)))
            shocked = True; t = ts; continue
        t = t_new
        for name, (a, b, tm) in wins.items():
            if name not in res and t >= tm and tm != ts: res[name] = sum(1 for j in alive if a <= born[j] < b)/nu
        while ci < len(checks) and t >= checks[ci]:
            if checks[ci] > ts + 1: path.append((round(checks[ci] - ts), round(len(alive)/nu, 2)))
            ci += 1
        if random.random() < lam/rate:
            ps = random.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; nchild[i] = 0; born[i] = t
            for p in ps:
                if nchild[p] == 0: rem_leaf(p)
                nchild[p] += 1
            pos[i] = len(alive); alive.append(i); lpos[i] = len(leaves); leaves.append(i)
        else:
            i = random.choice(leaves); rem_leaf(i)
            p = pos.pop(i); last = alive.pop()
            if last != i: alive[p] = last; pos[last] = p
            for q in parents.pop(i):
                nchild[q] -= 1
                if nchild[q] == 0: lpos[q] = len(leaves); leaves.append(q)
            del nchild[i]; del born[i]
    n = len(alive)
    eras = [("founders, born 0-20", 0, 20), ("born 20-700", 20, 700), ("recovery, born 700-720", 700, 720), ("born 720-1300", 720, 1300), ("born after 1300", 1300, 1e9)]
    comp = {name: round(sum(1 for j in alive if a <= born[j] < b)/nu, 2) for name, a, b in eras}
    print(f"k={k} f={f} seed={seed}: {info}")
    print("   N/nu path (time since shock):", path, f"ke={k*math.e:.2f}")
    print("   cohort of 20 time units, alive 300 later, per nu:", {a: round(b, 3) for a, b in res.items()})
    print("   who is alive at t=1400, per nu:", comp)
k = int(sys.argv[1]); nu = int(sys.argv[2])
for f in (0.0, 0.5, 0.9):
    for seed in (1, 2):
        if f == 0.0 and seed == 2: continue
        run(nu, k, f, seed)
