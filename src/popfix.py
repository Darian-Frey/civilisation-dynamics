"""C-033: the population equations without the floors of pop.py (BUG-004).

Runs the engine's floor-free population mode in the four regimes of pop.py A, and the harvest-failure setting of
C-021 with and without floors, over seeds 1-10, and tests the falsification conditions of C-033 as written before
the run. Progress goes to stderr; the report to stdout and, with --out, to a file.

Usage (from src/):  ../.venv/bin/python popfix.py [--procs P] [--out ../results/popfix.txt]
"""
import argparse, json, os, statistics, sys, time
from multiprocessing import Pool
from engine import Config, simulate, interpreter

SEEDS = list(range(1, 11)); N0 = 600.0; T = 9000.0; BURN = 1000.0; G = 0.10
REGIMES = {"steady": (0.05, 0.03), "damped": (0.05, 0.06), "boom and bust": (0.02, 0.08), "strong boom and bust": (0.01, 0.09)}


def job(a):
    kind, name, k, floors, seed = a
    r, d = REGIMES[name]
    cfg = Config(k=k, natural=N0, budget=1.2, population=dict(r=r, g=G, d=d, floors=floors),
                 harvest=(200.0, 0.5) if kind == "harvest" else None, T=T, burn=BURN, sample=2.0)
    res = simulate(cfg, seed); s = res.series; peq = 1 - d/G; last = s[-1]
    return a, dict(p_ratio=statistics.mean(x[4]/peq for x in s if x[0] > BURN), majors=res.summary()["majors"],
                   rate=res.summary()["rate"], end_stock=last[3], end_p=last[4], end_N=last[1], end_t=last[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--procs", type=int, default=15); ap.add_argument("--out")
    a = ap.parse_args()
    jobs = [("regime", n, k, False, s) for n in REGIMES for k in (1, 3) for s in SEEDS]
    jobs += [("harvest", "steady", k, fl, s) for k in (1, 3) for fl in (True, False) for s in SEEDS]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 12 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    L = []; out = L.append; fired = []
    out(f"C-033. Population without floors (engine.py, {interpreter()}). Seeds 1-10.")
    for name in REGIMES:
        for k in (1, 3):
            r = [res[("regime", name, k, False, s)] for s in SEEDS]
            pr = [x["p_ratio"] for x in r]; maj = [x["majors"] for x in r]
            out(f"{name:22s} k={k}: p/p_eq over t>1000 mean {statistics.mean(pr):.4f} (range {min(pr):.4f}-{max(pr):.4f}); majors per seed {maj}; "
                f"end: stock max {max(x['end_stock'] for x in r):.3g}, population max {max(x['end_p'] for x in r):.3g}, institutions max {max(x['end_N'] for x in r)}")
            if name in ("steady", "damped") and (any(abs(v - 1) > 0.02 for v in pr) or any(maj)): fired.append(f"(a) {name} k={k}")
            if "boom" in name and any(x["end_stock"] > 0 or x["end_p"] > 0 or x["end_N"] > 0 for x in r): fired.append(f"(b) {name} k={k}")
    out("\nHarvest failures (steady regime, 50% of the stock lost every 200 time units on average), majors per 1,000 time units:")
    for k in (1, 3):
        w = [res[("harvest", "steady", k, True, s)]["rate"] for s in SEEDS]; wo = [res[("harvest", "steady", k, False, s)]["rate"] for s in SEEDS]
        spread = max(statistics.stdev(w), statistics.stdev(wo)); diff = statistics.mean(wo) - statistics.mean(w)
        out(f"   k={k}: with floors {statistics.mean(w):.3f} (sd {statistics.stdev(w):.3f}), without {statistics.mean(wo):.3f} (sd {statistics.stdev(wo):.3f}); "
            f"difference {diff:+.3f}, spread {spread:.3f}")
        if abs(diff) > spread: fired.append(f"(c) k={k}")
    out("\nConditions: (a) steady/damped: |p/p_eq - 1| > 0.02 or any major collapse; (b) boom and bust: anything left at the end; (c) harvest: |difference| > spread")
    out("Fired: " + "; ".join(fired) if fired else "No condition fired.")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


if __name__ == "__main__":
    main()
