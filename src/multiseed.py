"""F-012 / RM-H2: rerun the simulated figures in CLAIMS.md over 10 seeds and test each claim's falsification conditions.

Each section reuses the run() of the script that produced the original figure. Scripts that execute code at import
(core.py, shock.py) are loaded by parsing the file and keeping only imports and function definitions, so no
existing script is changed. Seeds are 1 to 10 unless a section says otherwise.

How the conditions are read (fixed before the first run):
  * "Spread between seeds", when the two quantities come from the same runs: the standard deviation across seeds of
    the per-seed difference. When they come from different runs: the larger of the two across-seed standard deviations.
  * A collapse rate is major collapses (a crisis losing at least half the society) per time unit after the burn-in
    used by the original script.
  * Conditions phrased per run ("a run ... outside ...") fire if any single seed is outside.

Sections and claims:
  core      C-004, C-007  size and leaf fraction at nu = 2000, T = 4000, averaged over t >= 2000
  structure C-008         core age and fragility, k = 2, 3, nu = 300, T = 2400
  shock     C-009         recovery against equilibrium cohort survival, nu = 1000
  cycles    C-010         major collapses at budget 0.85 keν, nu = 300, T = 30000
  deplete   C-016         depletion against the equivalent fixed budget; stores under unsustainable draw
  tech      C-017         technology against none at eps = 1 and 0.5
  culture   C-018         factorial main effects; repair and renewal under the soft rule
  harvest   C-021         harvest failures, k = 3 against k = 1
  world     C-015         conquest shape at the fitted parameters; fit on half the states, test on the other half

Usage (from src/, with the venv's Python for world):
  ../.venv/bin/python multiseed.py core shock ...      # one or more sections; results/multiseed_<section>.txt and .json
"""
import ast, contextlib, io, json, math, os, random, statistics, sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.environ.get("MULTISEED_OUT", os.path.join(HERE, "..", "results"))   # reproduce.py redirects this
SEEDS = list(range(1, 11))
PROCS = 15


def load(script):
    """Import only the imports and function definitions of a script that runs code at module level."""
    src = open(os.path.join(HERE, script)).read()
    tree = ast.parse(src)
    tree.body = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
    ns = {"__name__": script[:-3]}
    exec(compile(tree, script, "exec"), ns)
    return ns


def mean(v): return statistics.mean(v) if v else float("nan")
def sd(v): return statistics.stdev(v) if len(v) > 1 else 0.0
def paired(a, b):
    """b - a per seed: (mean, sd)."""
    d = [y - x for x, y in zip(a, b)]; return mean(d), sd(d)
def quiet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as out: r = f(*a, **k)
    return r, out.getvalue()
def pmap(f, jobs):
    with Pool(PROCS) as p: return p.map(f, jobs, chunksize=1)


# ---------------------------------------------------------------- core: C-004, C-007
def job_core(a):
    k, seed = a
    snaps, life = quiet(load("core.py")["run"], 2000, k, 4000.0, seed)[0]
    return k, seed, snaps


def sec_core(out):
    res = pmap(job_core, [(k, s) for k in (1, 2, 3) for s in SEEDS])
    data = {}
    for k in (1, 2, 3):
        rows = [r for r in res if r[0] == k]
        late = [[x for x in snaps if x[0] >= 2000] for _, _, snaps in rows]
        N = [mean([x[1] for x in l]) for l in late]; L = [mean([x[2] for x in l]) for l in late]
        early = [mean([x[1] for x in snaps if 1000 <= x[0] < 2000]) for _, _, snaps in rows]
        ke = k*math.e
        out(f"k={k}: N/nu {mean(N):.3f} (sd {sd(N):.3f}, range {min(N):.3f}-{max(N):.3f}) vs ke = {ke:.3f};"
            f" N/(ke nu) {mean(N)/ke:.4f}; leaf {mean(L):.4f} (sd {sd(L):.4f}) vs {1/ke:.4f};"
            f" N/nu over t in [1000, 2000) {mean(early):.3f}")
        if k == 1:
            bad = [s for s, n, l in zip(SEEDS, N, L) if abs(n - 2.72) > 0.05 or abs(l - 0.368) > 0.01]
            out(f"   C-004: fires if any seed has N/nu outside 2.72 +- 0.05 or leaf outside 0.368 +- 0.01 -> seeds outside: {bad or 'none'}")
        else:
            bad = [s for s, n in zip(SEEDS, N) if abs(n/ke - 1) > 0.03]
            out(f"   C-007: fires if any seed has N/(ke nu) outside 1 +- 0.03 -> seeds outside: {bad or 'none'}")
        data[k] = dict(N=N, leaf=L, early=early)
    return data


# ---------------------------------------------------------------- structure: C-008
def job_structure(a):
    k, seed = a
    nu, T = 300, 2400.0
    rng = random.Random(seed); lam = float(nu)
    alive = []; pos = {}; parents = {}; children = {}; born = {}; leaves = []; lpos = {}
    def add_leaf(i): lpos[i] = len(leaves); leaves.append(i)
    def rem_leaf(i):
        p = lpos.pop(i); last = leaves.pop()
        if last != i: leaves[p] = last; lpos[last] = p
    t = 0.0; nid = 0
    while t < T:
        rate = lam + len(leaves); t += rng.expovariate(rate)
        if rng.random() < lam/rate:
            ps = rng.sample(alive, min(k, len(alive))); i = nid; nid += 1
            parents[i] = ps; children[i] = set(); born[i] = t
            for p in ps:
                if not children[p]: rem_leaf(p)
                children[p].add(i)
            pos[i] = len(alive); alive.append(i); add_leaf(i)
        else:
            i = leaves[rng.randrange(len(leaves))]; rem_leaf(i)
            p = pos.pop(i); last = alive.pop()
            if last != i: alive[p] = last; pos[last] = p
            for q in parents.pop(i):
                children[q].discard(i)
                if not children[q]: add_leaf(q)
            del children[i]; del born[i]
    core = sorted(t - born[j] for j in alive if t - born[j] > 100)
    med_core = core[len(core)//2] if core else 0.0
    # 30 random failures with the harsh cascade
    n0 = len(alive); dead = set()
    for _ in range(30):
        live = [j for j in alive if j not in dead]
        if not live: break
        j = rng.choice(live); stack = [j]; dead.add(j)
        while stack:
            x = stack.pop()
            for y in children[x]:
                if y not in dead: dead.add(y); stack.append(y)
    return k, seed, med_core, len(core)/n0, len(dead)/n0, T


def sec_structure(out):
    res = pmap(job_structure, [(k, s) for k in (2, 3) for s in SEEDS])
    data = {}
    for k in (2, 3):
        r = [x for x in res if x[0] == k]
        med = [x[2] for x in r]; share = [x[3] for x in r]; frag = [x[4] for x in r]; T = r[0][5]
        out(f"k={k}: share older than 100 {mean(share):.3f}; median age of those {mean(med):.0f} (sd {sd(med):.0f}) against half the society's age {T/2:.0f};"
            f" 30 random failures remove {mean(frag):.3f} (sd {sd(frag):.3f}, min {min(frag):.3f})")
        out(f"   C-008 (a) fires if the median core age < {T/2:.0f}: mean {mean(med):.0f} -> {'FIRES' if mean(med) < T/2 else 'holds'};"
            f" (b) fires if the mean removed < 0.5: {mean(frag):.3f} -> {'FIRES' if mean(frag) < 0.5 else 'holds'}")
        data[k] = dict(median_core_age=med, core_share=share, removed=frag)
    return data


# ---------------------------------------------------------------- shock: C-009
def job_shock(a):
    k, f, seed = a
    _, text = quiet(load("shock.py")["run"], 1000, k, f, seed)
    line = next(l for l in text.splitlines() if "cohort of 20 time units" in l)
    return k, f, seed, ast.literal_eval(line.split("per nu:", 1)[1].strip())


def sec_shock(out):
    res = pmap(job_shock, [(k, f, s) for k in (1, 2, 3) for f in (0.5, 0.9) for s in SEEDS])
    data = {}
    for k in (1, 2, 3):
        for f in (0.5, 0.9):
            r = [x[3] for x in res if x[0] == k and x[1] == f]
            eq = [x["equilibrium 380-400"] for x in r]; rec = [x["recovery 700-720"] for x in r]
            m, s = paired(eq, rec)
            verdict = "holds" if m > s else "FIRES"
            out(f"k={k} shock {f}: alive 300 later per nu, equilibrium cohort {mean(eq):.3f}, recovery cohort {mean(rec):.3f} (sd {sd(rec):.3f});"
                f" increase {m:+.3f}, sd {s:.3f}" + (f"  C-009: {verdict}" if k >= 2 else "  (k = 1, for comparison)"))
            data[f"{k}_{f}"] = dict(equilibrium=eq, recovery=rec)
    return data


# ---------------------------------------------------------------- cycles: C-010
def job_cycles(a):
    k, seed = a
    from cycles import run
    (gaps, crises), _ = quiet(run, 300, k, 0.85, 30000.0, seed)
    return k, seed, len(gaps), mean(gaps[1:]) if len(gaps) > 1 else float("nan")   # gaps[0] runs from t = 0


def sec_cycles(out):
    res = pmap(job_cycles, [(k, s) for k in (2, 3) for s in SEEDS])
    data = {}
    for k in (2, 3):
        r = [x for x in res if x[0] == k]; maj = [x[2] for x in r]; gap = [x[3] for x in r]
        out(f"k={k}: major collapses per seed {maj}; mean gap {mean(gap):.0f} (sd {sd(gap):.0f})"
            f"  C-010 fires if any seed has none -> {'FIRES' if min(maj) == 0 else 'holds'}")
        data[k] = dict(majors=maj, gap=gap)
    return data


# ---------------------------------------------------------------- deplete: C-016
def job_deplete(a):
    kind, k, x, seed = a
    if kind == "deplete":
        import res as m
        g = 0.005; cr, se = m.run(k, 600, 1.3, g, x*g, 6000.0, seed); o = m.summarise(cr, se, 6000.0)
        cr2, se2 = m.run(k, 600, 1.3, g, 0.0, 6000.0, seed + 100, static_rho=o["rho"]); o2 = m.summarise(cr2, se2, 6000.0)
        return kind, k, x, seed, o["majors"]/5500, o2["majors"]/5500, o["rho"]
    import res3 as m
    cr, se = m.run(3, 600, 1.3, 0.05, 0.015, 8000.0, seed, draw="const", wmax=x); o = m.summarise(cr, se, 8000.0)
    return kind, k, x, seed, o["majors"]/7500, None, o["rho_min"]


def sec_deplete(out):
    jobs = [("deplete", k, dg, s) for k in (1, 3) for dg in (0.3, 0.5) for s in SEEDS] + [("store", 3, w, s) for w in (0.0, 1.0, 5.0, 20.0) for s in SEEDS]
    res = pmap(job_deplete, jobs); data = {}
    out("Depletion (g = 0.005, pristine budget 1.3 natural size) against a fixed budget at the same mean stock, different runs:")
    for k in (1, 3):
        for dg in (0.3, 0.5):
            r = [x for x in res if x[0] == "deplete" and x[1] == k and x[2] == dg]
            a = [1000*x[4] for x in r]; b = [1000*x[5] for x in r]; spread = max(sd(a), sd(b))
            out(f"   k={k} d/g={dg}: majors per 1000, depleting {mean(a):.2f} (sd {sd(a):.2f}), fixed {mean(b):.2f} (sd {sd(b):.2f}); difference {mean(a) - mean(b):+.2f}, spread {spread:.2f}"
                f"  C-016 depletion: {'FIRES' if abs(mean(a) - mean(b)) > spread else 'holds'}")
            data[f"deplete_{k}_{dg}"] = dict(depleting=a, fixed=b)
    out("Stores under unsustainable draw (k = 3, constant draw, d/g = 0.3, g = 0.05), different runs:")
    base = [1000*x[4] for x in res if x[0] == "store" and x[2] == 0.0]
    for w in (1.0, 5.0, 20.0):
        a = [1000*x[4] for x in res if x[0] == "store" and x[2] == w]; spread = max(sd(a), sd(base))
        out(f"   store {w}: majors per 1000 {mean(a):.2f} (sd {sd(a):.2f}) against none {mean(base):.2f} (sd {sd(base):.2f}); reduction {mean(base) - mean(a):+.2f}, spread {spread:.2f}"
            f"  C-016 stores: {'FIRES' if mean(base) - mean(a) > spread else 'holds'}")
        data[f"store_{w}"] = a
    data["store_0"] = base
    return data


# ---------------------------------------------------------------- tech: C-017
def job_tech(a):
    eps, b, seed = a
    import res3 as m
    cr, se = m.run(3, 600, 0.9, 0.05, 0.0, 8000.0, seed, tau=0.05 if b else 0.0, b=b, static_rho=1.0, eps=eps, tech_retire=True)
    return eps, b, seed, m.summarise(cr, se, 8000.0)["majors"]/7.5


def sec_tech(out):
    res = pmap(job_tech, [(e, b, s) for e in (0.5, 1.0) for b in (0.0, 2.0, 5.0) for s in SEEDS]); data = {}
    for e in (0.5, 1.0):
        none = [x[3] for x in res if x[0] == e and x[1] == 0.0]
        for b in (2.0, 5.0):
            a = [x[3] for x in res if x[0] == e and x[1] == b]; spread = max(sd(a), sd(none)); red = mean(none) - mean(a)
            if e == 1.0: v = "FIRES" if red > spread else "holds"
            else: v = "holds" if red > spread else "FIRES"
            out(f"eps={e} b={b}: majors per 1000 {mean(a):.2f} (sd {sd(a):.2f}) against no technology {mean(none):.2f} (sd {sd(none):.2f}); reduction {red:+.2f}, spread {spread:.2f}  C-017: {v}")
            data[f"{e}_{b}"] = a
        data[f"{e}_0"] = none
    return data


# ---------------------------------------------------------------- culture: C-018
def job_culture(a):
    kind, c, seed = a
    if kind == "fact":
        import culture as m
        k = 3; nu = 600/(k*math.e)
        r = m.run((k, 2, nu, 0.8*600, c["retire"], c["tau"], 3.0, c["eps"], c["repair"], 8000.0, seed))
    else:
        import culture_soft as m
        k = 3; nu = 300/(k*math.e)
        r = m.run((k, 3, nu, 0.8*300, c["retire"], c["tau"], 3.0, c["eps"], c["repair"], 30000.0, seed, c["renew"]))
    return kind, tuple(sorted(c.items())), seed, r["rate"], r["majors"]


def sec_culture(out):
    import itertools
    lv = {"retire": (0.8, 1.25), "tau": (0.01, 0.10), "eps": (1.0, 0.0), "repair": (0.0, 0.2)}
    names = ("retire", "tau", "eps", "repair")
    jobs = []
    for combo in itertools.product((0, 1), repeat=4):
        c = {n: lv[n][x] for n, x in zip(names, combo)}
        jobs += [("fact", c, s) for s in SEEDS]
    base = dict(retire=1.0, tau=0.05, eps=0.5, repair=0.0, renew=0.0)
    soft = [dict(base), dict(base, repair=0.2), dict(base, repair=1.0), dict(base, renew=0.03)]
    jobs += [("soft", c, s) for c in soft for s in SEEDS]
    res = pmap(job_culture, jobs); data = {}
    out("Factorial, two-of-three rule, budget 0.8 natural size, 8000 time units: main effect = factor on the collapse rate (log(rate + 0.06), as culture.py), per seed")
    eff = {n: [] for n in names}
    for s in SEEDS:
        y = {}
        for kind, cc, seed, rate, _ in res:
            if kind == "fact" and seed == s:
                c = dict(cc); y[tuple(lv[n].index(c[n]) for n in names)] = math.log(rate + 0.06)
        for i, n in enumerate(names):
            hi = mean([v for l, v in y.items() if l[i] == 1]); lo = mean([v for l, v in y.items() if l[i] == 0])
            eff[n].append(hi - lo)
    for n in names:
        out(f"   {n:7s} {lv[n][0]} -> {lv[n][1]}: rate multiplied by {math.exp(mean(eff[n])):.3f} (log effect {mean(eff[n]):+.2f}, sd {sd(eff[n]):.2f})")
    big = max(names, key=lambda n: abs(mean(eff[n])))
    out(f"   largest effect: {big}. C-018 (a) as worded compares effects over the same relative range, which this factorial does not; "
        f"here it fires only if another setting's effect exceeds retirement's by more than the spread -> "
        + ("FIRES" if any(abs(mean(eff[n])) - abs(mean(eff['retire'])) > max(sd(eff[n]), sd(eff['retire'])) for n in names if n != "retire") else "holds"))
    data["factorial"] = eff
    out("Soft rule (m = k = 3), natural size 300, budget 0.8, 30000 time units:")
    def rates(c): return [x[3] for x in res if x[0] == "soft" and dict(x[1]) == c]
    r0 = rates(soft[0])
    out(f"   baseline: {mean(r0):.2f} per 1000 (sd {sd(r0):.2f})")
    for c, lab in ((soft[1], "repair 0.2"), (soft[2], "repair 1.0")):
        a = rates(c); spread = max(sd(a), sd(r0)); red = mean(r0) - mean(a)
        out(f"   {lab}: {mean(a):.2f} (sd {sd(a):.2f}); reduction {red:+.2f}, spread {spread:.2f}  C-018 (b): {'FIRES' if red > spread else 'holds'}")
        data[lab] = a
    ren = [x[4] for x in res if x[0] == "soft" and dict(x[1]) == soft[3]]
    out(f"   renewal 3%: major collapses per seed {ren}  C-018 (c) fires if any: {'FIRES' if sum(ren) else 'holds'}")
    data["baseline"] = r0; data["renew_majors"] = ren
    return data


# ---------------------------------------------------------------- harvest: C-021
def job_harvest(a):
    k, size, seed = a
    import pop as m
    cr, se = m.run(k, 600, 1.2, 0.05, 0.10, 0.03, 0.0, 9000.0, seed, shock=(200.0, size))
    return k, size, seed, 1000*sum(1 for c in cr if c[0] > 1000 and c[1] >= 0.5)/8000


def sec_harvest(out):
    res = pmap(job_harvest, [(k, z, s) for k in (1, 3) for z in (0.3, 0.5, 0.7) for s in SEEDS]); data = {}
    rng = random.Random(12345)
    for z in (0.3, 0.5, 0.7):
        a = [x[3] for x in res if x[0] == 3 and x[1] == z]; b = [x[3] for x in res if x[0] == 1 and x[1] == z]
        boots = []
        for _ in range(4000):
            ra = mean([rng.choice(a) for _ in a]); rb = mean([rng.choice(b) for _ in b])
            boots.append(ra/rb if rb > 0 else float("inf"))
        boots.sort(); lo, hi = boots[100], boots[3899]
        ratio = mean(a)/mean(b) if mean(b) > 0 else float("inf")
        out(f"loss {z}: majors per 1000, k=3 {mean(a):.2f} (sd {sd(a):.2f}), k=1 {mean(b):.2f} (sd {sd(b):.2f}); ratio {ratio:.2f}, 95% bootstrap interval {lo:.2f}-{hi:.2f}"
            f"  C-021: {'FIRES' if lo <= 1 <= hi else 'holds'}")
        data[str(z)] = dict(k3=a, k1=b, ratio=ratio, interval=[lo, hi])
    return data


# ---------------------------------------------------------------- world: C-015
BANDS = [(0, 100), (100, 200), (200, 300), (300, 1e9)]


def world_targets(rs):
    import numpy as np, histdata as hd, causes
    t, cens = hd.arrays(rs); txt = [r["Proximate_Cause"].strip().lower() for r in rs]
    e = np.array([any(k in x for k in causes.EXTERNAL) for x in txt]); i = np.array([any(k in x for k in causes.INTERNAL) for x in txt])
    ext, intl = e & ~i & ~cens, i & ~e & ~cens
    tot = np.array([1000*np.sum((t >= a) & (t < b) & ~cens)/np.sum(np.clip(t - a, 0, b - a)) for a, b in BANDS])
    sh = np.array([np.sum(ext & (t >= a) & (t < b))/max(1, np.sum((ext | intl) & (t >= a) & (t < b))) for a, b in BANDS])
    return tot, sh


def job_worldfit(a):
    p, TOT, SHARE = a
    import numpy as np, worldfit
    k, r, aa, q = p
    from world import run
    ends, _, _ = run(16, k, r, q, aa, 40000.0, 3)
    tot, sh, _, _ = worldfit.summarise(ends, 4000)
    return float(np.sum(np.log(np.maximum(tot, 1e-9)/TOT)**2) + np.sum((sh - SHARE)**2)*4), p


def job_world(a):
    p, seed = a
    import numpy as np
    from world import run, weib_shape
    k, r, aa, q = p
    ends, _, _ = run(16, k, r, q, aa, 40000.0, seed)
    e = [x for x in ends if x[3] > 4000]
    t = np.maximum(np.array([x[0] for x in e]), 0.5); conq = np.array([x[1] == "conquest" for x in e])
    return seed, float(weib_shape(t, conq)), t.tolist()


def sec_world(out):
    import numpy as np, itertools, histdata as hd
    from scipy import stats
    fitted = (4, 0.0015, 0.002, 0.0014)
    res = pmap(job_world, [(fitted, s) for s in SEEDS])
    shp = [x[1] for x in res]
    out(f"(b) conquest Weibull shape at the fitted parameters (16 x 16 grid, 40,000 years, burn-in 4,000): mean {mean(shp):.2f} (sd {sd(shp):.2f}, min {min(shp):.2f})"
        f"  C-015 (b) fires if not above 1.2: {'FIRES' if mean(shp) <= 1.2 else 'holds'}")
    rs = hd.moros_rows("321"); idx = list(range(len(rs))); random.Random(2026).shuffle(idx)
    A = [rs[i] for i in idx[:len(rs)//2]]; B = [rs[i] for i in idx[len(rs)//2:]]
    TOT, SHARE = world_targets(A)
    out(f"(a) fit half: {len(A)} states (split seed 2026), targets total risk {np.round(TOT, 2).tolist()}, conquest share {np.round(SHARE, 2).tolist()}")
    grid = list(itertools.product((2, 3, 4, 6), (0.0007, 0.001, 0.0015, 0.002, 0.003, 0.005), (0.0003, 0.0006, 0.001, 0.002, 0.004, 0.008), (0.0010, 0.0014, 0.0018)))
    fits = sorted(pmap(job_worldfit, [(p, TOT, SHARE) for p in grid]), key=lambda x: x[0])
    best = fits[0][1]
    out(f"   best on the fit half: k={best[0]} r={best[1]} a={best[2]} q={best[3]} (loss {fits[0][0]:.3f}); full-data fit was k=4 r=0.0015 a=0.002 q=0.0014")
    sim = pmap(job_world, [(best, s) for s in SEEDS]); g = np.concatenate([np.array(x[2]) for x in sim])
    tB, cB = hd.arrays(B); ks = stats.ks_2samp(g, tB[~cB]).statistic
    out(f"   KS distance, simulated lifespans ({len(g)}, no rescaling) against the held-out half ({int((~cB).sum())} completed): {ks:.3f}"
        f"  C-015 (a) fires if above 0.10: {'FIRES' if ks > 0.10 else 'holds'}")
    return dict(shapes=shp, best_half=list(best), ks=float(ks), targets=[TOT.tolist(), SHARE.tolist()])


# ---------------------------------------------------------------- c029: C-029 (fresh seeds 11-30)
def sec_c029(out):
    seeds = list(range(11, 31))
    base = dict(retire=1.0, tau=0.05, eps=0.5, repair=0.0, renew=0.0)
    res = pmap(job_culture, [("soft", c, s) for c in (base, dict(base, renew=0.03)) for s in seeds])
    r0 = [x[3] for x in res if dict(x[1])["renew"] == 0.0]; r3 = [x[3] for x in res if dict(x[1])["renew"] == 0.03]
    m3 = [x[4] for x in res if dict(x[1])["renew"] == 0.03]
    share = mean(r3)/mean(r0)
    out(f"Soft rule, natural size 300, budget 0.8, 30000 time units, seeds 11-30")
    out(f"   no renewal: {mean(r0):.3f} major collapses per 1000 (sd {sd(r0):.3f})")
    out(f"   3% renewal: {mean(r3):.4f} per 1000 (sd {sd(r3):.4f}); major collapses per seed {m3}")
    out(f"   rate with renewal / without: {share:.4f} (reduction {100*(1 - share):.1f}%)  C-029 fires if above 0.10: {'FIRES' if share > 0.10 else 'holds'}")
    return dict(seeds=seeds, none=r0, renew=r3, majors_renew=m3, share=share)


SECTIONS = dict(c029=sec_c029, core=sec_core, structure=sec_structure, shock=sec_shock, cycles=sec_cycles, deplete=sec_deplete,
                tech=sec_tech, culture=sec_culture, harvest=sec_harvest, world=sec_world)

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    for name in sys.argv[1:]:
        lines = []
        def out(s): print(s, flush=True); lines.append(s)
        out(f"== {name} (seeds {'11-30' if name == 'c029' else f'{SEEDS[0]}-{SEEDS[-1]}'})")
        data = SECTIONS[name](out)
        open(os.path.join(RESULTS, f"multiseed_{name}.txt"), "w").write("\n".join(lines) + "\n")
        json.dump(data, open(os.path.join(RESULTS, f"multiseed_{name}.json"), "w"), indent=1, default=str)
