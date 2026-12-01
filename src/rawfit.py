import sys, csv, json, numpy as np
from scipy.optimize import minimize
from scipy import stats
moros_p, seshat_p = sys.argv[1], sys.argv[2]
def num(x):
    try: return float(x)
    except Exception: return None
M = list(csv.DictReader(open(moros_p, encoding="utf-8", errors="replace")))
S = list(csv.DictReader(open(seshat_p, encoding="utf-8", errors="replace")))
def sel_moros(lo=-2000, hi=1800):
    out = []
    for r in M:
        f, a = num(r["formation"]), num(r["age"])
        if f is None or a is None or a <= 0: continue
        if lo <= f <= hi: out.append((a, r["censored"].strip().upper() == "TRUE", r["Political_Type"], r["Political_Sub_Type"]))
    return out
def sel_seshat(lo=-2000, hi=1800, quasi=None):
    out = []
    for r in S:
        f, a = num(r["formation"]), num(r["age"])
        if f is None or a is None or a <= 0: continue
        q = r["quasi_polity"].strip().upper() == "TRUE"
        if lo <= f <= hi and (quasi is None or q == quasi): out.append((a, False, "", ""))
    return out
print("MOROS rows", len(M), "; in 2000BCE-1800CE:", len(sel_moros()), "of which censored", sum(c for _, c, _, _ in sel_moros()))
print("Seshat rows", len(S), "; in window:", len(sel_seshat()), "; non-quasi:", len(sel_seshat(quasi=False)), "; quasi:", len(sel_seshat(quasi=True)))
# ---- models: each returns (log f, log S) for array t ----
def m_exp(p, t): r = abs(p[0]); return np.log(r) - r*t, -r*t
def m_monod(p, t):
    c, h = abs(p[0]), abs(p[1]); H = c*(t - h*np.log1p(t/h)); return np.log(c*t/(h+t)) - H, -H
def m_expsat(p, t):
    c, h = abs(p[0]), abs(p[1]); H = c*(t - h*(1-np.exp(-t/h))); return np.log(c*(1-np.exp(-t/h))) - H, -H
def m_gen(p, t):
    k, r = abs(p[0]), abs(p[1]); e = -np.expm1(-r*t); F = e**k
    return np.log(k*r) - r*t + (k-1)*np.log(e), np.log1p(-np.minimum(F, 1-1e-15))
def m_k(k): return lambda p, t: m_gen([k, p[0]], t)
def m_wand(p, t):      # constant risk a, short-lived states under-recorded with discovery rate b
    a, b = abs(p[0]), abs(p[1]); norm = 1/a - 1/(a+b)
    f = (np.exp(-a*t) - np.exp(-(a+b)*t))/norm; Sv = (np.exp(-a*t)/a - np.exp(-(a+b)*t)/(a+b))/norm
    return np.log(f), np.log(Sv)
def m_weib(p, t):
    k, s = abs(p[0]), abs(p[1]); return np.log(k/s) + (k-1)*np.log(t/s) - (t/s)**k, -(t/s)**k
def m_logn(p, t):
    mu, sg = p[0], abs(p[1]); z = (np.log(t)-mu)/sg; return stats.norm.logpdf(z) - np.log(sg*t), stats.norm.logsf(z)
def m_gamma(p, t):
    k, s = abs(p[0]), abs(p[1]); return stats.gamma.logpdf(t, k, scale=s), stats.gamma.logsf(t, k, scale=s)
def m_shift(p, t):     # harsh-rule caricature: no risk before age d, constant after (d capped below the youngest death)
    d, r = abs(p[0]), abs(p[1]); return np.where(t > d, np.log(r) - r*(t-d), -1e6), np.where(t > d, -r*(t-d), 0.0)
def fit(fn, x0, t, cens):
    def nll(p):
        lf, lS = fn(p, t); v = -(lf[~cens].sum() + lS[cens].sum()); return v if np.isfinite(v) else 1e12
    best = None
    for sc in (1.0, 0.5, 2.0):
        r = minimize(nll, np.array(x0)*sc, method="Nelder-Mead", options={"xatol":1e-8, "fatol":1e-9, "maxiter":8000})
        if best is None or r.fun < best.fun: best = r
    return np.abs(best.x), -best.fun
def analyse(name, data):
    t = np.array([a for a, *_ in data], float); cens = np.array([c for _, c, *_ in data], bool)
    n = len(t); m = t.mean()
    print(f"\n=== {name}: n={n}, censored {cens.sum()}, mean {m:.0f}, median {np.median(t):.0f}, CV {t.std()/m:.2f}, min {t.min():.0f}, max {t.max():.0f}, share ending before quarter-mean {np.mean(t < .25*m):.3f}")
    models = [("constant risk", m_exp, [1/m], 1), ("saturating risk c*t/(h+t)", m_monod, [1/m*1.5, 60], 2), ("saturating risk c*(1-exp(-t/h))", m_expsat, [1/m*1.5, 60], 2),
              ("soft rule, k free", m_gen, [2.0, 1.5/m], 2), ("soft rule, k=2", m_k(2), [1.5/m], 1), ("soft rule, k=3", m_k(3), [1.8/m], 1),
              ("harsh caricature: safe youth then constant", m_shift, [t.min()*0.9, 1/m], 2), ("recording bias (Wand)", m_wand, [1/m, 2/m], 2),
              ("Weibull", m_weib, [1.3, m], 2), ("lognormal", m_logn, [np.log(m)-.3, .8], 2), ("gamma", m_gamma, [1.8, m/1.8], 2)]
    res = []
    for nm, fn, x0, k in models:
        p, ll = fit(fn, x0, t, cens); res.append((nm, p, ll, 2*k - 2*ll))
    best = min(r[3] for r in res)
    for nm, p, ll, aic in sorted(res, key=lambda r: r[3]):
        print(f"   {nm:45s} params {np.array2string(p, precision=5)}  logL {ll:.1f}  AIC {aic:.1f}  dAIC {aic-best:.1f}")
    # hazard by age band: endings per 1000 state-years
    bands = [(0, 50), (50, 100), (100, 200), (200, 300), (300, 500), (500, 5000)]
    out = []
    for a, b in bands:
        expo = np.clip(t, a, b).sum() - a*np.sum(t > a) if False else np.sum(np.clip(t - a, 0, b - a)); d = np.sum((t >= a) & (t < b) & ~cens)
        out.append((f"{a}-{b}", int(d), round(1000*d/expo, 2)))
    print("   endings per 1000 state-years by age band:", out)
    return t, cens
tm, cm = analyse("MOROS, formed 2000 BCE - 1800 CE", sel_moros())
analyse("MOROS, same window, uncensored only", [d for d in sel_moros() if not d[1]])
ts, cs = analyse("Seshat, formed 2000 BCE - 1800 CE, all", sel_seshat())
analyse("Seshat, window, non-quasi polities", sel_seshat(quasi=False))
# simulated lifespans vs raw data: two-sample KS with a fitted time scale
print()
for name, fn in {"harsh, k=3": "gaps_harsh_k3.json", "two of three, k=3": "gaps_k3_m2_nu300.json", "soft, k=2": "gaps_k2_m2_nu100.json", "soft, k=3": "gaps_k3_m3_nu100.json"}.items():
    g = np.array(json.load(open(fn)))
    line = f"{name} (n={len(g)}):"
    for dn, t, c in (("MOROS", tm, cm), ("Seshat", ts, cs)):
        tt = t[~c]; best = (9, None)
        for s in np.linspace(0.5, 1.8, 131):
            r = stats.ks_2samp(g*s*tt.mean()/g.mean(), tt); best = min(best, (r.statistic, r.pvalue))
        line += f"  vs {dn}: KS {best[0]:.3f} (p {best[1]:.3f})"
    print(line)
