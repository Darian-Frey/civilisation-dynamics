"""RM-D1: can the study's subsets (324 MOROS states, 291 Seshat polities) be rebuilt from the published files? (D-027)

The study's supplementary appendix gives fingerprints of its subsets: the mean, standard deviation and skewness of
log10 lifespan and the exponential mean (total lifespan over completed lifespans). This script compares our
subsets (321 and 287) with them, tries every combination of selection columns, and searches every way of adding
the missing cases. On 2026-12-07 nothing matched (see results/subsets_fp.txt).

Targets (SI Appendix, Fig. S4.1 and Figs. S1, S9):
  MOROS  n = 324, log10 mean 2.253, sd 0.393, skewness -0.9846, exponential mean 247.3
  Seshat n = 291, log10 mean 2.137, sd 0.294, skewness -0.677,  exponential mean 168.4

Usage (from src/, data in ../data):  ../.venv/bin/python subsets_fp.py
"""
import itertools, math, statistics as st
import numpy as np
from scipy.stats import skew
import histdata as hd

n = hd.num
MT = dict(n=324, mean=2.253, sd=0.393, skew=-0.9846, exp=247.3)
ST = dict(n=291, mean=2.137, sd=0.294, skew=-0.677, exp=168.4)


def fp(t, cens):
    lg = [math.log10(x) for x in t]; ev = sum(1 for c in cens if not c)
    return dict(n=len(t), mean=st.mean(lg), sd=st.stdev(lg), skew=float(skew(lg)), exp=sum(t)/ev)


def show(label, f):
    return f"{label:44s} n {f['n']:4d}  log mean {f['mean']:.4f}  sd {f['sd']:.4f}  skew {f['skew']:+.4f}  exp mean {f['exp']:.1f}"


def add_search(base_t, base_c, pool_t, pool_c, K, T):
    """Every way of adding K rows from the pool; count matches on log mean, sd (3 decimals) and exponential mean (1)."""
    L = np.log10(base_t); S1, S2 = L.sum(), (L**2).sum(); SUM = base_t.sum(); EV = (~base_c).sum()
    pl = np.log10(pool_t); N = T["n"]
    idx = np.array(list(itertools.combinations(range(len(pool_t)), K)))
    l = pl[idx]; m = (S1 + l.sum(1))/N; sd = np.sqrt((S2 + (l**2).sum(1) - N*m*m)/(N - 1))
    e = (SUM + pool_t[idx].sum(1))/(EV + (~pool_c[idx]).sum(1))
    ok = (np.round(m, 3) == T["mean"]) & (np.round(sd, 3) == T["sd"]) & (np.round(e, 1) == T["exp"])
    return int(ok.sum()), len(idx)


def run():
    M = hd.rows(hd.MOROS_FILE); S = hd.rows(hd.SESHAT_FILE)
    print(show("MOROS target (study)", MT))
    t, c = hd.arrays(hd.moros_rows("321")); print(show("MOROS ours (window, source Xu left out)", fp(t, c)))
    print(show("Seshat target (study)", ST))
    t, c = hd.arrays(hd.seshat_rows()); print(show("Seshat ours (window, quasi-polities left out)", fp(t, c)))

    xu = [r for r in M if r["Source"].strip() == "Xu"]
    print(f"\nMOROS entries from source Xu: {len(xu)}, political types {sorted(set(r['Political_Type'] for r in xu))}")

    print("\nMOROS, every choice of formation column, lifespan column, exclusion and window bounds (closest 5 by n and mean):")
    rows = []
    for ff in ("formation", "State_Formation_low", "State_Formation_high", "Adulthood_Date"):
        for how in ("age", "Approx_age", "collapse-formation"):
            for excl in ("Xu", "none"):
                for closed in (True, False):
                    t, c = [], []
                    for r in M:
                        f = n(r[ff])
                        a = n(r["age"]) if how == "age" else n(r["Approx_age"]) if how == "Approx_age" else (
                            None if n(r["collapse"]) is None or n(r["formation"]) is None else n(r["collapse"]) - n(r["formation"]))
                        if f is None or a is None or a <= 0: continue
                        if not ((-2000 <= f <= 1800) if closed else (-2000 < f < 1800)): continue
                        if excl == "Xu" and r["Source"].strip() == "Xu": continue
                        t.append(a); c.append(r["censored"].strip().upper() == "TRUE")
                    if len(t) > 1:
                        rows.append((f"{ff} / {how} / excl {excl} / {'closed' if closed else 'open'}", fp(t, c)))
    for lab, f in sorted(rows, key=lambda x: abs(x[1]["n"] - 324) + 50*abs(x[1]["mean"] - MT["mean"]))[:5]:
        print("   " + show(lab, f))

    base = hd.moros_rows("321")
    pool = [r for r in M if r["Source"].strip() != "Xu" and r not in base and n(r["age"]) and n(r["age"]) > 0]
    bt, bc = hd.arrays(base)
    hits, tot = add_search(bt, bc, np.array([n(r["age"]) for r in pool]),
                           np.array([r["censored"].strip().upper() == "TRUE" for r in pool]), 3, MT)
    print(f"\nMOROS: adding 3 of the {len(pool)} other non-Xu rows to our 321: {tot} combinations, {hits} match")
    xpool = [r for r in M if r["Source"].strip() == "Xu" and n(r["age"]) and n(r["age"]) > 0]
    hits, tot = add_search(bt, bc, np.array([n(r["age"]) for r in xpool]), np.zeros(len(xpool), bool), 3, MT)
    print(f"MOROS: adding 3 of the {len(xpool)} Xu rows to our 321: {tot} combinations, {hits} match")

    sb = hd.seshat_rows()
    spool = [r for r in S if r not in sb and n(r["age"]) and n(r["age"]) > 0 and n(r["formation"]) is not None
             and -2600 <= n(r["formation"]) <= 1900]
    st_, sc = hd.arrays(sb)
    hits, tot = add_search(st_, sc, np.array([n(r["age"]) for r in spool]), np.zeros(len(spool), bool), 4, ST)
    print(f"Seshat: adding 4 of {len(spool)} quasi-polities and near-window rows to our 287: {tot} combinations, {hits} match")
    print("\nConclusion: no rule or addition tried rebuilds either subset from the published files (D-027).")


if __name__ == "__main__":
    run()
