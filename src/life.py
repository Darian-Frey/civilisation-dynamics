import sys, math
from cycles import run
k = int(sys.argv[1]); c = float(sys.argv[2]); T = float(sys.argv[3])
gaps, crises = run(300, k, c, T, 9)
g = sorted(gaps); n = len(g); m = sum(g)/n
print(f"k={k} c={c}: n={n} mean={m:.0f}; quantiles/mean: 10%={g[int(.1*n)]/m:.2f} 25%={g[int(.25*n)]/m:.2f} 50%={g[n//2]/m:.2f} 90%={g[int(.9*n)]/m:.2f}  (memoryless: 0.11 0.29 0.69 2.30)")
# hazard by age: chance of a major collapse in the next 0.25*mean, given survival to age a
for a in (0, .25, .5, 1.0, 1.5):
    at = [x for x in g if x >= a*m]; d = sum(1 for x in at if x < (a+.25)*m)
    print(f"   age {a:.2f}x mean: at risk {len(at)}, collapse within next quarter-mean: {d/max(1,len(at)):.2f}")
# crisis severity by age since last major collapse
last = 0.0; young = []; oldc = []
for t, x in crises:
    (young if t - last < 0.5*m else oldc).append(x)
    if x >= .5: last = t
f = lambda v: (len(v), round(sum(1 for x in v if x >= .5)/max(1,len(v)), 3), round(sum(v)/max(1,len(v)), 3))
print("   crises when young (<0.5 mean age): count, share major, mean loss", f(young), " when old:", f(oldc))
