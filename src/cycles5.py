import random, math, sys
# Endogenous collapse with a tunable failure rule.
# An institution falls once it has lost m of the institutions it depends on (m=1: any one; m=k: all of them).
# Losses accumulate over its life. Otherwise as cycles.py: constrained retirement, cost 1 each, budget nbar.
def run(nu, k, m, c, T, seed):
    random.seed(seed)
    lam = float(nu); nbar = int(c*k*math.e*nu)
    alive = []; pos = {}; parents = {}; children = {}; lost = {}; thr = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    def rem_alive(i):
        p = pos.pop(i); last = alive.pop()
        if last != i: alive[p] = last; pos[last] = p
    nid = 0; t = 0.0; crises = []; nfail = 0; lastmaj = 0.0; nexts = 10.0; samp = []
    while t < T:
        rate = lam + len(leaves)
        t += random.expovariate(rate)
        if t >= nexts:
            samp.append((t - lastmaj, sum(1 for j in alive if thr[j] - lost[j] == 1 and lost[j] > 0)/max(1, len(alive)))); nexts += 10.0
        if random.random() < lam/rate:
            ps = random.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = set(ps); children[i] = set(); lost[i] = 0; thr[i] = m if len(ps) >= m else 10**9
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i); add_leaf(i)
            if len(alive) > nbar:
                n0 = len(alive)
                while len(alive) > nbar:
                    j = random.choice(alive); nfail += 1
                    doomed = {j}; stack = [j]
                    while stack:
                        x = stack.pop()
                        for y in children[x]:
                            if y not in doomed:
                                lost[y] += 1
                                if lost[y] >= thr[y]: doomed.add(y); stack.append(y)
                    for x in doomed:
                        rem_alive(x)
                        if not children[x]: rem_leaf(x)
                    for x in doomed:
                        for p in parents[x]:
                            if p not in doomed:
                                children[p].discard(x)
                                if not children[p]: add_leaf(p)
                        for y in children[x]:
                            if y not in doomed: parents[y].discard(x)
                    for x in doomed:
                        del parents[x]; del children[x]; del lost[x]; del thr[x]
                crises.append((t, 1 - len(alive)/n0))
                if crises[-1][1] >= 0.5: lastmaj = t
        else:
            i = random.choice(leaves); rem_leaf(i); rem_alive(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]; del lost[i]; del thr[i]
    losses = sorted(x for _, x in crises); nC = max(1, len(losses))
    major = [tt for tt, x in crises if x >= 0.5]
    gaps = [b - a for a, b in zip([0.0] + major[:-1], major)]
    mg = sum(gaps)/len(gaps) if gaps else float('nan')
    cv = (sum((x-mg)**2 for x in gaps)/len(gaps))**0.5/mg if len(gaps) > 1 else float('nan')
    damaged = sum(1 for j in alive if lost[j] > 0)/len(alive)
    onestep = sum(1 for j in alive if thr[j] - lost[j] == 1)/len(alive)
    print(f"k={k} m={m} ceiling={c:.2f} nbar={nbar}: failures/time {nfail/T:.2f}, crises/time {len(crises)/T:.3f}, biggest loss {losses[-1] if losses else 0:.3f}, "
          f"share >=1%: {sum(1 for x in losses if x>=.01)/nC:.4f}, >=10%: {sum(1 for x in losses if x>=.1)/nC:.4f}, >=50%: {len(major)/nC:.5f}; "
          f"major {len(major)}, mean gap {mg:.0f}, CV {cv:.2f}; at end: N/nbar {len(alive)/nbar:.2f}, have lost a parent {damaged:.2f}, one loss from falling {onestep:.2f}")
    if len(gaps) >= 30:
        g = sorted(gaps)
        hz = []
        for a in (0, .25, .5, 1.0, 1.5):
            at = [x for x in g if x >= a*mg]; d = sum(1 for x in at if x < (a+.25)*mg)
            hz.append(round(d/max(1, len(at)), 2))
        print("   chance of major collapse in next quarter-lifespan at ages 0, .25, .5, 1, 1.5 of mean:", hz)
    import json; json.dump(gaps, open(f"gaps_k{k}_m{m}_nu{nu}.json", "w"))
    bins = [(0, 50), (50, 100), (100, 200), (200, 400), (400, 800), (800, 1e9)]
    out = []
    for a, b in bins:
        expo = sum(min(x, b) - a for x in gaps if x > a); d = sum(1 for x in gaps if a <= x < b)
        fr = [v for age, v in samp if a <= age < b]
        out.append((f"{a}-{b if b < 1e8 else 'up'}", "collapses", d, "per 100 time", round(100*d/expo, 3) if expo > 0 else None, "weakened share", round(sum(fr)/len(fr), 3) if fr else None))
    print("   by age since last major collapse:", out)
if __name__ == "__main__" and len(sys.argv) > 4:
    run(int(sys.argv[5]) if len(sys.argv) > 5 else 300, int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[4]), float(sys.argv[3]), 8)
elif __name__ == "__main__":
    k = int(sys.argv[1]); m = int(sys.argv[2]); T = float(sys.argv[3])
    for c in (0.85, 1.0):
        run(300, k, m, c, T, 4)
