"""Rerun every stored result and compare it with the file in results/ (F-011).

Each manifest entry is a command run from a fresh temporary directory, with the outputs it produces: standard
output saved as a text file, and any files the script writes. Every output is compared with the stored file in
results/, byte for byte, ignoring only lines added by the shell's `time` and blank lines. Nothing in the repository
is written unless --update is given.

Usage (from the repository root, with the project's Python environment):
  .venv/bin/python reproduce.py                 # everything except the long jobs (about 25 minutes on 16 cores)
  .venv/bin/python reproduce.py --all           # include the long jobs (worldfit.py)
  .venv/bin/python reproduce.py --only hist_    # entries whose outputs contain the text
  .venv/bin/python reproduce.py --list          # print the manifest
  .venv/bin/python reproduce.py --update FILE   # copy a regenerated output over the stored one (after a reviewed change)

Exit status: 0 if every output matches, 1 otherwise.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
RESULTS = os.path.join(ROOT, "results")
MOROS = os.path.join(ROOT, "data", "pnas.2218834120.sd02.csv")

# (command after the script name, stdout file or None, [files written by the script], flags)
# flags: "multi" = uses many processes itself, run alone; "long" = only with --all; "data" = needs the PNAS files
M = []
def add(script, args, stdout=None, files=(), flags=()):
    M.append(dict(script=script, args=args, stdout=stdout, files=list(files), flags=set(flags)))

for k in (1, 2, 3):
    add("cycles.py", f"{k} 300 6000", f"c{k}.txt")
    add("life.py", f"{k} 0.85 40000", f"l{k}.txt")
    add("shock.py", f"{k} 1000", f"s{k}.txt")
for k, m in ((2, 1), (2, 2), (3, 1), (3, 2), (3, 3)):
    add("cycles2.py", f"{k} {m} 8000", f"f{k}{m}.txt")
for k, m in ((2, 2), (3, 3)):
    add("cycles3.py", f"{k} {m} 40000 0.85", f"g{k}{m}.txt")
for k, m in ((2, 2), (3, 2), (3, 3)):
    add("cycles4.py", f"{k} {m} 20000 0.85", f"h{k}{m}.txt")
add("cycles4.py", "3 2 20000 1.0", "h32b.txt")
add("cycles5.py", "2 2 150000 0.85 100", "j22.txt", ["gaps_k2_m2_nu100.json"])
add("cycles5.py", "3 2 30000 0.85", "j32.txt", ["gaps_k3_m2_nu300.json"])
add("cycles5.py", "3 3 200000 0.85 100", "j33.txt", ["gaps_k3_m3_nu100.json"])
add("harshgaps.py", "3", "jh3.txt", ["gaps_harsh_k3.json"])
add("res2.py", "store", "e2.txt"); add("res2.py", "tech", "e3.txt")
add("res3.py", "store", "e2b.txt"); add("res3.py", "tech", "e3b.txt")
add("culture.py", "one 0.8", "cu1.txt"); add("culture.py", "fact 0.8", "cu2.txt")
add("culture_soft.py", "3 0.8 30000", "culture_soft.txt")
add("checks.py", "", "checks.txt")
add("core.py", "2000 1000", "core.txt")
for k in (1, 2, 3):
    add("core3.py", f"{k}", f"core3_{k}.txt")
add("core2.py", "1000 1200", "core2.txt"); add("core2.py", "1000 1200 over", "core2_over.txt")
add("lockin.py", "", "lockin.txt")
add("res.py", "", "res.txt")
add("lag.py", "", "lag.txt")
for w in "ABC":
    add("pop.py", w, f"pop_{w}.txt")
add("worldrun.py", MOROS, "worldrun.txt", ["worldseries.json"], ["data"])
add("worldfit.py", "", None, ["worldfit.json"], ["long", "multi"])
add("subsets_fp.py", "", "subsets_fp.txt", flags=["data"])
for s in ("lifespans", "eras", "causes", "prop5", "subsets", "popfree"):
    add(f"{s}.py", "", f"hist_{s}.txt", flags=["data"] if s != "popfree" else [])
add("lemma1.py", "", "lemma1.txt", flags=["multi"])
add("engine_check.py", "", None, ["engine_check.txt"], ["multi"])
add("lagfix.py", "--out lagfix.txt", None, ["lagfix.txt", "lagfix.json"], ["multi"])
add("lagfix2.py", "--out lagfix2.txt", None, ["lagfix2.txt", "lagfix2.json"], ["multi"])
add("lagfix2.py", "--c032 --out c032.txt", None, ["c032.txt", "c032.json"], ["multi"])
add("popfix.py", "--out popfix.txt", None, ["popfix.txt", "popfix.json"], ["multi"])
add("lagfix2.py", "--c034 --out c034.txt", None, ["c034.txt", "c034.json"], ["multi"])
add("lagfix2.py", "--c035 --out c035.txt", None, ["c035.txt", "c035.json"], ["multi"])
add("popdeficit.py", "--out popdeficit.txt", None, ["popdeficit.txt", "popdeficit.json"], ["multi"])
add("engine_check.py", "--only lag --seeds 30 --out engine_check_lag30.txt", None, ["engine_check_lag30.txt"], ["multi"])
add("irrev_res.py", "--procs 8 --out irrev_res.json", "irrev_res.txt", ["irrev_res.json"], ["multi"])
add("irrev_tech.py", "--procs 8 --out irrev_tech.json", "irrev_tech.txt", ["irrev_tech.json"], ["multi"])
add("irrev_tech.py", "--c027 --procs 12 --out irrev_c027.json", "irrev_c027.txt", ["irrev_c027.json"], ["multi"])
for sec in ("cycles", "structure", "harvest", "tech", "deplete", "shock", "culture", "core", "world", "c029"):
    add("multiseed.py", sec, None, [f"multiseed_{sec}.txt", f"multiseed_{sec}.json"], ["multi"] + (["data"] if sec == "world" else []))

NOT_REPRODUCIBLE = {"ser.txt": "written by an unrecorded direct call of cycles.run(..., series=...)",
                    "ser1.json": "as ser.txt", "ser3.json": "as ser.txt"}

TIME_LINE = re.compile(r"^(real|user|sys)\s+\d+m[\d.]+s$")


def norm(path):
    lines = open(path, "rb").read().decode("utf-8", "replace").splitlines()
    return [l.rstrip() for l in lines if l.strip() and not TIME_LINE.match(l.strip())]


def outputs(e): return ([e["stdout"]] if e["stdout"] else []) + e["files"]


def run_entry(e, keep):
    tmp = tempfile.mkdtemp(prefix="reproduce-")
    env = dict(os.environ, RESULTS_OUT=tmp)
    cmd = [sys.executable, os.path.join(SRC, e["script"])] + e["args"].split()
    t0 = time.time()
    with open(os.path.join(tmp, "__stdout__"), "w") as out, open(os.path.join(tmp, "__stderr__"), "w") as err:
        p = subprocess.run(cmd, cwd=tmp, stdout=out, stderr=err, env=env)
    res = []
    for name in outputs(e):
        got = os.path.join(tmp, "__stdout__" if name == e["stdout"] else name)
        ref = os.path.join(RESULTS, name)
        if p.returncode != 0: status = f"error (exit {p.returncode})"
        elif not os.path.exists(got): status = "not produced"
        elif not os.path.exists(ref): status = "no stored file"
        elif name.endswith(".json"): status = "match" if open(got, "rb").read() == open(ref, "rb").read() else "DIFFERS"
        else: status = "match" if norm(got) == norm(ref) else "DIFFERS"
        if keep: shutil.copy(got, os.path.join(keep, name)) if os.path.exists(got) else None
        res.append((name, status))
    shutil.rmtree(tmp, ignore_errors=True)
    return e, res, time.time() - t0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--all", action="store_true", help="include long jobs")
    ap.add_argument("--only", help="run entries whose outputs contain this text")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1), help="single-process jobs run at once")
    ap.add_argument("--keep", help="directory to keep the regenerated outputs in")
    ap.add_argument("--update", metavar="FILE", help="regenerate FILE and copy it over the stored one")
    a = ap.parse_args()
    sel = [e for e in M if (a.all or "long" not in e["flags"]) and (not a.only or any(a.only in o for o in outputs(e)))]
    if a.update:
        sel = [e for e in M if a.update in outputs(e)]
        if not sel: sys.exit(f"{a.update} is not in the manifest")
        keep = tempfile.mkdtemp(); run_entry(sel[0], keep)
        shutil.copy(os.path.join(keep, a.update), os.path.join(RESULTS, a.update)); print(f"updated results/{a.update}"); return
    if a.list:
        for e in M:
            print(f"{', '.join(outputs(e)):55s} {e['script']} {e['args'].replace(ROOT + '/', '')}" + (f"  [{', '.join(sorted(e['flags']))}]" if e["flags"] else ""))
        for f, why in NOT_REPRODUCIBLE.items(): print(f"{f:55s} not reproducible: {why}")
        return
    if not os.path.exists(MOROS):
        skipped = [e for e in sel if "data" in e["flags"]]; sel = [e for e in sel if "data" not in e["flags"]]
        for e in skipped: print(f"skipped (no data/): {', '.join(outputs(e))}")
    if a.keep: os.makedirs(a.keep, exist_ok=True)
    single = [e for e in sel if "multi" not in e["flags"]]; multi = [e for e in sel if "multi" in e["flags"]]
    results = []; start = time.time()
    def report(r):
        e, res, dt = r; results.append(r)
        for name, st in res: print(f"{st:14s} {name:32s} {e['script']} {e['args'].replace(ROOT + '/', '')}  ({dt:.0f} s)", flush=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        for r in ex.map(lambda e: run_entry(e, a.keep), single): report(r)
    for e in multi: report(run_entry(e, a.keep))
    bad = [(n, s) for _, res, _ in results for n, s in res if s != "match"]
    total = sum(len(res) for _, res, _ in results)
    print(f"\n{total - len(bad)} of {total} outputs match ({(time.time() - start)/60:.0f} minutes)")
    for f, why in NOT_REPRODUCIBLE.items(): print(f"not checked: {f} ({why})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
