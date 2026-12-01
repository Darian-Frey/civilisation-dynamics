import random, math
from math import factorial
random.seed(1)

# 1. Ratchet, exponential costs
lam, mu, E = 1.0, 1.0, 50.0
def t1():
    t = 0; M = 0
    while True:
        t += random.expovariate(lam); M += random.expovariate(1/mu)
        if M > E: return t
r = [t1() for _ in range(40000)]
print("T1 mean tau", sum(r)/len(r), "predicted", (E+mu)/(lam*mu), "bounds", E/(lam*mu), E/(lam*mu)+2/lam)

# 2. Growing budget: ruin probability, Ebar=0 and Ebar=5, g=2
g = 2.0
def ruin(E0, horizon=400):
    t = 0; M = 0
    while t < horizon:
        t += random.expovariate(lam); M += random.expovariate(1/mu)
        if M - g*t > E0: return 1
    return 0
for E0 in (0.0, 5.0):
    p = sum(ruin(E0) for _ in range(20000))/20000
    print("Cor ruin E0", E0, p, "exact exp-costs", (lam*mu/g)*math.exp(-(1/mu-lam/g)*E0), "bound", lam*mu/g)

# 3. Free retirement, deterministic costs, exact formula
def exact(lam, delta, K):
    nu = lam/delta; tot = 0
    for m in range(K):
        tot += sum(factorial(m)/factorial(j)*nu**(j-m) for j in range(m+1))
    return tot/lam
def simfree(lam, delta, K):
    t = 0; n = 0
    while n < K:
        rate = lam + delta*n
        t += random.expovariate(rate)
        if random.random() < lam/rate: n += 1
        else: n -= 1
    return t
for (l, d, K) in [(1, 0.1, 15), (1, 0.1, 18), (1, 0.1, 8)]:
    s = [simfree(l, d, K) for _ in range(4000)]
    nu = l/d; nbar = K - 0.5; rho = nu/nbar
    print("T2 K", K, "rho~", round(rho, 3), "sim", sum(s)/len(s), "exact", exact(l, d, K),
          "exp(nbar*h)/lam", math.exp(nbar*(rho-1-math.log(rho)))/l)

# 4. rho > 1 fluid time
l, d, Eb = 2000.0, 1.0, 1000.0
s = [simfree(l, d, int(Eb)+1) for _ in range(300)]
print("T2 rho=2 sim", sum(s)/len(s), "t*", math.log(2)/d)

# 5. cascade sizes in random recursive tree; 6. leaf fractions
def tree(n):
    par = [0]*n
    for i in range(1, n): par[i] = random.randrange(i)
    size = [1]*n
    for i in range(n-1, 0, -1): size[par[i]] += size[i]
    return size
n = 200000
sz = tree(n)
for s_ in (2, 5, 10, 50, 100):
    print("cascade P(S>=%d)" % s_, sum(1 for x in sz if x >= s_)/n, "pred", 1/s_)
for k in (1, 2, 3, 5):
    n = 100000; has = [False]*n
    for i in range(k, n):
        for p in random.sample(range(i), k): has[p] = True
    print("leaf fraction k", k, sum(1 for x in has if not x)/n, "pred", 1/(k+1))

# cascade with k=2 (fail if ANY parent fails): descendant-set sizes
def dag_cascade(n, k, samples=300):
    pars = [[] for _ in range(n)]
    for i in range(1, n):
        pars[i] = random.sample(range(i), min(k, i))
    out = []
    for _ in range(samples):
        j = random.randrange(n); dead = bytearray(n); dead[j] = 1; c = 1
        for i in range(j+1, n):
            for p in pars[i]:
                if dead[p]: dead[i] = 1; c += 1; break
        out.append(c)
    return out
for k in (1, 2, 3):
    n = 20000; o = dag_cascade(n, k)
    print("k", k, "n", n, "median cascade frac", sorted(o)[len(o)//2]/n,
          "P(frac>0.1)", sum(1 for x in o if x > 0.1*n)/len(o), "P(frac>0.5)", sum(1 for x in o if x > 0.5*n)/len(o))
