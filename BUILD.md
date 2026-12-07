# Build

There is nothing to compile. This file says what is needed to run the scripts and reproduce the reported numbers.

## Supported platforms

Any system with Python 3.10 or later. The runs reported were made on Linux with Python 3.13. Nothing is platform-specific.

## Dependencies

| Package | Needed by | Version used |
|---|---|---|
| Python standard library only | every script not listed below | 3.12 (original runs 3.13) |
| numpy | `world.py`, `worldfit.py`, `worldrun.py`, `rawfit.py`, `fitref.py`, `culture.py fact`, `histdata.py` and the scripts that import it | 2.5.5 |
| scipy | `rawfit.py`, `worldrun.py`, `fitref.py`, `histdata.py` and the scripts that import it, `popfree.py` | 1.18.1 |

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Versions are pinned in `requirements.txt` from the 2026-12-01 reruns. The versions behind the original runs were not recorded. `.venv/` is ignored by git.

## Data

The historical data are the supplementary files of Scheffer, van Nes, Kemp, Kohler, Lenton and Xu (2023), "The vulnerability of aging states: A survival analysis across premodern societies", *PNAS* 120(48), e2218834120:

- `pnas.2218834120.sd01.csv` — Seshat polities (428 rows)
- `pnas.2218834120.sd02.csv` — MOROS states (731 rows)

They are **not included** in this repository because their redistribution terms have not been checked. Put them in a `data/` directory, which is ignored by git. The PNAS site blocks scripted downloads; Europe PMC serves the same files:

```bash
curl -L -o supp.zip https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10691336/supplementaryFiles
unzip -j supp.zip pnas.2218834120.sd01.csv pnas.2218834120.sd02.csv -d data
```

The scripts built on `histdata.py` find `data/` themselves; `rawfit.py` and `worldrun.py` take the paths as arguments.

## Run commands

Run from `src/`. Times are rough, on one laptop core.

```bash
# Checks of the theorems (seconds to a minute)
python3 checks.py
python3 lockin.py

# Core and natural size:  core.py NU T      (minutes at NU = 2000)
python3 core.py 2000 1000

# Shock test:  shock.py K NU
python3 shock.py 2 300

# Cycles under the harsh rule:  cycles.py K NU T
python3 cycles.py 3 300 30000

# Failure rule m with standalone founders:  cycles4.py K M T
python3 cycles4.py 2 2 20000

# Historical fits
python3 rawfit.py ../data/pnas.2218834120.sd02.csv ../data/pnas.2218834120.sd01.csv

# World model (worldfit.py takes about 25 seconds)
python3 worldfit.py
python3 worldrun.py ../data/pnas.2218834120.sd02.csv

# Resources, stores, technology, lag
python3 res.py
python3 res2.py store
python3 res3.py tech
python3 lag.py

# Culture:  culture.py MODE BUDGET ;  culture_soft.py M BUDGET T
python3 culture.py one 0.8
python3 culture_soft.py 3 0.8 8000

# Population:  pop.py A | B | C
python3 pop.py A

# Historical analyses and checks (IMP-002), with the venv's Python
../.venv/bin/python lifespans.py
../.venv/bin/python eras.py
../.venv/bin/python causes.py
../.venv/bin/python prop5.py
../.venv/bin/python subsets.py
../.venv/bin/python popfree.py
python3 lemma1.py
```

The arguments shown are examples of the form each script takes. The verified command for each file in `results/` is in the results table of ARCHITECTURE.md.

To rerun every stored result and compare it with the file in `results/` (about 25 minutes on 16 cores):

```bash
.venv/bin/python reproduce.py          # --list for the manifest, --only TEXT for a subset
```

## Faster runs with PyPy

New runs of pure-Python code (the engine and the scripts that use only the standard library) may use PyPy, which is several times faster (D-025):

```bash
~/miniconda3/bin/conda create -n pypy -c conda-forge pypy      # once
~/miniconda3/envs/pypy/bin/pypy3 src/lagfix2.py --c032         # for example
```

- Stored results and `reproduce.py` stay on the project's CPython (`.venv`): PyPy iterates sets in a different order, so the same seed follows a different, statistically equivalent, path.
- A new results file records its interpreter (`engine.interpreter()`).
- New code must run on Python 3.9 (PyPy 7.3.15) as well as 3.12.
- Scripts using numpy or scipy stay on CPython.

## Tests

```bash
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest          # about 8 seconds, on all cores (pytest-xdist)
```

See [TESTING.md](TESTING.md) for what is covered and the multi-seed reruns.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'world'` or `'cycles'`.** Run from inside `src/`, or add `src/` to `PYTHONPATH`. `worldrun.py` adds its own directory to the path; `worldfit.py`, `life.py` and `harshgaps.py` do not.
- **A script exits with `IndexError` on `sys.argv`.** It needs positional arguments; see the table in ARCHITECTURE.md.
- **Output files appear in the current directory.** Scripts that write JSON write it where they are run, not into `results/`.
- **Long silence.** Most scripts print only at the end of each run.
