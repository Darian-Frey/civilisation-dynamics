"""C-031: lagged shedding while the deficit can be paid from the resource, instant shedding once it cannot (BUG-003).

Runs the engine with lag = 1/sigma, deficit = 1 and pay_floor = 0.05 over seeds 11-20 (fresh: C-030 used 1-10) and
tests the falsification conditions of C-031 as written before the run. Progress goes to stderr; the report to
stdout and, with --out, to a file.

Usage (from src/):  ../.venv/bin/python lagfix2.py [--procs P] [--out ../results/lagfix2.txt]
                    ../.venv/bin/python lagfix2.py --c032 --out ../results/c032.txt      (C-032, seeds 21-30)
"""
import argparse, json, os, statistics, sys, time
from multiprocessing import Pool
from engine import Config, simulate

SEEDS = list(range(11, 21)); LAGS = [None, 2, 20, 100, 500]; BURN = 500.0; N0 = 600.0


def config(k, dg, lag, eps=0.0, budget=1.3):
    return Config(k=k, natural=N0, budget=budget, resource=dict(g=0.05, d=dg*0.05, draw="const"),
                  lag=(1.0/lag if lag else None), deficit=1.0, pay_floor=0.05, eps=eps, T=8000.0, burn=BURN, sample=2.0)


def job(a):
    k, dg, lag, seed = a
    r = simulate(config(k, dg, lag), seed)
    s = r.series                                         # (t, N, budget, stock, population, technologies, store)
    post = [x for x in s if x[0] > BURN]
    bad = [x for x in s if x[3] < 0.05 and x[1] > 0.1*N0]
    breach = sum(1 for p, q in zip(s[:-1], s[1:]) if p[3] < 0.05 and q[3] < 0.05 and p[1] > 0.1*N0 and q[1] > 0.1*N0)
    cycles, armed = 0, True                              # a cycle: the stock falls below 0.05 after being above 0.5
    for x in s:
        if armed and x[3] < 0.05: cycles += 1; armed = False
        elif not armed and x[3] > 0.5: armed = True
    return a, dict(rho_min=min(x[3] for x in post), breach=breach, single=len(bad), cycles=cycles,
                   below005=any(x[3] < 0.05 for x in s), below03=any(x[3] < 0.3 for x in post),
                   size=statistics.mean(x[1]/N0 for x in post), majors=r.summary()["majors"])


def job32(a):
    k, lag, seed = a
    s = simulate(config(k, 0.3, lag), seed).series
    first = next((i for i, x in enumerate(s) if x[3] < 0.05), None)
    return a, dict(below005=first is not None, recovered=first is not None and any(x[3] > 0.5 for x in s[first:]),
                   late_size=statistics.mean(x[1]/N0 for x in s if x[0] > 6000), below03=any(x[3] < 0.3 for x in s if x[0] > BURN),
                   rho_min=min(x[3] for x in s if x[0] > BURN))


def c032(a):
    """C-032 on seeds 21-30: overshoot and trap for k = 1, resistance for k = 3 (d/g = 0.3)."""
    seeds = list(range(21, 31)); jobs = [(k, lag, s) for k in (1, 3) for lag in (20, 100, 500) for s in seeds]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job32, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 15 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    L = []; out = L.append; fired = []
    out("C-032. d/g = 0.3, deficit = 1, pay_floor = 0.05. Seeds 21-30.")
    for k in (1, 3):
        for lag in (20, 100, 500):
            r = [res[(k, lag, s)] for s in seeds]
            n05 = sum(x["below005"] for x in r); rec = sum(x["recovered"] for x in r); n3 = sum(x["below03"] for x in r)
            late = [x["late_size"] for x in r]
            out(f"k={k} lag {lag:>3}: stock below 0.05 in {n05}/10; of those, stock back above 0.5 in {rec}; size over t > 6000 "
                f"mean {statistics.mean(late):.3f} (max {max(late):.3f}); stock below 0.3 in {n3}/10; lowest stock {statistics.mean(x['rho_min'] for x in r):.3f}")
            if k == 1:
                if n05 < 9: fired.append(f"(a) lag {lag}")
                if any(x["below005"] and (x["recovered"] or x["late_size"] >= 0.2) for x in r): fired.append(f"(b) lag {lag}")
            elif lag in (20, 100) and n3 > 1: fired.append(f"(c) lag {lag}")
    out("\nConditions: (a) k=1: fewer than 9/10 seeds below 0.05; (b) a k=1 seed below 0.05 later above 0.5 or averaging >= 0.2 over t > 6000; (c) k=3, lag 20 or 100: more than 1 seed below 0.3")
    out("Fired: " + "; ".join(fired) if fired else "No condition fired.")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


def job34(a):
    k, lag, seed = a
    s = simulate(config(k, 0.3, lag, eps=1.0), seed).series
    return a, dict(below005=any(x[3] < 0.05 for x in s), rho_min=min(x[3] for x in s if x[0] > BURN),
                   late_size=statistics.mean(x[1]/N0 for x in s if x[0] > 6000))


def c034(a):
    """C-034 on seeds 31-40: C-032's setting with arrivals proportional to the budget (eps = 1)."""
    seeds = list(range(31, 41)); lags = [None, 20, 100, 500]
    jobs = [(k, lag, s) for k in (1, 3) for lag in lags for s in seeds]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job34, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 20 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    L = []; out = L.append; fired = []
    out("C-034. C-032's setting with arrivals proportional to the budget (eps = 1). Seeds 31-40.")
    for k in (1, 3):
        base = statistics.mean(res[(k, None, s)]["late_size"] for s in seeds)
        for lag in lags:
            r = [res[(k, lag, s)] for s in seeds]
            n05 = sum(x["below005"] for x in r); mins = [x["rho_min"] for x in r]; late = statistics.mean(x["late_size"] for x in r)
            out(f"k={k} lag {str(lag):>4}: stock below 0.05 in {n05}/10; lowest stock mean {statistics.mean(mins):.3f} (min {min(mins):.3f}); "
                f"size over t > 6000 {late:.3f} (no lag {base:.3f})")
            if k == 1 and lag and n05: fired.append(f"(a) lag {lag}")
            if min(mins) < 0.5: fired.append(f"(b) k={k} lag {lag}")
            if abs(late - base) > 0.05: fired.append(f"(c) k={k} lag {lag}")
    out("\nConditions: (a) k=1 with a lag: any seed below 0.05; (b) any seed with stock below 0.5 after burn-in; (c) size over t > 6000 differs from no lag by > 0.05")
    out("Fired: " + "; ".join(fired) if fired else "No condition fired.")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


def job35(a):
    k, lag, seed = a
    r = simulate(config(k, 0.3, lag, eps=1.0, budget=0.85), seed); s = r.series; post = [x for x in s if x[0] > BURN]
    return a, dict(below005=any(x[3] < 0.05 for x in s), rho_min=min(x[3] for x in post),
                   late_stock=statistics.mean(x[3] for x in s if x[0] > 6000), over=statistics.mean(1.0 if x[1] > x[2] else 0.0 for x in post),
                   crises=len(r.crises))


def c035(a):
    """C-035 on seeds 41-50: arrivals tied to the budget (eps = 1), pristine budget 0.85 of the natural size."""
    seeds = list(range(41, 51)); lags = [None, 20, 100, 500]
    jobs = [(k, lag, s) for k in (1, 3) for lag in lags for s in seeds]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job35, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 20 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    L = []; out = L.append; fired = []
    out("C-035. Arrivals tied to the budget (eps = 1), pristine budget 0.85 natural size. Seeds 41-50.")
    for k in (1, 3):
        base = statistics.mean(res[(k, None, s)]["late_stock"] for s in seeds)
        for lag in lags:
            r = [res[(k, lag, s)] for s in seeds]
            n05 = sum(x["below005"] for x in r); mins = [x["rho_min"] for x in r]; late = statistics.mean(x["late_stock"] for x in r)
            out(f"k={k} lag {str(lag):>4}: stock below 0.05 in {n05}/10; lowest stock mean {statistics.mean(mins):.3f} (min {min(mins):.3f}); "
                f"stock over t > 6000 {late:.3f} (no lag {base:.3f}); over budget {statistics.mean(x['over'] for x in r):.2f}; crises {statistics.mean(x['crises'] for x in r):.0f}")
            if n05: fired.append(f"(a) k={k} lag {lag}")
            if min(mins) < 0.5: fired.append(f"(b) k={k} lag {lag}")
            if k == 1 and lag == 500 and not (base - late > 0.03): fired.append("(c)")
    out("\nConditions: (a) any seed below 0.05; (b) any seed below 0.5 after burn-in; (c) k=1 lag 500: late stock not lower than no lag by > 0.03")
    out("Fired: " + "; ".join(fired) if fired else "No condition fired.")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--procs", type=int, default=15); ap.add_argument("--out"); ap.add_argument("--c032", action="store_true"); ap.add_argument("--c034", action="store_true"); ap.add_argument("--c035", action="store_true")
    a = ap.parse_args()
    if a.c032:
        c032(a); return
    if a.c034:
        c034(a); return
    if a.c035:
        c035(a); return
    jobs = [(k, dg, lag, s) for k in (1, 3) for dg in (0.2, 0.3) for lag in LAGS for s in SEEDS]
    res = {}; start = time.time(); n = len(jobs)
    with Pool(a.procs) as pool:
        for i, (key, v) in enumerate(pool.imap_unordered(job, jobs), 1):
            res[key] = v; el = time.time() - start
            if i % 20 == 0 or i == n:
                bar = "#"*int(30*i/n) + "-"*(30 - int(30*i/n))
                print(f"[{bar}] {i}/{n}  {el/60:.1f} min elapsed, about {el/i*(n - i)/60:.1f} min left", file=sys.stderr, flush=True)
    get = lambda k, dg, lag: [res[(k, dg, lag, s)] for s in SEEDS]
    mean = lambda v: statistics.mean(v)
    L = []; out = L.append; fired = {}
    out("C-031. Lag with the deficit paid from the resource; instant shedding once the stock is below 0.05. Seeds 11-20.")
    out("Columns: mean lowest stock; seeds with stock < 0.05; cycles per seed; seeds with stock < 0.3; breaches of (a); mean size; major collapses")
    for k in (1, 3):
        for dg in (0.2, 0.3):
            out(f"\nk={k}, d/g={dg}")
            base = mean([x["rho_min"] for x in get(k, dg, None)])
            for lag in LAGS:
                r = get(k, dg, lag)
                n05 = sum(x["below005"] for x in r); n3 = sum(x["below03"] for x in r)
                cyc = [x["cycles"] for x in r]; br = sum(x["breach"] for x in r)
                out(f"   lag {str(lag):>4}: stock min {mean([x['rho_min'] for x in r]):.3f}; below 0.05 in {n05}/10; cycles {cyc}; "
                    f"below 0.3 in {n3}/10; breaches {br}; size {mean([x['size'] for x in r]):.2f}; majors {mean([x['majors'] for x in r]):.1f}")
                if br: fired.setdefault("a", []).append(f"k={k} d/g={dg} lag={lag}")
                if lag == 2 and abs(mean([x["rho_min"] for x in r]) - base) > 0.05: fired.setdefault("b", []).append(f"k={k} d/g={dg}")
                if k == 1 and dg == 0.3 and lag in (20, 100, 500):
                    if n05 < 5 or sum(1 for x in r if x["below005"] and x["cycles"] >= 3) < n05/2:
                        fired.setdefault("c", []).append(f"lag={lag}")
                if k == 3 and dg == 0.3 and lag in (20, 100) and n3 > 2: fired.setdefault("d", []).append(f"lag={lag}")
                if dg == 0.2 and any(x["rho_min"] < 0.5 for x in r): fired.setdefault("e", []).append(f"k={k} lag={lag}")
    out("\nConditions (fire if):")
    for c, txt in (("a", "two consecutive samples with stock < 0.05 and size > 0.1"), ("b", "lag 2 lowest stock differs from no lag by > 0.05"),
                   ("c", "k=1, d/g 0.3, lag >= 20: < half the seeds below 0.05, or < half of those with 3+ cycles"),
                   ("d", "k=3, d/g 0.3, lag 20 or 100: more than 2 seeds with stock < 0.3"), ("e", "d/g 0.2: any seed with stock < 0.5")):
        out(f"   ({c}) {txt}: {'FIRES: ' + '; '.join(fired[c]) if c in fired else 'holds'}")
    out(f"\n{'No condition fired.' if not fired else 'Fired: ' + ', '.join(sorted(fired))}")
    print("\n".join(L)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if a.out:
        open(a.out, "w").write("\n".join(L) + "\n")
        json.dump({"|".join(map(str, k)): v for k, v in res.items()}, open(os.path.splitext(a.out)[0] + ".json", "w"), indent=1)


if __name__ == "__main__":
    main()
