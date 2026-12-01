"""Statistical agreement of engine.py with the scripts it replaces (F-013; D-022).

For one representative setting of each family, runs the old script and the engine over seeds 1 to 10 and compares
the mean of each metric. Agreement: the difference of the means is no larger than the spread between seeds, the
larger of the two across-seed standard deviations (the rule used in F-012). The Welch z-score is printed as well.

Usage (from src/):  python3 engine_check.py [--seeds N] [--procs P] [--only NAME]
Progress is printed as runs finish; the table follows at the end and is written to ../results/engine_check.txt.
"""
import argparse, contextlib, io, math, os, re, statistics, sys, time
from multiprocessing import Pool
from engine import Config, simulate

E = math.e


def quiet(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as out: r = f(*a, **k)
    return r, out.getvalue()


def crisis_metrics(crises, T, burn, size=None):
    cr = [c for c in crises if c[0] > burn]; maj = [c for c in cr if c[1] >= 0.5]
    d = dict(rate=1000*len(maj)/(T - burn), crises=len(cr)/(T - burn))
    if size is not None: d["size"] = size
    return d


# ---- old scripts: each returns the metric dict for one seed
def old_cycles(k, s):
    import cycles
    (_, crises), _ = quiet(cycles.run, 300, k, 0.85, 6000.0, s)
    return crisis_metrics(crises, 6000.0, 500.0)


def old_cycles4(k, m, s):
    import cycles4
    _, text = quiet(cycles4.run, 300, k, m, 0.85, 10000.0, s)
    line = text.splitlines()[0]
    return dict(rate=1000*int(re.search(r"major (\d+)", line).group(1))/10000.0,
                crises=float(re.search(r"crises/time ([\d.]+)", line).group(1)))


def old_res(s):
    import res
    cr, se = res.run(3, 600, 1.3, 0.005, 0.0025, 6000.0, s); o = res.summarise(cr, se, 6000.0)
    return dict(rate=1000*o["majors"]/5500, crises=o["crises_per_time"], size=o["size"], rho=o["rho"])


def old_stores(s):
    import res3
    cr, se = res3.run(3, 600, 1.3, 0.05, 0.015, 8000.0, s, draw="const", wmax=5.0); o = res3.summarise(cr, se, 8000.0)
    return dict(rate=1000*o["majors"]/7500, crises=o["crises_per_time"], size=o["size"], rho=o["rho"])


def old_tech(s):
    import res3
    cr, se = res3.run(3, 600, 0.9, 0.05, 0.0, 8000.0, s, tau=0.05, b=5.0, static_rho=1.0, eps=0.5, tech_retire=True)
    o = res3.summarise(cr, se, 8000.0)
    return dict(rate=1000*o["majors"]/7500, crises=o["crises_per_time"], size=o["size"], tech=o["tech"])


def old_lag(s):
    import lag
    cr, se = lag.run(3, 600, 1.3, 0.05, 0.015, 8000.0, s, draw="const", sigma=0.05, sample=2.0); o = lag.summarise(cr, se, 8000.0)
    return dict(rate=1000*o["majors"]/7500, size=o["size"], rho=o["rho"])


def old_culture(s):
    import culture
    r = culture.run((3, 2, 600/(3*E), 480.0, 1.0, 0.05, 3.0, 0.5, 0.0, 8000.0, s))
    return dict(rate=r["rate"], crises=r["crises"], size=r["size"]/600, weak=r["weak"])


def old_soft(s):
    import culture_soft
    r = culture_soft.run((3, 3, 300/(3*E), 240.0, 1.0, 0.05, 3.0, 0.5, 0.2, 30000.0, s, 0.0))
    return dict(rate=r["rate"], crises=r["crises"], size=r["size"]/300, weak=r["weak"])


def old_pop(s):
    import pop
    cr, se = pop.run(3, 600, 1.2, 0.05, 0.10, 0.03, 0.0, 9000.0, s, shock=(200.0, 0.5))
    size = statistics.mean(x[3] for x in se if x[0] > 1000)
    return crisis_metrics(cr, 9000.0, 1000.0, size)


# ---- the same settings in the engine
def cfg_cycles(k):
    nat = k*E*300; return Config(k=k, natural=nat, budget=int(0.85*nat)/nat, T=6000.0)


SETTINGS = {
    "cycles k=2 (harsh, budget 0.85)": (lambda s: old_cycles(2, s), cfg_cycles(2), ("rate", "crises")),
    "cycles k=3 (harsh, budget 0.85)": (lambda s: old_cycles(3, s), cfg_cycles(3), ("rate", "crises")),
    "cycles4 k=3 m=2 (standalone founders)": (lambda s: old_cycles4(3, 2, s),
        Config(k=3, m=2, natural=3*E*300, budget=int(0.85*3*E*300)/(3*E*300), T=10000.0, burn=0.0), ("rate", "crises")),
    "cycles4 k=3 m=3 (soft rule)": (lambda s: old_cycles4(3, 3, s),
        Config(k=3, m=3, natural=3*E*300, budget=int(0.85*3*E*300)/(3*E*300), T=10000.0, burn=0.0), ("rate", "crises")),
    "res depletion k=3 d/g=0.5": (old_res, Config(k=3, budget=1.3, resource=dict(g=0.005, d=0.0025, draw="prop"),
        rho_floor=1e-6, T=6000.0, sample=20.0), ("rate", "crises", "size", "rho")),
    "res3 stores 5, unsustainable": (old_stores, Config(k=3, budget=1.3, resource=dict(g=0.05, d=0.015, draw="const"),
        stores=5.0, T=8000.0, sample=20.0), ("rate", "crises", "size", "rho")),
    "res3 technology eps=0.5 b=5": (old_tech, Config(k=3, budget=0.9, tau=0.05, b=5.0, eps=0.5, T=8000.0, sample=20.0),
        ("rate", "crises", "size", "tech")),
    "lag sigma=0.05": (old_lag, Config(k=3, budget=1.3, resource=dict(g=0.05, d=0.015, draw="const"), lag=0.05,
        T=8000.0, sample=2.0), ("rate", "size", "rho")),
    "culture two-of-three, baseline": (old_culture, Config(k=3, m=2, budget=0.8, tau=0.05, b=3.0, eps=0.5, T=8000.0),
        ("rate", "crises", "size", "weak")),
    "culture_soft repair 0.2": (old_soft, Config(k=3, m=3, natural=300.0, budget=0.8, tau=0.05, b=3.0, eps=0.5, repair=0.2,
        T=30000.0), ("rate", "crises", "size", "weak")),
    "pop harvest 50%": (old_pop, Config(k=3, budget=1.2, population=dict(r=0.05, g=0.10, d=0.03), harvest=(200.0, 0.5),
        T=9000.0, burn=1000.0, sample=2.0), ("rate", "crises", "size")),
}


def new_metrics(cfg, s):
    r = simulate(cfg, s).summary()
    return dict(rate=r["rate"], crises=r["crises_per_time"], size=r["size"], rho=r["rho"], tech=r["tech"], weak=r["weak"])


def job(a):
    name, which, s = a
    old, cfg, _ = SETTINGS[name]
    t0 = time.time()
    return name, which, s, (old(s) if which == "old" else new_metrics(cfg, s)), time.time() - t0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--seeds", type=int, default=10); ap.add_argument("--procs", type=int, default=15)
    ap.add_argument("--only"); ap.add_argument("--out", default="engine_check.txt", help="results file name (written unless --only is given without --out)")
    a = ap.parse_args()
    names = [n for n in SETTINGS if not a.only or a.only in n]
    jobs = [(n, w, s) for n in names for w in ("old", "new") for s in range(1, a.seeds + 1)]
    jobs.sort(key=lambda j: "cycles4" not in j[0] and "soft" not in j[0])     # long jobs first
    res = {}; start = time.time(); width = 30
    with Pool(a.procs) as pool:
        for i, (n, w, s, m, dt) in enumerate(pool.imap_unordered(job, jobs), 1):
            res.setdefault((n, w), []).append(m)
            el = time.time() - start; eta = el/i*(len(jobs) - i)
            bar = "#"*int(width*i/len(jobs)) + "-"*(width - int(width*i/len(jobs)))
            print(f"[{bar}] {i}/{len(jobs)}  {el/60:4.1f} min elapsed, about {eta/60:4.1f} min left  ({n}, {w}, seed {s}, {dt:.0f} s)", flush=True, file=sys.stderr)
    lines = [f"engine.py against the old scripts, seeds 1-{a.seeds}: mean (sd); agreement if |difference| <= spread (larger sd)"]
    ok_all = True
    for n in names:
        lines.append(f"\n{n}")
        for k in SETTINGS[n][2]:
            o = [x[k] for x in res[(n, "old")]]; e = [x[k] for x in res[(n, "new")]]
            mo, me = statistics.mean(o), statistics.mean(e); so, se = statistics.stdev(o), statistics.stdev(e)
            spread = max(so, se); z = (me - mo)/math.sqrt((so**2 + se**2)/len(o)) if so or se else 0.0
            ok = abs(me - mo) <= spread or (spread == 0 and me == mo); ok_all &= ok
            lines.append(f"   {k:7s} old {mo:9.4f} ({so:.4f})   engine {me:9.4f} ({se:.4f})   diff {me - mo:+.4f}  z {z:+.2f}  {'agrees' if ok else 'DIFFERS'}")
    lines.append(f"\n{'All metrics agree.' if ok_all else 'Some metrics differ.'}")
    print("\n".join(lines)); print(f"({(time.time() - start)/60:.1f} minutes)", file=sys.stderr)
    if not a.only or a.out != "engine_check.txt":
        open(os.path.join(os.environ.get("RESULTS_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")), a.out), "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
