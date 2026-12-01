"""Chinese states in MOROS by era, and the Western Zhou founding cohort (C-013; IMP-002).

The 147 states credited to the source "Xu". For each era [start, end):
  alive at the start  formed at or before the start and ending after it
  endings             ending in [start, end)
  rate                endings per 1,000 state-years lived inside the era
The founding cohort is the states formed between 1100 and 1000 BCE; survivors at a date are those ending after it.
These definitions reproduce the write-up's table exactly; the write-up omits the Qin-Han row.

Usage (from src/):  python3 eras.py
"""
import histdata as hd

ERAS = [("Western Zhou", -1046, -771), ("Spring and Autumn", -771, -476), ("Warring States", -476, -221),
        ("Qin-Han", -221, 220), ("Disunion", 220, 589), ("Sui to Five Dynasties", 589, 960)]


def year(y): return f"{-y} BCE" if y < 0 else f"{y} CE"


def run():
    F = [(hd.num(r["formation"]), hd.num(r["collapse"])) for r in hd.moros_rows("xu")]
    print(f"Chinese states in MOROS (source Xu): {len(F)}")
    print(f"{'Era':24s} {'Years':22s} {'Alive at start':>14s} {'Endings':>8s} {'Per 1,000 state-years':>22s}")
    for nm, s, e in ERAS:
        alive = sum(1 for f, c in F if f <= s and c > s)
        end = sum(1 for f, c in F if s <= c < e)
        expo = sum(max(0.0, min(c, e) - max(f, s)) for f, c in F)
        print(f"{nm:24s} {year(s) + ' to ' + year(e):22s} {alive:14d} {end:8d} {1000*end/expo:22.2f}")
    coh = [x for x in F if -1100 <= x[0] <= -1000]
    print(f"\nFounding cohort (formed 1100 to 1000 BCE): {len(coh)} states")
    for y in (-771, -476, -221):
        print(f"   alive after {year(y)}: {sum(1 for f, c in coh if c > y)}")


if __name__ == "__main__":
    run()
