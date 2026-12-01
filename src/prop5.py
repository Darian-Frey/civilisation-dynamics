"""Proposition 5 fit: constant background risk q plus the soft rule (C-014; IMP-002).

P(T > t) = exp(-q t) [1 - (1 - exp(-r t))^k], fitted by maximum likelihood with k fixed, on the three datasets of
the write-up. Delta AIC is against the best model of the standard comparison set (histdata.models) on the same data.

Usage (from src/):  python3 prop5.py
"""
import numpy as np
import histdata as hd


def run():
    cases = [("MOROS, 321 states", hd.moros_rows("321"), 2), ("MOROS, all 468 states", hd.moros_rows("468"), 3),
             ("Seshat, 287 polities", hd.seshat_rows(), 3)]
    print(f"{'Dataset':24s} {'k':>2s} {'q per 1,000 years':>18s} {'r per year':>11s} {'dAIC':>6s}   best of the standard set")
    for name, rs, k in cases:
        t, c = hd.arrays(rs)
        std = hd.compare(t, c)
        m = t.mean(); best = None
        for q0 in (0.2/m, 0.5/m, 1/m):                      # several starts: the likelihood surface has a ridge
            p, ll = hd.fit(hd.m_prop5(k), [q0, 1.5/m], t, c)
            if best is None or ll > best[1]: best = (p, ll)
        p, ll = best; aic = 4 - 2*ll
        print(f"{name:24s} {k:2d} {1000*p[0]:18.2f} {p[1]:11.4f} {aic - std[0][3]:6.1f}   {std[0][0]}")


if __name__ == "__main__":
    run()
