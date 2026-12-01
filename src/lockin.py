import random, math, sys
from multiprocessing import Pool
# One institution in isolation (Definition 11): every living institution acquires dependents at rate a,
# and is retired at rate 1 while it has none. Does the founder's line last for ever?
def trial(args):
    a, seed, cap = args
    rng = random.Random(seed)
    parent = {0: None}; nch = {0: 0}; alive = [0]; pos = {0: 0}; leaves = [0]; lpos = {0: 0}; nid = 1; t = 0.0
    while True:
        n = len(alive); L = len(leaves)
        if n >= cap: return 1, t
        R = a*n + L; t += rng.expovariate(R)
        if rng.random() < a*n/R:
            p = alive[rng.randrange(n)]
            if nch[p] == 0:
                q = lpos.pop(p); last = leaves.pop()
                if last != p: leaves[q] = last; lpos[last] = q
            nch[p] += 1
            parent[nid] = p; nch[nid] = 0; pos[nid] = n; alive.append(nid); lpos[nid] = len(leaves); leaves.append(nid); nid += 1
        else:
            v = leaves[rng.randrange(L)]
            q = lpos.pop(v); last = leaves.pop()
            if last != v: leaves[q] = last; lpos[last] = q
            q = pos.pop(v); last = alive.pop()
            if last != v: alive[q] = last; pos[last] = q
            p = parent.pop(v); del nch[v]
            if p is None: return 0, t
            nch[p] -= 1
            if nch[p] == 0: lpos[p] = len(leaves); leaves.append(p)
if __name__ == "__main__":
    R = 6000
    with Pool(2) as pool:
        for ar in (0.25, 0.30, 0.34, 0.36, 1/math.e, 0.38, 0.40, 0.45, 0.5, 0.7, 1.0, 1.5, 2.0, 4.0):
            res = pool.map(trial, [(ar, 1000*i + 7, 4000) for i in range(R)], chunksize=200)
            surv = sum(s for s, _ in res)/R; dead_t = [t for s, t in res if not s]
            se = (surv*(1-surv)/R)**0.5
            print(f"a/delta={ar:.3f}: locked in {surv:.4f} (+-{1.96*se:.4f}); mean lifetime of the rest {sum(dead_t)/max(1,len(dead_t)):.2f}; simple bound 1-delta/a = {max(0, 1-1/ar):.3f}")
