import random, math, sys
# Constrained retirement, long runs: N/nu over time, mean lifetime of retired institutions,
# and the share of living institutions older than `old` (a permanent core, if any).
def run(nu, k, T, seed, old=100.0):
    random.seed(seed)
    lam, delta = float(nu), 1.0
    alive = []; pos = {}; parents = {}; nchild = {}; born = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    t = 0.0; nid = 0; snaps = []; nextsnap = T/8
    lifeS = 0.0; lifeN = 0
    while t < T:
        rate = lam + delta*len(leaves)
        t += random.expovariate(rate)
        if random.random() < lam/rate:
            ps = random.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; nchild[i] = 0; born[i] = t
            for p in ps:
                if nchild[p] == 0: rem_leaf(p)
                nchild[p] += 1
            pos[i] = len(alive); alive.append(i); add_leaf(i)
        else:
            i = random.choice(leaves); rem_leaf(i)
            p = pos.pop(i); last = alive.pop()
            if last != i: alive[p] = last; pos[last] = p
            for q in parents.pop(i):
                nchild[q] -= 1
                if nchild[q] == 0: add_leaf(q)
            del nchild[i]
            if t > T/2: lifeS += t - born[i]; lifeN += 1
            del born[i]
        if t >= nextsnap:
            n = len(alive)
            oldfrac = sum(1 for j in alive if t - born[j] > old)/n
            snaps.append((round(t), round(n/nu, 2), round(len(leaves)/n, 3), round(oldfrac, 3)))
            nextsnap += T/8
    return snaps, lifeS/max(lifeN, 1)
nu = int(sys.argv[1]); T = float(sys.argv[2])
for k in (1, 2, 3):
    s, life = run(nu, k, T, 7 + k)
    print("k", k, "nu", nu, "pred N/nu", round(k*math.e, 2), "pred leaf", round(1/(k*math.e), 3),
          "pred core", round((k-1)/k, 3), "mean life of retired", round(life, 2), "(e = 2.718)")
    for x in s: print("   t, N/nu, leaf frac, share older than 100:", x)
