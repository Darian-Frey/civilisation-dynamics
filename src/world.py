import random, math, sys, json
import numpy as np
# Many states on an L x L grid (torus). Each state: a set of sites, s foundations left (starts at k), a birth year.
#  - each remaining foundation is lost at rate r and never repaired (soft rule)
#  - a state with no foundations left collapses ("exhaustion")
#  - every state also collapses at a constant background rate q ("background")
#  - across each border edge, at rate a, the side with strictly more foundations conquers the other state whole
#  - a collapsed state fragments into single-site states with k fresh foundations each
def run(L, k, r, q, a, T, seed, cohort=False, quiet_until=0.0, sample=25.0):
    rng = random.Random(seed)
    owner = [[i*L + j for j in range(L)] for i in range(L)]
    S = {}      # id -> [sites, s, birth, founding_member]
    ids = []; pos = {}
    def add(sid, sites, t, founder=False):
        S[sid] = [sites, k, t, founder]; pos[sid] = len(ids); ids.append(sid)
    def rem(sid):
        p = pos.pop(sid); last = ids.pop()
        if last != sid: ids[p] = last; pos[last] = p
        del S[sid]
    nid = L*L
    for i in range(L):
        for j in range(L): add(i*L + j, [(i, j)], 0.0, True)
    E = 2*L*L; t = 0.0; ends = []; series = []; nexts = 0.0; coh = []
    def fragment(sid, t):
        nonlocal nid
        sites = S[sid][0]; rem(sid)
        for (i, j) in sites:
            owner[i][j] = nid; add(nid, [(i, j)], t); nid += 1
    while t < T:
        n = len(ids)
        Ra = a*E if t >= quiet_until else 0.0; Rf = r*k*n; Rq = q*n; R = Ra + Rf + Rq
        t += rng.expovariate(R)
        while t >= nexts:
            series.append((nexts, n, max(len(S[x][0]) for x in ids)/(L*L)))
            if cohort: coh.append((nexts, sum(1 for x in ids if S[x][3])))
            nexts += sample
        u = rng.random()*R
        if u < Ra:
            i = rng.randrange(L); j = rng.randrange(L)
            if rng.random() < 0.5: i2, j2 = (i+1) % L, j
            else: i2, j2 = i, (j+1) % L
            A, B = owner[i][j], owner[i2][j2]
            if A == B: continue
            sa, sb = S[A][1], S[B][1]
            if sa == sb: continue
            w, l = (A, B) if sa > sb else (B, A)
            ends.append((t - S[l][2], "conquest", len(S[l][0]), t, S[l][3]))
            for (x, y) in S[l][0]: owner[x][y] = w
            S[w][0].extend(S[l][0]); rem(l)
        elif u < Ra + Rf:
            sid = ids[rng.randrange(n)]
            if rng.random() < S[sid][1]/k:
                S[sid][1] -= 1
                if S[sid][1] == 0:
                    ends.append((t - S[sid][2], "exhaustion", len(S[sid][0]), t, S[sid][3])); fragment(sid, t)
        else:
            sid = ids[rng.randrange(n)]
            ends.append((t - S[sid][2], "background", len(S[sid][0]), t, S[sid][3])); fragment(sid, t)
    return ends, series, coh
def weib_shape(t, ev):
    from scipy.optimize import minimize
    def nll(p):
        kk, s = abs(p[0]), abs(p[1]); return -(np.sum(np.log(kk/s) + (kk-1)*np.log(t[ev]/s)) - np.sum((t/s)**kk))
    rr = minimize(nll, [1.2, t.mean()*1.5], method="Nelder-Mead", options={"maxiter": 4000}); return abs(rr.x[0])
def report(ends, series, T, burn):
    e = [x for x in ends if x[3] > burn]
    t = np.array([x[0] for x in e]); cause = np.array([x[1] for x in e]); size = np.array([x[2] for x in e])
    t = np.maximum(t, 0.5)
    out = {"n": len(t), "mean": t.mean(), "median": float(np.median(t)), "cv": t.std()/t.mean(), "early": float(np.mean(t < .25*t.mean()))}
    bands = [(0, 100), (100, 200), (200, 300), (300, 1e9)]
    for c in ("conquest", "background", "exhaustion"):
        m = cause == c; out["share_"+c] = float(m.mean())
        out["haz_"+c] = [round(1000*np.sum((t >= a) & (t < b) & m)/np.sum(np.clip(t - a, 0, b - a)), 2) for a, b in bands]
    internal = cause != "conquest"
    out["haz_internal"] = [round(1000*np.sum((t >= a) & (t < b) & internal)/np.sum(np.clip(t - a, 0, b - a)), 2) for a, b in bands]
    out["shape_conquest"] = weib_shape(t, cause == "conquest") if (cause == "conquest").sum() > 20 else None
    out["shape_internal"] = weib_shape(t, internal) if internal.sum() > 20 else None
    ns = np.array([x[1] for x in series if x[0] > burn]); big = np.array([x[2] for x in series if x[0] > burn])
    out["states_mean"] = ns.mean(); out["states_min"] = int(ns.min()); out["states_max"] = int(ns.max()); out["largest_share_mean"] = big.mean(); out["largest_share_max"] = big.max()
    out["time_largest_over_half"] = float(np.mean(big > .5))
    return out
if __name__ == "__main__":
    L = 20; T = 150000.0
    for k, r, q in ((2, 0.0053, 0.00071), (3, 0.0053, 0.00071)):
        for a in (0.0003, 0.001, 0.003, 0.01, 0.03):
            ends, series, _ = run(L, k, r, q, a, T, 5)
            o = report(ends, series, T, 5000)
            print(f"k={k} a={a}: n={o['n']} mean {o['mean']:.0f} median {o['median']:.0f} CV {o['cv']:.2f} early {o['early']:.3f} | conquest share {o['share_conquest']:.2f} risk by age {o['haz_conquest']} shape {o['shape_conquest']:.2f} | internal risk {o['haz_internal']} shape {o['shape_internal']:.2f} (exhaustion share {o['share_exhaustion']:.2f}) | states mean {o['states_mean']:.0f} [{o['states_min']}-{o['states_max']}] largest share mean {o['largest_share_mean']:.2f} max {o['largest_share_max']:.2f}, time one state holds over half: {o['time_largest_over_half']:.2f}")
