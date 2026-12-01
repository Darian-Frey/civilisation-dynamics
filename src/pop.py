import random, math, sys
# Population as its own variable.
#   p    = population relative to the land's pristine capacity
#   rho  = resource stock in [0,1]
#   capacity for people = rho * (1 + gamma*(N/NAT - 1))        (gamma: how far institutions raise capacity)
#   dp/dt   = r*p*(1 - p/capacity), with the rate of decline capped at 5r
#   drho/dt = g*rho*(1-rho) - d*p                                (each person draws a fixed amount)
#   institutions: harsh rule, k parents, constrained retirement (rate 1), cost 1 each
#       arrival rate = nu_ref * p/p_eq       (problems in proportion to people)
#       budget       = h * NAT * p/p_eq      (each person supports a fixed amount of upkeep)
#   p_eq = 1 - d/g is the equilibrium population; NAT is the natural size at that population.
def run(k, NAT, h, r, g, d, gamma, T, seed, sample=2.0, shock=None):
    rng = random.Random(seed)
    nu_ref = NAT/(k*math.e); peq = 1 - d/g
    alive = []; pos = {}; parents = {}; children = {}; leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        if i in lpos:
            q = lpos.pop(i); last = leaves.pop()
            if last != i: leaves[q] = last; lpos[last] = q
    def rem_alive(i):
        q = pos.pop(i); last = alive.pop()
        if last != i: alive[q] = last; pos[last] = q
    p = 0.1*peq; rho = 1.0; t = 0.0; nid = 0; crises = []; series = []; nexts = 0.0; next_shock = rng.expovariate(1/shock[0]) if shock else None
    while t < T:
        lam = nu_ref*p/peq; nl = len(leaves); rate = lam + nl + 1.0     # +1: a clock tick so the ODEs advance even when little happens
        dt = rng.expovariate(rate); t += dt
        cap = max(0.02, rho*(1 + gamma*(len(alive)/NAT - 1)))
        gr = max(-5*r, r*(1 - p/cap))
        p = max(1e-4, p + gr*p*dt)
        rho = min(1.0, max(0.01, rho + (g*rho*(1-rho) - d*p)*dt))
        if shock and t >= next_shock:
            rho *= (1 - shock[1]); next_shock = t + rng.expovariate(1/shock[0])
        while t >= nexts:
            series.append((nexts, p/peq, rho, len(alive)/NAT, gr)); nexts += sample
        u = rng.random()*rate
        if u < lam:
            ps = rng.sample(alive, min(k, len(alive)))
            i = nid; nid += 1
            parents[i] = ps; children[i] = set()
            for q in ps:
                if not children[q]: rem_leaf(q)
                children[q].add(i)
            pos[i] = len(alive); alive.append(i); add_leaf(i)
        elif u < lam + nl:
            i = leaves[rng.randrange(nl)]; rem_leaf(i); rem_alive(i)
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]
        bud = h*NAT*p/peq
        if len(alive) > bud:
            n0 = len(alive)
            while alive and len(alive) > bud:
                j = alive[rng.randrange(len(alive))]
                doomed = {j}; stack = [j]
                while stack:
                    x = stack.pop()
                    for y in children[x]:
                        if y not in doomed: doomed.add(y); stack.append(y)
                for x in doomed: rem_alive(x); rem_leaf(x)
                for x in doomed:
                    for q in parents[x]:
                        if q not in doomed:
                            children[q].discard(x)
                            if not children[q]: add_leaf(q)
                    del parents[x]; del children[x]
            crises.append((t, 1 - len(alive)/n0, gr))
    return crises, series
def report(label, crises, series, burn=1000.0):
    s = [x for x in series if x[0] > burn]; pp = [x[1] for x in s]; rr = [x[2] for x in s]; nn = [x[3] for x in s]
    cr = [c for c in crises if c[0] > burn]; maj = [c for c in cr if c[1] >= 0.5]
    busts = sum(1 for a, b in zip(pp[:-1], pp[1:]) if a >= 0.5 and b < 0.5)
    falling = sum(1 for c in maj if c[2] < 0)/max(1, len(maj))
    mean = lambda v: sum(v)/len(v)
    print(f"{label}: population mean {mean(pp):.2f} min {min(pp):.2f} max {max(pp):.2f} (1 = equilibrium); population busts below half {busts}; stock mean {mean(rr):.2f} min {min(rr):.2f}; "
          f"institutions mean {mean(nn):.2f} min {min(nn):.2f} of natural size; crises {len(cr)}, major collapses {len(maj)} (share while population falling {falling:.2f})")
if __name__ == "__main__":
    NAT = 600; T = 9000.0; h = 1.2; which = sys.argv[1]
    regimes = {"steady (r=0.05, g=0.10, d=0.03)": (0.05, 0.10, 0.03), "damped (r=0.05, g=0.10, d=0.06)": (0.05, 0.10, 0.06),
               "boom and bust (r=0.02, g=0.10, d=0.08)": (0.02, 0.10, 0.08), "strong boom and bust (r=0.01, g=0.10, d=0.09)": (0.01, 0.10, 0.09)}
    if which == "A":
        print("A. population and resource only feed the institutions (gamma = 0); budget at equilibrium = 1.2 x natural size")
        for k in (3, 1):
            for name, (r, g, d) in regimes.items():
                cr, se = run(k, NAT, h, r, g, d, 0.0, T, 4); report(f"k={k} {name}", cr, se)
    elif which == "B":
        print("B. institutions raise the land's capacity for people (gamma > 0); k = 3")
        for name in ("steady (r=0.05, g=0.10, d=0.03)", "boom and bust (r=0.02, g=0.10, d=0.08)"):
            r, g, d = regimes[name]
            for gamma in (0.0, 0.3, 0.6, 0.9):
                cr, se = run(3, NAT, h, r, g, d, gamma, T, 4); report(f"{name} gamma={gamma}", cr, se)
    else:
        print("C. bad harvests: the stock loses 30% at random, on average every 200 time units; steady regime; budget 1.2 x natural size")
        r, g, d = regimes["steady (r=0.05, g=0.10, d=0.03)"]
        for k in (3, 1):
            for gamma in (0.0, 0.6):
                cr, se = run(k, NAT, h, r, g, d, gamma, T, 4, shock=(200.0, 0.3)); report(f"k={k} gamma={gamma}", cr, se)
