"""Exact regeneration of stored results (F-011, F-014).

Seeds are fixed, so these runs must reproduce the stored numbers exactly. Tests that need the PNAS data files are
skipped when data/ is absent (BUILD.md).
"""
import math, statistics
import pytest
from conftest import have_data

needs_data = pytest.mark.skipif(not have_data(), reason="PNAS data files not in data/ (see BUILD.md)")


def test_irrev_tech_reversible_reproduces_e3b():
    """With an unlimited pool irrev_tech.py must reproduce the eps = 0.5, b = 5 line of results/e3b.txt."""
    import irrev_tech
    crises, series, _ = irrev_tech.run(None, 5, T=8000.0)
    cr = [c for c in crises if c[0] > 500.0]; major = [c for c in cr if c[1] >= 0.5]
    gaps = [y[0] - x[0] for x, y in zip(major[:-1], major[1:])]
    s = [x for x in series if x[0] > 500.0]
    assert len(major) == 10
    assert round(statistics.mean(gaps)) == 768
    assert round(statistics.mean(c[1] for c in major), 2) == 0.79
    assert round(statistics.mean(x[1] for x in s), 2) == 1.06
    assert round(statistics.mean(c[2] for c in major)) == 26


def test_popfree_peaks_match_writeup():
    """Floor-free population integration: peaks of the write-up's expansion table and the stability verdicts."""
    import numpy as np
    from scipy.integrate import solve_ivp
    from popfree import ROWS
    expected = [1.03, 1.39, 1.36, 2.10, 3.53]
    for (r, d), peak in zip(ROWS, expected):
        f = lambda t, y: [r*y[0]*(1 - y[0]/y[1]), 0.1*y[1]*(1 - y[1]) - d*y[0]]
        gone = lambda t, y: y[1] - 1e-12; gone.terminal = True
        s = solve_ivp(f, (0, 5000), [0.01, 1.0], method="LSODA", events=gone, rtol=1e-10, atol=1e-14)
        assert round(s.y[0].max()/(1 - d/0.1), 2) == peak
        assert bool(s.t_events[0].size) == (not (d < 0.1 and 2*d < r + 0.1))   # exhausted iff beyond the line


@needs_data
def test_era_table():
    """C-013: the era table and the founding cohort, exactly."""
    import histdata as hd
    from eras import ERAS
    F = [(hd.num(r["formation"]), hd.num(r["collapse"])) for r in hd.moros_rows("xu")]
    got = []
    for _, s, e in ERAS:
        alive = sum(1 for f, c in F if f <= s and c > s); end = sum(1 for f, c in F if s <= c < e)
        expo = sum(max(0.0, min(c, e) - max(f, s)) for f, c in F)
        got.append((alive, end, round(1000*end/expo, 1)))
    assert got == [(63, 6, 0.3), (93, 80, 4.4), (25, 31, 6.7), (3, 3, 6.4), (1, 17, 22.7), (0, 4, 12.2)]
    coh = [x for x in F if -1100 <= x[0] <= -1000]
    assert len(coh) == 82 and [sum(1 for f, c in coh if c > y) for y in (-771, -476, -221)] == [76, 17, 2]


@needs_data
def test_subsets_and_soft_rule_fit():
    """C-012: subset sizes, the soft-rule fit on MOROS 321 and the refitted saturating curve."""
    import histdata as hd
    t, c = hd.arrays(hd.moros_rows("321"))
    assert len(t) == 321 and int(c.sum()) == 4 and len(hd.seshat_rows()) == 287
    p, _ = hd.fit(hd.m_k(2), [1.5/t.mean()], t, c)
    assert round(p[0], 5) == 0.00615
    p, _ = hd.fit(hd.m_monod, [1.5/t.mean(), 60], t, c)
    assert round(p[0], 4) == 0.0064 and round(p[1]) == 62


@needs_data
def test_proposition5_fit_moros321():
    """C-014: Proposition 5 on MOROS 321 with k = 2: q = 0.71 per 1,000 years, r = 0.0053 (IMP-002 acceptance)."""
    import histdata as hd
    t, c = hd.arrays(hd.moros_rows("321")); m = t.mean(); best = None
    for q0 in (0.2/m, 0.5/m, 1/m):
        p, ll = hd.fit(hd.m_prop5(2), [q0, 1.5/m], t, c)
        if best is None or ll > best[1]: best = (p, ll)
    assert round(1000*best[0][0], 2) == 0.71 and round(best[0][1], 4) == 0.0053
