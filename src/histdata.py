"""Shared data loading and lifespan models for the historical analyses (IMP-002).

Data: Scheffer et al. (2023), PNAS 120(48), e2218834120, Datasets S01 (Seshat) and S02 (MOROS); see BUILD.md.
The models and the fitting routine are copied from rawfit.py, which is left unchanged so that its output stays
traceable. Ages are in years. Each selection returns arrays t (lifespan) and cens (True if still in existence).

Subsets (D-006):
  MOROS 468  states formed 2000 BCE to 1800 CE with a positive age
  MOROS 321  the same, leaving out the 147 Chinese states credited to the source "Xu"
  MOROS Xu   those 147 states
  Seshat 287 polities formed 2000 BCE to 1800 CE with a positive age, not flagged as quasi-polities
"""
import csv, os
import numpy as np
from scipy.optimize import minimize
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
MOROS_FILE = os.path.join(DATA, "pnas.2218834120.sd02.csv")
SESHAT_FILE = os.path.join(DATA, "pnas.2218834120.sd01.csv")


def num(x):
    try: return float(x)
    except Exception: return None


def rows(path):
    return list(csv.DictReader(open(path, encoding="utf-8", errors="replace")))


def moros_rows(subset="321", path=MOROS_FILE, lo=-2000, hi=1800):
    out = []
    for r in rows(path):
        f, a = num(r["formation"]), num(r["age"])
        if f is None or a is None or a <= 0 or not lo <= f <= hi: continue
        xu = r["Source"].strip() == "Xu"
        if subset == "468" or (subset == "321" and not xu) or (subset == "xu" and xu): out.append(r)
    return out


def seshat_rows(path=SESHAT_FILE, quasi=False, lo=-2000, hi=1800):
    out = []
    for r in rows(path):
        f, a = num(r["formation"]), num(r["age"])
        if f is None or a is None or a <= 0 or not lo <= f <= hi: continue
        q = r["quasi_polity"].strip().upper() == "TRUE"
        if quasi is None or q == quasi: out.append(r)
    return out


def arrays(rs):
    t = np.array([num(r["age"]) for r in rs], float)
    cens = np.array([r.get("censored", "FALSE").strip().upper() == "TRUE" for r in rs], bool)
    return t, cens


# ---- lifespan models: each returns (log density, log survival) at ages t ----
def m_exp(p, t): r = abs(p[0]); return np.log(r) - r*t, -r*t
def m_monod(p, t):
    c, h = abs(p[0]), abs(p[1]); H = c*(t - h*np.log1p(t/h)); return np.log(c*t/(h+t)) - H, -H
def m_gen(p, t):
    k, r = abs(p[0]), abs(p[1]); e = -np.expm1(-r*t); F = e**k
    return np.log(k*r) - r*t + (k-1)*np.log(e), np.log1p(-np.minimum(F, 1-1e-15))
def m_k(k): return lambda p, t: m_gen([k, p[0]], t)
def m_wand(p, t):
    a, b = abs(p[0]), abs(p[1]); norm = 1/a - 1/(a+b)
    f = (np.exp(-a*t) - np.exp(-(a+b)*t))/norm; Sv = (np.exp(-a*t)/a - np.exp(-(a+b)*t)/(a+b))/norm
    return np.log(f), np.log(Sv)
def m_weib(p, t):
    k, s = abs(p[0]), abs(p[1]); return np.log(k/s) + (k-1)*np.log(t/s) - (t/s)**k, -(t/s)**k
def m_gamma(p, t):
    k, s = abs(p[0]), abs(p[1]); return stats.gamma.logpdf(t, k, scale=s), stats.gamma.logsf(t, k, scale=s)
def m_shift(p, t):
    d, r = abs(p[0]), abs(p[1]); return np.where(t > d, np.log(r) - r*(t-d), -1e6), np.where(t > d, -r*(t-d), 0.0)
def m_prop5(k):
    """Proposition 5: constant background risk q plus the soft rule with k founders lost at rate r."""
    def f(p, t):
        q, r = abs(p[0]), abs(p[1]); e = -np.expm1(-r*t)
        S1 = np.maximum(-np.expm1(k*np.log(np.maximum(e, 1e-300))), 1e-300)   # 1 - e^k
        f1 = k*r*np.exp(-r*t)*e**(k-1)
        return np.log(q*S1 + f1) - q*t, np.log(S1) - q*t
    return f


def models(t):
    """The model set of the write-up's comparison table, with starting values."""
    m = t.mean()
    return [("Soft rule, k = 2", m_k(2), [1.5/m], 1), ("Soft rule, k = 3", m_k(3), [1.8/m], 1),
            ("Soft rule, k free", m_gen, [2.0, 1.5/m], 2), ("Saturating risk, as in the study", m_monod, [1.5/m, 60], 2),
            ("Recording bias (Wand)", m_wand, [1/m, 2/m], 2), ("Gamma", m_gamma, [1.8, m/1.8], 2),
            ("Weibull", m_weib, [1.3, m], 2), ("Harsh rule: no risk in youth, constant after", m_shift, [t.min()*0.9, 1/m], 2),
            ("Constant risk", m_exp, [1/m], 1)]


def fit(fn, x0, t, cens):
    """Maximum likelihood with right-censoring; Nelder-Mead from three scalings of x0. Returns (params, logL)."""
    def nll(p):
        lf, lS = fn(p, t); v = -(lf[~cens].sum() + lS[cens].sum()); return v if np.isfinite(v) else 1e12
    best = None
    for sc in (1.0, 0.5, 2.0):
        r = minimize(nll, np.array(x0, float)*sc, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-9, "maxiter": 8000})
        if best is None or r.fun < best.fun: best = r
    return np.abs(best.x), -best.fun


def compare(t, cens, extra=()):
    """Fit every model; returns list of (name, params, logL, AIC), sorted by AIC."""
    res = []
    for nm, fn, x0, k in list(models(t)) + list(extra):
        p, ll = fit(fn, x0, t, cens); res.append((nm, p, ll, 2*k - 2*ll))
    return sorted(res, key=lambda r: r[3])


def bands(t, cens, edges=((0, 50), (50, 100), (100, 200), (200, 300), (300, 500), (500, 1e9))):
    """Endings per 1,000 state-years in each age band: list of (label, endings, rate)."""
    out = []
    for a, b in edges:
        expo = np.sum(np.clip(t - a, 0, b - a)); d = np.sum((t >= a) & (t < b) & ~cens)
        out.append((f"{a:.0f}-{b:.0f}" if b < 1e8 else f"over {a:.0f}", int(d), 1000*d/expo if expo else float("nan")))
    return out
