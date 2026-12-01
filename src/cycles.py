import random, math, sys, json
# Endogenous collapse. Constrained retirement, k parents, every institution costs 1.
# Budget carries nbar institutions. Whenever N > nbar, institutions fail at random
# (each taking all its dependents) until N <= nbar. One such episode = one crisis.
def run(nu, k, c, T, seed, series=None, dt=5.0):
    random.seed(seed)
    lam = float(nu); nbar = int(c*k*math.e*nu)
    alive = []; pos = {}; parents = {}; children = {}; born = {}
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    def rem_alive(i):
        p = pos.pop(i); last = alive.pop()
        if last != i: alive[p] = last; pos[last] = p
    nid = 0; t = 0.0; crises = []; nexts = 0.0; ser = []; binmin = None
    while t < T:
        rate = lam + len(leaves)
        t += random.expovariate(rate)
        while series is not None and t >= nexts:
            ser.append((round(nexts), binmin if binmin is not None else len(alive))); nexts += dt; binmin = None
        if random.random() < lam/rate:
            ps = random.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; children[i] = set(); born[i] = t
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i); add_leaf(i)
            if len(alive) > nbar:
                n0 = len(alive)
                while len(alive) > nbar:
                    j = random.choice(alive)
                    doomed = {j}; stack = [j]
                    while stack:
                        x = stack.pop()
                        for y in children[x]:
                            if y not in doomed: doomed.add(y); stack.append(y)
                    for x in doomed:
                        rem_alive(x)
                        if not children[x]: rem_leaf(x)
                    for x in doomed:
                        for p in parents[x]:
                            if p not in doomed:
                                children[p].discard(x)
                                if not children[p]: add_leaf(p)
                        del parents[x]; del children[x]; del born[x]
                crises.append((t, 1 - len(alive)/n0))
                binmin = len(alive) if binmin is None else min(binmin, len(alive))
        else:
            i = random.choice(leaves); rem_leaf(i); rem_alive(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]; del born[i]
    losses = sorted(x for _, x in crises)
    major = [tt for tt, x in crises if x >= 0.5]
    gaps = [b - a for a, b in zip([0.0] + major[:-1], major)]
    def q(v, p): return v[min(len(v)-1, int(p*len(v)))] if v else float('nan')
    g = sorted(gaps); mg = sum(gaps)/len(gaps) if gaps else float('nan')
    cv = (sum((x-mg)**2 for x in gaps)/len(gaps))**0.5/mg if len(gaps) > 1 else float('nan')
    print(f"k={k} ceiling={c:.2f}x(ke nu) nbar={nbar}: crises {len(crises)} ({len(crises)/T:.3f}/time); loss median {q(losses,.5):.4f}, 90th pct {q(losses,.9):.3f}; "
          f"share of crises losing >=10%: {sum(1 for x in losses if x>=.1)/max(1,len(losses)):.3f}, >=50%: {len(major)/max(1,len(losses)):.3f}; "
          f"major collapses {len(major)}, gap mean {mg:.0f}, median {q(g,.5):.0f}, min {g[0] if g else float('nan'):.0f}, max {g[-1] if g else float('nan'):.0f}, CV {cv:.2f}")
    if series is not None:
        json.dump({"nbar": nbar, "series": ser, "major": major, "crises": crises}, open(series, "w"))
    return gaps, crises
if __name__ == "__main__":
    k = int(sys.argv[1]); nu = int(sys.argv[2]); T = float(sys.argv[3])
    for c in (0.6, 0.85, 0.95, 1.0, 1.05):
        run(nu, k, c, T, 3)
