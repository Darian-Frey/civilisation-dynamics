import numpy as np, itertools, json, sys
from multiprocessing import Pool
from world import run
# Targets from the 321 MOROS states: total risk by age band (endings per 1000 state-years) and the conquest share of classified endings
TOT = np.array([2.45, 4.19, 5.78, 5.60]); SHARE = np.array([0.47, 0.66, 0.72, 0.81])
bands = [(0, 100), (100, 200), (200, 300), (300, 1e9)]
def summarise(ends, burn):
    e = [x for x in ends if x[3] > burn]; t = np.maximum(np.array([x[0] for x in e]), 0.5); conq = np.array([x[1] == "conquest" for x in e])
    tot = np.array([1000*np.sum((t >= a) & (t < b))/np.sum(np.clip(t - a, 0, b - a)) for a, b in bands])
    sh = np.array([np.sum((t >= a) & (t < b) & conq)/max(1, np.sum((t >= a) & (t < b))) for a, b in bands])
    return tot, sh, t, conq
def job(p):
    k, r, a, q = p
    ends, series, _ = run(16, k, r, q, a, 40000.0, 3)
    tot, sh, t, conq = summarise(ends, 4000)
    loss = np.sum(np.log(tot/TOT)**2) + np.sum((sh - SHARE)**2)*4
    return loss, p, tot.round(2).tolist(), sh.round(2).tolist(), float(t.mean())
if __name__ == "__main__":
    grid = list(itertools.product((2, 3, 4, 6), (0.0007, 0.001, 0.0015, 0.002, 0.003, 0.005), (0.0003, 0.0006, 0.001, 0.002, 0.004, 0.008), (0.0010, 0.0014, 0.0018)))
    with Pool(2) as pool: res = pool.map(job, grid, chunksize=4)
    res.sort(key=lambda x: x[0])
    for x in res[:12]: print(f"loss {x[0]:.3f} k={x[1][0]} r={x[1][1]} a={x[1][2]} q={x[1][3]} total risk {x[2]} conquest share {x[3]} mean life {x[4]:.0f}")
    print("target total", TOT.tolist(), "share", SHARE.tolist(), "mean 242")
    json.dump(res[:12], open("worldfit.json", "w"))
