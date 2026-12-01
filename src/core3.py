import random, math, sys
# How fast does the core turn over, and does that depend on system size?
# Track (a) founders: born before t=20, (b) a standing cohort taken at t=300, as counts divided by nu.
def run(nu, k, T, seed):
    random.seed(seed)
    lam = float(nu)
    alive = []; pos = {}; parents = {}; nchild = {}; born = {}
    leaves = []; lpos = {}
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    nid = 0; t = 0.0; times = [100, 300, 600, 1200, 2400]; ti = 0; out = []; cohort = None
    while t < T and ti < len(times):
        rate = lam + len(leaves)
        t += random.expovariate(rate)
        if t >= times[ti]:
            f = sum(1 for j in alive if born[j] < 20)/nu
            if times[ti] == 300: cohort = set(alive)
            c = sum(1 for j in alive if j in cohort)/nu if cohort else None
            out.append((times[ti], round(len(alive)/nu, 2), round(f, 3), None if c is None else round(c, 3))); ti += 1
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
    print(f"k={k} nu={nu}: (t, N/nu, founders/nu, cohort-from-t=300 /nu)", out)
k = int(sys.argv[1])
for nu, T in ((125, 2401), (500, 2401), (2000, 2401)):
    run(nu, k, T, 5)
