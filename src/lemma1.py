"""Large-sample check of Lemma 1: mean lifetime of the mean-field institution (C-003; IMP-002).

Below the threshold a < delta/e every founder's line dies out, and its mean lifetime should be the smallest root
of x = exp(a x)/delta. Uses lockin.trial (Definition 11) with delta = 1 and a cap large enough never to bind.
Falsification condition (b) of C-003: a simulated mean more than three standard errors from the root.

Usage (from src/):  python3 lemma1.py [N]        (N founders per value of a; default 150,000)
"""
import math, sys, statistics
from multiprocessing import Pool
from lockin import trial


def root(a, delta=1.0):
    x = 1/delta
    for _ in range(10000): x = math.exp(a*x)/delta
    return x


def run(N=150000, values=(0.10, 0.25, 0.30, 0.34), procs=8):
    print(f"Lemma 1, delta = 1, {N} founders per value; seeds 1000*i + 11")
    with Pool(procs) as pool:
        for a in values:
            res = pool.map(trial, [(a, 1000*i + 11, 10**7) for i in range(N)], chunksize=500)
            if any(s for s, _ in res): print(f"   a = {a}: cap reached in some trial"); continue
            ts = [t for _, t in res]; m = statistics.mean(ts); se = statistics.stdev(ts)/math.sqrt(N); x = root(a)
            print(f"   a = {a:.2f}: predicted {x:.3f}, simulated {m:.3f} (se {se:.3f}), {abs(m - x)/se:.1f} standard errors")


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 150000)
