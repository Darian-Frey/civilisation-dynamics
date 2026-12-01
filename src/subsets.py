"""Search for the study's subsets of 324 MOROS states and 291 Seshat polities (D-006, AV-003, RM-D1; IMP-002).

Counts the cases selected by candidate rules, then refits the study's saturating-risk curve, hazard c t/(h + t),
on the subsets used (321 and 287). The study reports c = 0.0065, h = 67.3 (MOROS) and c = 0.0165, h = 161.4 (Seshat).
No rule tried here gives 324 or 291; the inline search of 2026-11-30 was not saved, so this is a reconstruction.

Usage (from src/):  python3 subsets.py
"""
import histdata as hd

n = hd.num


def ok(r, field="formation"):
    return n(r[field]) is not None and n(r["age"]) is not None and n(r["age"]) > 0 and -2000 <= n(r[field]) <= 1800


MOROS_RULES = {
    "formed 2000 BCE to 1800 CE (all sources)": lambda r: ok(r),
    "  the same, leaving out source Xu (used: 321)": lambda r: ok(r) and r["Source"].strip() != "Xu",
    "  the same, by the low formation date": lambda r: ok(r, "State_Formation_low") and r["Source"].strip() != "Xu",
    "  the same, by the high formation date": lambda r: ok(r, "State_Formation_high") and r["Source"].strip() != "Xu",
    "  the same, also ended by 1800 CE": lambda r: ok(r) and r["Source"].strip() != "Xu" and (n(r["collapse"]) or 0) <= 1800,
}
SESHAT_RULES = {
    "formed 2000 BCE to 1800 CE (all)": lambda r: ok(r),
    "  the same, not quasi-polities (used: 287)": lambda r: ok(r) and r["quasi_polity"].strip().upper() != "TRUE",
    "  the same, window open at both ends": lambda r: ok(r) and -2000 < n(r["formation"]) < 1800 and r["quasi_polity"].strip().upper() != "TRUE",
    "  the same, by collapse date": lambda r: ok(r, "collapse") and r["quasi_polity"].strip().upper() != "TRUE",
    "  the same, also ended by 1800 CE": lambda r: ok(r) and r["quasi_polity"].strip().upper() != "TRUE" and n(r["collapse"]) <= 1800,
}


def run():
    for name, path, rules, target in (("MOROS", hd.MOROS_FILE, MOROS_RULES, 324), ("Seshat", hd.SESHAT_FILE, SESHAT_RULES, 291)):
        rs = hd.rows(path)
        print(f"{name}: {len(rs)} rows; study reports {target}")
        for lab, rule in rules.items():
            print(f"   {lab:50s} {sum(1 for r in rs if rule(r))}")
    print("\nStudy's saturating-risk curve refitted on the subsets used:")
    for name, rs, pub in (("MOROS 321", hd.moros_rows("321"), (0.0065, 67.3)), ("Seshat 287", hd.seshat_rows(), (0.0165, 161.4))):
        t, c = hd.arrays(rs); m = t.mean()
        p, _ = hd.fit(hd.m_monod, [1.5/m, 60], t, c)
        print(f"   {name}: c = {p[0]:.4f}, h = {p[1]:.1f}   (published c = {pub[0]}, h = {pub[1]})")


if __name__ == "__main__":
    run()
