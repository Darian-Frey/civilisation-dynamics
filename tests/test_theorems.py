"""Theorems 1 and 2, Corollary 1, Propositions 1 and 2 (C-001, C-002; F-014).

Simulations reuse the functions of src/checks.py. Tolerances: the falsification conditions of C-001 and C-002
where they give one, otherwise three standard errors (or the stated absolute margin for the limit laws).
"""
import math, random, statistics
import pytest
from conftest import load_functions

checks = load_functions("checks.py")


def mean_se(v):
    return statistics.mean(v), statistics.stdev(v)/math.sqrt(len(v))


def test_theorem1_collapse_time_within_bounds():
    """C-001 (b): with 10^5 trials, mean collapse time within E/(lam mu) and E/(lam mu) + E[c^2]/(lam mu^2)
    (here 50 and 52, exponential costs with mu = 1) to three standard errors."""
    random.seed(101)
    m, se = mean_se([checks["t1"]() for _ in range(100000)])
    assert 50.0 - 3*se < m <= 52.0 + 3*se
    assert abs(m - 51.0) < 3*se            # exponential costs: overshoot is memoryless, E[tau] = (E + mu)/(lam mu)


def test_corollary1_ruin_probability():
    """Corollary 1: from zero capital with g = 2 > lam mu = 1, ruin probability lam mu / g = 0.5 (exponential costs)."""
    random.seed(102)
    n = 20000
    p = sum(checks["ruin"](0.0) for _ in range(n))/n
    assert abs(p - 0.5) < 3*math.sqrt(0.25/n)


def test_theorem2_exact_lifetime_equal_costs():
    """Theorem 2 part 5: simulated mean collapse time against the exact formula, lam = 1, delta = 0.1, K = 15."""
    random.seed(103)
    m, se = mean_se([checks["simfree"](1.0, 0.1, 15) for _ in range(4000)])
    assert abs(m - checks["exact"](1.0, 0.1, 15)) < 3*se


def test_theorem2_overloaded_collapse_time():
    """C-002 (b): for rho > 1 at nbar >= 1000, collapse time within 5% of t* = ln(rho/(rho - 1))/delta (rho = 2)."""
    random.seed(104)
    m = statistics.mean(checks["simfree"](2000.0, 1.0, 1001) for _ in range(300))
    assert abs(m/math.log(2) - 1) < 0.05


def log_exact(lam, delta, K):
    """log E[tau] for equal costs, by the recursion S_m = 1 + (m/nu) S_(m-1), which avoids large factorials."""
    nu = lam/delta; S = 0.0; tot = 0.0
    for m in range(K):
        S = 1.0 + (m/nu)*S if m else 1.0
        tot += S
    return math.log(tot/lam)


def test_exact_formula_recursion_matches_checks():
    assert math.isclose(math.exp(log_exact(1.0, 0.1, 15)), checks["exact"](1.0, 0.1, 15), rel_tol=1e-9)


@pytest.mark.parametrize("rho", [0.5, 0.7])
def test_theorem2_underloaded_growth_rate(rho):
    """C-002 (c): for rho < 1, the exponential growth rate of E[tau] in nbar is within 10% of h = rho - 1 - ln rho.
    Measured from the exact formula as the slope of log E[tau] between nbar = 400 and 800, at fixed rho."""
    def le(nbar):
        K = nbar + 1; return log_exact(rho*nbar, 1.0, K)
    slope = (le(800) - le(400))/400
    h = rho - 1 - math.log(rho)
    assert abs(slope/h - 1) < 0.10


@pytest.mark.parametrize("k", [1, 2, 3])
def test_proposition1_leaf_fraction(k):
    """Proposition 1: under the ratchet and rule R(k) the leaf fraction tends to 1/(k + 1); n = 100,000, margin 0.006."""
    random.seed(105 + k)
    n = 100000; has = bytearray(n)
    for i in range(k, n):
        for p in random.sample(range(i), k): has[p] = 1
    assert abs((n - sum(has))/n - 1/(k + 1)) < 0.006


@pytest.mark.parametrize("s", [2, 10, 100])
def test_proposition2_cascade_law(s):
    """Proposition 2: for k = 1, P(S >= s) tends to 1/s; n = 200,000, margin 10% of 1/s."""
    random.seed(110 + s)
    n = 200000; sz = checks["tree"](n)
    assert abs(sum(1 for x in sz if x >= s)/n*s - 1) < 0.10
