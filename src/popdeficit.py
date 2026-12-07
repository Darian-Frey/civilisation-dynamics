"""C-036: a lagged deficit in the population model (arm B of the arrivals test).

Population without floors (Definition 19, C-033), budget h = 0.85 of the natural size, lagged shedding with the
deficit costed as the people needed to fund it, instant shedding below a stock of 0.05. Seeds 51-60. Tests the
falsification conditions of C-036 as written before the run (for k = 1; k = 3 reported).

Usage (from src/):  ../.venv/bin/python popdeficit.py [--procs P] [--out ../results/popdeficit.txt]
"""
import argparse, json, os, statistics, sys, time
from multiprocessing import Pool
from engine import Config, simulate, interpreter

SEEDS = list(range(51, 61)); LAGS = [None, 20, 100, 500]; N0 = 600.0; G = 0.10; H = 0.85
REGIMES = {"steady": (0.05, 0.03), "damped": (0.05, 0.06), "tipping": (0.05, 0.065)}


def job(a):
    name, k, lag, seed = a
    r, d = REGIMES[name]
    cfg = Config(k=k, natural=N0, budget=H, population=dict(r=r, g=G, d=d, floors=False), lag=(1.0/lag if lag else None),
                 deficit=1.0, pay_floor=0.05, T=9000.0, burn=1000.0, sample=2.0)
    s = simulate(cfg, seed).series; late = [x for x in s if x[0] > 6000]; last = s[-1]
    return a, dict(late_stock=statistics.mean(x[3] for x in late), late_p=statistics.mean(x[4] for x in late),
                   end_stock=last[3], end_p=last[4], end_N=last[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--procs", type=int, default=15); ap.add_argument("--out")
    a = ap.parse_args()
    jobs = [(n, k, lag, s) for n in REGIMES for k in (1, 3) for lag in LAGS for s in SEEDS]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 24 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    L = []; out = L.append; fired = []
    out(f"C-036. Population model, lagged deficit, h = {H}, pay_floor 0.05 ({interpreter()}). Seeds 51-60.")
    for name, (r, d) in REGIMES.items():
        dprime = d*(1 + (1 - H)/H); pred = 1 - dprime/G
        out(f"\n{name} (r = {r}, d = {d}; d' = {dprime:.4f}, 1 - d'/g = {pred:.3f}; no-lag equilibrium {1 - d/G:.3f})")
        for k in (1, 3):
            base = statistics.mean(res[(name, k, None, s)]["late_stock"] for s in SEEDS)
            for lag in LAGS:
                rr = [res[(name, k, lag, s)] for s in SEEDS]
                ls = statistics.mean(x["late_stock"] for x in rr)
                zero = sum(1 for x in rr if x["end_stock"] == 0 and x["end_p"] == 0 and x["end_N"] == 0)
                trapped = sum(1 for x in rr if 0 < x["late_stock"] < 0.1 and x["late_p"] > 0)
                out(f"   k={k} lag {str(lag):>4}: stock over t > 6000 {ls:.3f} (range {min(x['late_stock'] for x in rr):.3f}-{max(x['late_stock'] for x in rr):.3f}); "
                    f"population {statistics.mean(x['late_p'] for x in rr):.3f}; ended at zero {zero}/10; trapped {trapped}/10")
                if k != 1: continue
                if trapped: fired.append(f"(a) {name} lag {lag}")
                if name in ("steady", "damped") and lag == 500 and (not ls < base or abs(ls - pred) > 0.05): fired.append(f"(b) {name}")
                if name == "tipping" and lag is None and any(x["end_stock"] == 0 for x in rr): fired.append("(c) no lag")
                if name == "tipping" and lag == 500 and zero < 8: fired.append("(c) lag 500")
    out("\nConditions (k = 1): (a) any seed trapped (stock over t > 6000 in (0, 0.1) with population > 0); (b) steady/damped lag 500: not below no lag, or > 0.05 from 1 - d'/g; (c) tipping: any no-lag seed ends at zero, or < 8/10 at lag 500 end at zero")
    out("Fired: " + "; ".join(fired) if fired else "No condition fired.")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


if __name__ == "__main__":
    main()
