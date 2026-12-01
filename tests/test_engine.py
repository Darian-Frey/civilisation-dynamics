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
