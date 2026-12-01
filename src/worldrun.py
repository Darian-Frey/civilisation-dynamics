import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, json, sys, csv
from scipy import stats
from world import run, weib_shape
k, r, a, q = 4, 0.0015, 0.002, 0.0014
# (a)+(b): long stationary run
L = 24; T = 120000.0; burn = 5000.0
ends, series, _ = run(L, k, r, q, a, T, 11, sample=10.0)
e = [x for x in ends if x[3] > burn]; t = np.maximum(np.array([x[0] for x in e]), 0.5); conq = np.array([x[1] == "conquest" for x in e]); size = np.array([x[2] for x in e]); when = np.array([x[3] for x in e])
ex = np.array([x[1] == "exhaustion" for x in e])
print(f"endings {len(t)}: mean {t.mean():.0f}, median {np.median(t):.0f}, CV {t.std()/t.mean():.2f}, share before quarter-mean {np.mean(t < .25*t.mean()):.3f}; conquest {conq.mean():.2f}, exhaustion {ex.mean():.3f}")
print(f"cause-specific Weibull shape: conquest {weib_shape(t, conq):.2f}, internal {weib_shape(t, ~conq):.2f}")
bands = [(0, 100), (100, 200), (200, 300), (300, 1e9)]
for nm, m in (("conquest", conq), ("internal", ~conq)):
    print("  ", nm, [round(1000*np.sum((t >= lo) & (t < hi) & m)/np.sum(np.clip(t - lo, 0, hi - lo)), 2) for lo, hi in bands])
# lifespans vs MOROS-321 (uncensored)
M = list(csv.DictReader(open(sys.argv[1], encoding="utf-8", errors="replace")))
def num(x):
    try: return float(x)
    except: return None
mor = np.array([num(rw["age"]) for rw in M if num(rw["formation"]) is not None and -2000 <= num(rw["formation"]) <= 1800 and num(rw["age"]) and rw["Source"].strip() != "Xu" and rw["censored"].strip().upper() != "TRUE"])
sub = np.random.default_rng(1).choice(t, 4000, replace=False)
ksr = stats.ks_2samp(sub, mor); print(f"simulated lifespans vs MOROS-321, no rescaling: KS {ksr.statistic:.3f}; MOROS mean {mor.mean():.0f}; quantiles sim/MOROS 10% {np.quantile(t,.1):.0f}/{np.quantile(mor,.1):.0f}, 50% {np.median(t):.0f}/{np.median(mor):.0f}, 90% {np.quantile(t,.9):.0f}/{np.quantile(mor,.9):.0f}; KS critical 5% for n=317: {1.36/np.sqrt(len(mor)):.3f}")
# world structure
ts = np.array([x[0] for x in series]); ns = np.array([x[1] for x in series]); big = np.array([x[2] for x in series]); m = ts > burn
print(f"states: mean {ns[m].mean():.0f} of {L*L} sites, range {ns[m].min()}-{ns[m].max()}; largest state's share: mean {big[m].mean():.2f}, max {big[m].max():.2f}; time largest > 25%: {np.mean(big[m] > .25):.3f}, > 50%: {np.mean(big[m] > .5):.3f}")
print("size at ending: mean", size.mean().round(1), "; share of endings that were single-site", np.mean(size == 1).round(2), "; lifespan by size 1 / 2-9 / 10+:", [round(float(t[s].mean())) for s in (size == 1, (size > 1) & (size < 10), size >= 10)], "counts", [int(s.sum()) for s in (size == 1, (size > 1) & (size < 10), size >= 10)])
# burstiness: conquests per century vs Poisson
cent = np.histogram(when[conq], bins=np.arange(burn, T, 100))[0]; print(f"conquests per century: mean {cent.mean():.1f}, variance/mean {cent.var()/cent.mean():.2f} (1 = no era effect); min {cent.min()}, max {cent.max()}")
alld = np.histogram(when, bins=np.arange(burn, T, 100))[0]
stc = np.array([ns[(ts >= b) & (ts < b+100)].mean() for b in np.arange(burn, T-100, 100)])
rate = 1000*np.histogram(when[conq], bins=np.arange(burn, T, 100))[0][:len(stc)]/(stc*100)
print(f"conquest risk per 1000 state-years by century: 5th pct {np.percentile(rate,5):.2f}, median {np.median(rate):.2f}, 95th pct {np.percentile(rate,95):.2f}")
json.dump({"t": ts[m][:3000].tolist(), "n": ns[m][:3000].tolist(), "big": big[m][:3000].tolist()}, open("worldseries.json", "w"))
# (c) Zhou-like cohort: 81 states founded together
years = [46, 146, 246, 275, 346, 396, 446, 496, 546, 570, 646, 746, 825]; data = [79, 78, 77, 76, 63, 47, 34, 30, 23, 17, 11, 7, 2]
for label, quiet in (("no overlord", 0.0), ("conquest suppressed until year 275", 275.0)):
    acc = np.zeros(len(years)); R = 300
    for sd in range(R):
        _, _, coh = run(9, k, r, q, a, 830.0, 100 + sd, cohort=True, quiet_until=quiet, sample=1.0)
        cd = dict((int(x), y) for x, y in coh); acc += np.array([cd[y] for y in years])
    acc /= R
    print(label, "survivors of 81:", [round(x, 1) for x in acc]); 
    i0 = years.index(275); print("   as share of those alive at year 275:", [round(x/acc[i0], 2) for x in acc[i0:]])
print("Zhou data survivors of 82:", data); print("   as share of those alive in 771 BCE:", [round(x/76, 2) for x in data[3:]])
