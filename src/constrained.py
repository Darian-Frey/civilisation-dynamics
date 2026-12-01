import random
random.seed(2)
# Constrained retirement: only leaves retire (rate delta each). Measure stationary N and leaf fraction.
def run(lam, delta, k, T):
    alive = []; pos = {}; parents = {}; nchild = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    t = 0; nid = 0; accN = 0; accL = 0; accT = 0; traj = []
    while t < T:
        rate = lam + delta*len(leaves)
        dt = random.expovariate(rate)
        if t > T/2: accN += len(alive)*dt; accL += len(leaves)*dt; accT += dt
        t += dt
        if random.random() < lam/rate:
            ps = random.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; nchild[i] = 0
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
        if len(traj) < 8 and t > (len(traj)+1)*T/8: traj.append(len(alive))
    return accN/accT, accL/accT, traj
for k in (1, 2, 3, 5):
    for nu in (100, 400):
        N, L, traj = run(nu*1.0, 1.0, k, 300)
        print("k", k, "nu", nu, "meanN", round(N, 1), "meanL", round(L, 1), "leaf frac", round(L/N, 3), "N/nu", round(N/nu, 2), "traj", traj)
