import random, math, sys
# Single society with a depletable resource and (optionally) technology.
#  institutions: constrained retirement (leaves only, rate 1), k parents, harsh failure rule, cost 1 each
#  resource stock rho in [0,1]:  d rho/dt = g*rho*(1-rho) - d*(N/N0)*rho      (N0 = natural size k*e*nu)
#  budget (institutions the society can carry) = (B*N0 + b*n_tech) * rho
#  technology: each new institution is a technology with probability tau; it adds b to the budget at full stock,
#              is never retired voluntarily, and is lost (with its dependents) only in a crisis
#  growth: if malthus=True, the arrival rate of new institutions scales with the budget relative to B*N0*rho_ref
def run(k, N0, B, g, d, T, seed, tau=0.0, b=0.0, static_rho=None, malthus=False, sample=20.0, draw='prop', wmax=0.0):
    rng = random.Random(seed)
    nu = N0/(k*math.e); lam0 = nu
    alive = []; pos = {}; parents = {}; children = {}; tech = set()
    leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        if i in lpos:
            p = lpos.pop(i); last = leaves.pop()
            if last != i: leaves[p] = last; lpos[last] = p
    def rem_alive(i):
        p = pos.pop(i); last = alive.pop()
        if last != i: alive[p] = last; pos[last] = p
    rho = 1.0 if static_rho is None else static_rho
    nid = 0; t = 0.0; crises = []; series = []; nexts = 0.0; ntech_lost = 0; W = 0.0
    def budget(): return (B*N0 + b*len(tech))*rho
    while t < T:
        lam = lam0
        if malthus: lam = lam0*max(0.05, budget()/(B*N0*0.8))
        nl = len(leaves)                      # technologies sit in `leaves` only if retirable: we never add them
        rate = lam + nl
        dt = rng.expovariate(rate); t += dt
        if static_rho is None:
            rho += (g*rho*(1-rho) - d*(len(alive)/N0)*(rho if draw == 'prop' else 1.0))*dt; rho = min(1.0, max(1e-3, rho))
        W = min(wmax*N0, max(0.0, W + (budget() - len(alive))*dt)) if wmax else 0.0
        while t >= nexts:
            series.append((nexts, len(alive)/N0, rho, len(tech), budget()/N0, W/N0)); nexts += sample
        if rng.random() < lam/rate:
            ps = rng.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; children[i] = set()
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i)
            if tau and rng.random() < tau: tech.add(i)
            else: add_leaf(i)
        elif nl:
            i = leaves[rng.randrange(nl)]; rem_leaf(i); rem_alive(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q] and q not in tech: add_leaf(q)
            del children[i]
        if len(alive) > budget() and W <= 0.0:
            n0 = len(alive); t0 = len(tech)
            while len(alive) > budget() and alive:
                j = alive[rng.randrange(len(alive))]
                doomed = {j}; stack = [j]
                while stack:
                    x = stack.pop()
                    for y in children[x]:
                        if y not in doomed: doomed.add(y); stack.append(y)
                for x in doomed:
                    rem_alive(x); rem_leaf(x); tech.discard(x)
                for x in doomed:
                    for p in parents[x]:
                        if p not in doomed:
                            children[p].discard(x)
                            if not children[p] and p not in tech: add_leaf(p)
                    del parents[x]; del children[x]
            crises.append((t, 1 - len(alive)/n0, t0 - len(tech)))
    return crises, series
def summarise(crises, series, T, burn=500.0):
    cr = [c for c in crises if c[0] > burn]; losses = sorted(c[1] for c in cr)
    major = [c[0] for c in cr if c[1] >= 0.5]
    gaps = [b_ - a_ for a_, b_ in zip(major[:-1], major[1:])]
    s = [x for x in series if x[0] > burn]
    mean = lambda v: sum(v)/len(v) if v else float('nan')
    mj = [c for c in cr if c[1] >= 0.5]
    return dict(low=mean([1.0 if x[2] < 0.3 else 0.0 for x in s]), major_loss=mean([c[1] for c in mj]), tech_lost=mean([c[2] for c in mj]), crises_per_time=len(cr)/(T-burn), share_major=len(major)/max(1, len(cr)), majors=len(major), gap=mean(gaps) if gaps else float('nan'),
                size=mean([x[1] for x in s]), rho=mean([x[2] for x in s]), rho_min=min(x[2] for x in s), tech=mean([x[3] for x in s]), budget=mean([x[4] for x in s]))

if __name__ == "__main__":
    N0 = 600; T = 8000.0
    which = sys.argv[1]
    if which == "store":
        print("E2. stores (buffer against shortfall), constant draw per institution, regrowth g=0.05, draw d/g=0.2, pristine budget 1.3 x natural size")
        for k in (1, 3):
            for wmax in (0.0, 1.0, 5.0, 20.0, 80.0):
                cr, se = run(k, N0, 1.3, 0.05, 0.01, T, 5, draw='const', wmax=wmax); o = summarise(cr, se, T)
                print(f"k={k} stores up to {wmax:>4} time units of upkeep: majors {o['majors']}, gap {o['gap']:.0f}, crises/time {o['crises_per_time']:.3f}, mean loss in a major collapse {o['major_loss']:.2f}, size {o['size']:.2f}, stock mean {o['rho']:.2f} min {o['rho_min']:.2f}, time with stock below 0.3: {o['low']:.2f}")
    else:
        print("E3. technology: each new institution is a technology with probability 0.02; budget without technology = 0.9 x natural size; resource held fixed")
        for k in (3, 1):
            for malthus in (False, True):
                for b in (0.0, 2.0, 5.0):
                    cr, se = run(k, N0, 0.9, 0.05, 0.0, T, 5, tau=0.02 if b else 0.0, b=b, static_rho=1.0, malthus=malthus); o = summarise(cr, se, T)
                    print(f"k={k} {'growth fills capacity' if malthus else 'fixed needs':22s} benefit per technology {b}: majors {o['majors']}, gap {o['gap']:.0f}, share of crises major {o['share_major']:.3f}, mean loss in major {o['major_loss']:.2f}, size {o['size']:.2f}, technologies held {o['tech']:.0f}, lost per major collapse {o['tech_lost']:.0f}, budget {o['budget']:.2f} x natural size")
