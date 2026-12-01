"""C-030: lagged shedding when the deficit draws down the resource (BUG-003 fix; reopens C-019).

Runs the engine (engine.py) with lag = 1/sigma and deficit = kappa over seeds 1-10, and tests the falsification
conditions of C-030 as written before the run. Also reports the sensitivity check (kappa = 0.5, 2) and the old rule
(kappa = 0). Progress goes to stderr; the report to stdout and, with --out, to a file.

Usage (from src/):  ../.venv/bin/python lagfix.py [--procs P] [--out ../results/lagfix.txt]
"""
import argparse, json, os, statistics, sys, time
from multiprocessing import Pool
from engine import Config, simulate

SEEDS = list(range(1, 11)); LAGS = [None, 2, 20, 100, 500]; BURN = 500.0


def config(k, dg, lag, kappa):
    return Config(k=k, natural=600.0, budget=1.3, resource=dict(g=0.05, d=dg*0.05, draw="const"),
                  lag=(1.0/lag if lag else None), deficit=kappa, T=8000.0, burn=BURN, sample=2.0)


def job(a):
    k, dg, lag, kappa, seed = a
    r = simulate(config(k, dg, lag, kappa), seed)
    s = [x for x in r.series if x[0] > BURN]                 # (t, N, budget, stock, population, technologies, store)
    N0 = 600.0
    low = [x[1]/N0 for x in s if x[3] < 0.05]
    t03 = next((x[0] for x in s if x[3] < 0.3), None)
    fell = None
    if t03 is not None:
        fell = any(x[1] < 0.25*N0 for x in s if t03 <= x[0] <= t03 + 200)
    return a, dict(rho_min=min(x[3] for x in s), size_low=statistics.mean(low) if low else None, t03=t03, fell=fell,
                   size=statistics.mean(x[1]/N0 for x in s), over=statistics.mean(1.0 if x[1] > x[2] else 0.0 for x in s),
                   majors=r.summary()["majors"])


def m(v): v = [x for x in v if x is not None]; return statistics.mean(v) if v else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--procs", type=int, default=15); ap.add_argument("--out")
    a = ap.parse_args()
    jobs = [(k, dg, lag, 1.0, s) for k in (1, 3) for dg in (0.2, 0.3) for lag in LAGS for s in SEEDS]
    jobs += [(k, 0.3, lag, kap, s) for k in (1, 3) for lag in (100, 500) for kap in (0.0, 0.5, 2.0) for s in SEEDS]
    res = {}; start = time.time()
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job, jobs), 1):
            res[key] = v; el = time.time() - start; n = len(jobs)
            if i % 16 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    get = lambda k, dg, lag, kap: [res[(k, dg, lag, kap, s)] for s in SEEDS]
    L = []; out = L.append
    out("C-030. Lagged shedding with the deficit drawn from the resource (engine.py, deficit = kappa). Seeds 1-10, means over seeds.")
    out("lag 'none' = instant shedding. Columns: lowest stock; size while stock < 0.05 (n seeds); seeds with stock < 0.3; of those, society < 0.25 within 200; mean size; time over budget; major collapses")
    fired = {}
    for k in (1, 3):
        for dg in (0.2, 0.3):
            out(f"\nk={k}, d/g={dg}, kappa=1")
            base = m([x["rho_min"] for x in get(k, dg, None, 1.0)])
            for lag in LAGS:
                r = get(k, dg, lag, 1.0)
                sl = [x["size_low"] for x in r]; n_low = sum(1 for x in sl if x is not None)
                below = [x for x in r if x["t03"] is not None]; fell = sum(1 for x in below if x["fell"])
                out(f"   lag {str(lag):>4}: stock min {m([x['rho_min'] for x in r]):.3f}; size while stock<0.05 "
                    f"{('%.3f' % m(sl)) if n_low else '-'} ({n_low}); stock<0.3 in {len(below)}/10; fell {fell}/{len(below)}; "
                    f"size {m([x['size'] for x in r]):.2f}; over budget {m([x['over'] for x in r]):.2f}; majors {m([x['majors'] for x in r]):.1f}")
                if n_low and m(sl) > 0.1: fired.setdefault("a", []).append(f"k={k} d/g={dg} lag={lag}")
                if lag in (2, 20) and abs(m([x["rho_min"] for x in r]) - base) > 0.05: fired.setdefault("b", []).append(f"k={k} d/g={dg} lag={lag}")
                if dg == 0.3 and lag in (100, 500) and (len(below) < 5 or fell < len(below)/2): fired.setdefault("c", []).append(f"k={k} lag={lag}")
                if dg == 0.2 and any(x["rho_min"] < 0.5 for x in r): fired.setdefault("d", []).append(f"k={k} lag={lag}")
    out("\nConditions (fire if):")
    for c, txt in (("a", "size while stock < 0.05 above 0.1"), ("b", "lag 2 or 20 lowest stock differs from no lag by > 0.05"),
                   ("c", "d/g 0.3, lag >= 100: < half the seeds below 0.3, or < half of those collapse within 200"),
                   ("d", "d/g 0.2: any seed with stock below 0.5")):
        out(f"   ({c}) {txt}: {'FIRES: ' + '; '.join(fired[c]) if c in fired else 'holds'}")
    out("\nSensitivity check and old rule (d/g = 0.3; not part of the conditions):")
    for k in (1, 3):
        for lag in (100, 500):
            for kap in (0.0, 0.5, 1.0, 2.0):
                r = get(k, 0.3, lag, kap); sl = [x["size_low"] for x in r]; n_low = sum(1 for x in sl if x is not None)
                below = [x for x in r if x["t03"] is not None]; fell = sum(1 for x in below if x["fell"])
                out(f"   k={k} lag {lag:>3} kappa {kap}: stock min {m([x['rho_min'] for x in r]):.3f}; size while stock<0.05 "
                    f"{('%.3f' % m(sl)) if n_low else '-'} ({n_low}); stock<0.3 in {len(below)}/10; fell {fell}/{len(below)}; size {m([x['size'] for x in r]):.2f}")
    out(f"\n{'No condition fired.' if not fired else 'Fired: ' + ', '.join(sorted(fired))}")
    print("\n".join(L))
    print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


if __name__ == "__main__":
    main()
