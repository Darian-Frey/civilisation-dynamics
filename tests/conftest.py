"""Shared set-up for the test suite (F-014). See TESTING.md."""
import ast, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
DATA = os.path.join(ROOT, "data")
RESULTS = os.path.join(ROOT, "results")
sys.path.insert(0, SRC)


def _has_call(node):
    return any(isinstance(n, ast.Call) for n in ast.walk(node))


def load_functions(script):
    """Load a script that runs its work at import, keeping only imports, function definitions and constant
    assignments, so its functions can be called without running it. The script itself is not changed."""
    src = open(os.path.join(SRC, script)).read()
    tree = ast.parse(src)
    keep = []
    for n in tree.body:
        if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)): keep.append(n)
        elif isinstance(n, ast.Assign) and not _has_call(n.value): keep.append(n)
    tree.body = keep
    ns = {"__name__": script[:-3]}
    exec(compile(tree, script, "exec"), ns)
    return ns


def have_data():
    return all(os.path.exists(os.path.join(DATA, f)) for f in ("pnas.2218834120.sd01.csv", "pnas.2218834120.sd02.csv"))
