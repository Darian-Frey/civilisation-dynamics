"""Risk by recorded cause for the 321 MOROS states (C-014; IMP-002).

Each state's Proximate_Cause is sorted by keyword into external or internal. A state matching both lists,
neither, or with no cause recorded is unclassified. For each cause, a Weibull is fitted to the age at ending with
endings from that cause as events and every other state censored at its age; the 95% interval on the shape is
from the profile likelihood. Risk by age is cause-specific endings per 1,000 state-years.

The keyword lists used for the write-up's numbers were not saved. CORE below is a reconstruction from the
write-up's description ("conquest, invasion, annexation and similar"; "civil war, revolt, coup, succession,
fragmentation and similar"); BROAD adds "collapse" and "decline" to the internal list.

Usage (from src/):  python3 causes.py
"""
import numpy as np
from scipy.optimize import minimize, minimize_scalar, brentq
import histdata as hd

EXTERNAL = ["conquest", "conquer", "invasion", "invade", "annex", "absorb", "incorporat", "defeat", "sack",
            "captur", "taken by", "fell to", "occupied", "destroyed by"]
INTERNAL = ["civil war", "revolt", "coup", "succession", "fragment", "rebel", "usurp", "dynastic", "disintegrat",
            "internal", "split", "partition", "revolution", "warlord", "overthrow", "assassin", "murder",
            "independen", "dissol"]
LISTS = {"core": (EXTERNAL, INTERNAL), "broad": (EXTERNAL, INTERNAL + ["collapse", "decline"])}


def weibull_shape(t, ev):
    def nll(p):
        k, s = np.exp(p); return -(np.sum(np.log(k/s) + (k - 1)*np.log(t[ev]/s)) - np.sum((t/s)**k))
    r = minimize(nll, [0.3, np.log(400)], method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-10, "maxiter": 5000})
    k0, L0 = np.exp(r.x[0]), r.fun
    prof = lambda k: minimize_scalar(lambda ls: nll([np.log(k), ls]), bounds=(0, 15), method="bounded").fun - L0 - 1.920729
    return k0, brentq(prof, 0.2, k0), brentq(prof, k0, 5.0)


def run():
    rs = hd.moros_rows("321"); t, cens = hd.arrays(rs)
    txt = [r["Proximate_Cause"].strip().lower() for r in rs]
    print(f"MOROS 321: {len(t)} states, {sum(1 for x in txt if not x)} with no cause recorded, {cens.sum()} still in existence")
    for name, (E, I) in LISTS.items():
        e = np.array([any(k in x for k in E) for x in txt]); i = np.array([any(k in x for k in I) for x in txt])
        ext, intl = e & ~i & ~cens, i & ~e & ~cens
        print(f"\nKeyword list '{name}': external {ext.sum()}, internal {intl.sum()}, unclassified {len(t) - ext.sum() - intl.sum()}")
        print(f"   {'Cause':9s} {'0-100':>6s} {'100-200':>8s} {'200-300':>8s} {'over 300':>9s}   Weibull shape (95% interval)")
        for nm, ev in (("External", ext), ("Internal", intl)):
            rates = []
            for a, b in ((0, 100), (100, 200), (200, 300), (300, 1e9)):
                expo = np.sum(np.clip(t - a, 0, b - a)); rates.append(1000*np.sum(ev & (t >= a) & (t < b))/expo)
            k, lo, hi = weibull_shape(t, ev)
            print(f"   {nm:9s} " + " ".join(f"{x:7.2f}" for x in rates) + f"     {k:.2f} ({lo:.2f}-{hi:.2f})")


if __name__ == "__main__":
    run()
