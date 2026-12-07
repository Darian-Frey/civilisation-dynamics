"""The unified engine (F-013): architectural invariant 7 after every event, in every mode, and basic behaviour."""
import math
import pytest
from engine import Config, Society, simulate
import random

MODES = {
    "harsh, fixed budget": Config(k=3, natural=120, budget=0.85, T=150),
    "soft rule, standalone founders": Config(k=3, m=3, natural=120, budget=0.85, T=150),
    "two-of-three with repair and renewal": Config(k=3, m=2, natural=120, budget=0.8, repair=0.5, renew=0.02, T=150),
    "technology with growth response": Config(k=3, natural=120, budget=0.9, tau=0.05, b=3.0, eps=0.5, T=150),
    "resource and stores": Config(k=3, natural=120, budget=1.3, resource=dict(g=0.05, d=0.015, draw="const"), stores=1.0, T=150),
    "lagged shedding": Config(k=3, natural=120, budget=1.3, resource=dict(g=0.05, d=0.015, draw="const"), lag=0.05, T=150),
    "population with harvests": Config(k=3, natural=120, budget=1.2, population=dict(r=0.05, g=0.1, d=0.03, gamma=0.3),
                                       harvest=(20.0, 0.5), T=150, burn=30),
    "population without floors": Config(k=1, natural=120, budget=1.2, population=dict(r=0.02, g=0.1, d=0.08, floors=False), T=150, burn=30),
}


@pytest.mark.parametrize("name", list(MODES))
def test_invariants_hold_after_every_event(name):
    """Invariant 7 (leaves are exactly the living institutions with no living children) and the rest of the
    graph's bookkeeping are checked after every event of a short run."""
    r = simulate(MODES[name], seed=3, debug=True)
    assert r.series


def test_deterministic():
    a = simulate(MODES["harsh, fixed budget"], 5).crises; b = simulate(MODES["harsh, fixed budget"], 5).crises
    assert a == b


def test_cascade_rules():
    """Harsh rule: a failure takes every descendant. Soft rule (m = k): a dependent survives while any support lives."""
    rng = random.Random(1)
    for m, k in ((1, 2), (2, 2)):
        S = Society(k, m)
        for _ in range(200): S.add(rng)
        S.check()
        lost = S.fail(0)                       # the first founder
        S.check()
        if m == 1: assert lost > 1
        else: assert lost == 1                 # standalone founder: nothing falls with it alone


def test_natural_size_k1():
    """Constrained retirement with k = 1 settles near N = e nu (C-004), here at a small size and a loose tolerance."""
    r = simulate(Config(k=1, natural=math.e*400, budget=10.0, T=400, burn=150), 2).summary()
    assert abs(r["size"] - 1) < 0.05


def test_bug003_no_deficit_once_unpayable():
    """BUG-003 fix (C-031, D-024): with lagged shedding, a deficit drawn from the resource and pay_floor, the society is
    never over budget after any event while the stock is below pay_floor. The run must reach that state."""
    cfg = Config(k=1, natural=120, budget=1.3, resource=dict(g=0.05, d=0.015, draw="const"), lag=0.05, deficit=1.0,
                 pay_floor=0.05, T=500, burn=0, sample=1.0)
    r = simulate(cfg, seed=11, debug=True)            # debug asserts the condition after every event
    assert min(x[3] for x in r.series) < 0.06         # the stock did reach the threshold


def test_bug004_floor_free_population():
    """BUG-004 fix (C-033, D-026): without floors, a society past the stability line ends with stock, population and
    institutions all at exactly zero; inside the line the population settles at its equilibrium."""
    bust = simulate(Config(k=1, natural=120, budget=1.2, population=dict(r=0.02, g=0.1, d=0.08, floors=False),
                           T=800, burn=0, sample=5.0), seed=4, debug=True)
    end = bust.series[-1]
    assert end[3] == 0.0 and end[4] == 0.0 and end[1] == 0
    steady = simulate(Config(k=1, natural=120, budget=1.2, population=dict(r=0.05, g=0.1, d=0.03, floors=False),
                             T=800, burn=0, sample=5.0), seed=4)
    late = [x[4] for x in steady.series if x[0] > 400]
    assert all(abs(p/0.7 - 1) < 0.01 for p in late)
