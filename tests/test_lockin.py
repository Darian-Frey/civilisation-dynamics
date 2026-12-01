"""Lemma 1, Theorem 5 and Corollary 2 on the mean-field institution of Definition 11 (C-003, C-005; F-014)."""
import math, statistics
import pytest
from lockin import trial
from lemma1 import root


def test_root_is_fixed_point():
    for a in (0.1, 0.25, 0.34):
        x = root(a); assert math.isclose(x, math.exp(a*x), rel_tol=1e-9)
    assert math.isclose(root(1/math.e - 1e-9), math.e, rel_tol=1e-3)     # tangency at a = 1/e, x = e


@pytest.mark.parametrize("a", [0.10, 0.25, 0.34])
def test_lemma1_mean_lifetime(a):
    """C-003 (b): simulated mean lifetime within three standard errors of the smallest root of x = exp(a x)."""
    N = 30000
    res = [trial((a, 7919*i + 3, 10**7)) for i in range(N)]
    assert not any(s for s, _ in res)                 # below the threshold every line dies out
    ts = [t for _, t in res]
    m, se = statistics.mean(ts), statistics.stdev(ts)/math.sqrt(N)
    assert abs(m - root(a)) < 3*se


def test_theorem5_no_lockin_at_threshold():
    """C-005 (b): no lock-in at a/delta = 1/e in 6,000 trials (cap 4,000 living descendants, as lockin.py)."""
    assert sum(trial((1/math.e, 1000*i + 7, 4000))[0] for i in range(6000)) == 0


def test_corollary2_lockin_bound_above_threshold():
    """Corollary 2: for a > delta, lock-in probability at least 1 - delta/a (here a = 2: 0.5), to three standard errors."""
    N = 3000
    p = sum(trial((2.0, 1000*i + 13, 2000))[0] for i in range(N))/N
    assert p > 0.5 - 3*math.sqrt(0.25/N)
