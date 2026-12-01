"""Lifespan model comparison on the 321 MOROS states and the 287 Seshat polities (C-012; IMP-002).

Regenerates, from the data, the tables of the write-up section "Comparison with historical data":
the model comparison (Delta AIC), the fitted soft-rule values, the study's saturating curve refitted,
risk by age against the soft rule, and the Kolmogorov-Smirnov comparison with simulated lifespans.

Usage (from src/, data files in ../data, simulated gaps in ../results):
  python3 lifespans.py
"""
import json, os
import numpy as np
from scipy import stats
import histdata as hd

RESULTS = os.path.join(hd.HERE, "..", "results")
SIMS = [("Soft rule, k = 2", "gaps_k2_m2_nu100.json"), ("Soft rule, k = 3", "gaps_k3_m3_nu100.json"),
        ("Two-of-three rule, k = 3", "gaps_k3_m2_nu300.json"), ("Harsh rule, k = 3", "gaps_harsh_k3.json")]


def band_model(fn, p, edges):
    """Model-implied endings per 1,000 state-years in each band: (S(a) - S(b)) / integral of S over [a, b]."""
    out = []
    for a, b in edges:
        b = min(b, 5000.0); x = np.linspace(a, b, 4001)
        S = np.exp(fn(p, np.maximum(x, 1e-9))[1])
        out.append(1000*(S[0] - S[-1])/np.trapezoid(S, x))
    return out


def run():
    edges = ((0, 50), (50, 100), (100, 200), (200, 300), (300, 500), (500, 1e9))
    data = {}
    for name, rs in (("MOROS 321", hd.moros_rows("321")), ("Seshat 287", hd.seshat_rows()), ("MOROS 468", hd.moros_rows("468"))):
        t, c = hd.arrays(rs); data[name] = (t, c)
        res = hd.compare(t, c); best = res[0][3]
        print(f"\n=== {name}: n = {len(t)}, censored {c.sum()}, mean {t.mean():.0f}, "
              f"share ending before a quarter of the mean {np.mean(t[~c] < 0.25*t.mean()):.3f}")
        for nm, p, ll, aic in res:
            print(f"   {nm:46s} dAIC {aic - best:6.1f}   params {np.array2string(p, precision=5)}")
        fits = {nm: p for nm, p, _, _ in res}
        k2 = fits["Soft rule, k = 2"][0]
        print(f"   soft rule k = 2: r = {k2:.5f} per year, mean lifespan {1.5/k2:.0f} years, one foundation lost per {1/k2:.0f} years")
        kf = fits["Soft rule, k free"]; sat = fits["Saturating risk, as in the study"]
        print(f"   soft rule k free: k = {kf[0]:.2f}, r = {kf[1]:.4f};  saturating risk refitted: c = {sat[0]:.4f}, h = {sat[1]:.1f}")
        obs = hd.bands(t, c, edges)
        kk = 3 if name.startswith("Seshat") else 2
        mod = band_model(hd.m_k(kk), fits[f"Soft rule, k = {kk}"], edges)
        print(f"   risk by age, endings per 1,000 state-years (observed / soft rule k = {kk}):")
        for (lab, d, r), m in zip(obs, mod):
            print(f"      {lab:>9}: {r:5.1f} / {m:5.1f}   ({d} endings)")
    # simulated lifespans against the completed MOROS-321 lifespans, time scale fitted
    t, c = data["MOROS 321"]; tt = t[~c]
    print(f"\n=== Simulated lifespans against the {len(tt)} completed MOROS 321 lifespans (two-sample KS, time scale fitted)")
    for nm, fn in SIMS:
        g = np.array(json.load(open(os.path.join(RESULTS, fn))))
        best = (9.0, None)
        for s in np.linspace(0.5, 1.8, 131):
            r = stats.ks_2samp(g*s*tt.mean()/g.mean(), tt); best = min(best, (r.statistic, r.pvalue))
        print(f"   {nm:28s} n = {len(g):4d}, share before a quarter of the mean {np.mean(g < 0.25*g.mean()):.3f}, "
              f"distance {best[0]:.3f}, p {best[1]:.2f}")


if __name__ == "__main__":
    run()
