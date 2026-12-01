import json, sys
from cycles import run
k = int(sys.argv[1]); g, c = run(300, k, 0.85, 30000, 13); json.dump(g, open(f"gaps_harsh_k{k}.json","w"))
