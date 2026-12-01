import numpy as np
from scipy.optimize import minimize
# Reference: published saturating-risk fits (Scheffer et al. 2023, Fig. 4): MOROS c=0.0065,h=67.3 (n=324); Seshat c=0.0165,h=161.4 (n=291).
# Functional form assumed (SI not retrieved): hazard = c*t/(h+t)  [alt: c*(1-exp(-t/h))]
t = np.linspace(0.01, 6000, 600000); dt = t[1]-t[0]
def ref(c, h, form):
    if form == "monod": H = c*(t - h*np.log1p(t/h)); lam = c*t/(h+t)
    else: H = c*(t - h*(1-np.exp(-t/h))); lam = c*(1-np.exp(-t/h))
    S = np.exp(-H); f = lam*S
    return f/ (f.sum()*dt), S, lam
def stats(f):
    m = (t*f).sum()*dt; v = ((t-m)**2*f).sum()*dt; F = np.cumsum(f)*dt
    q = lambda p: t[np.searchsorted(F, p)]
    return m, np.sqrt(v)/m, q(.1), q(.5), q(.9)
def ell(logg, f): return (f*logg).sum()*dt      # expected log-likelihood per state
def fit(name, logg_fn, x0, f, n):
    r = minimize(lambda x: -ell(logg_fn(x), f), x0, method="Nelder-Mead", options={"xatol":1e-7,"fatol":1e-10,"maxiter":4000})
    return name, r.x, -r.fun
def lg_exp(x): r = abs(x[0]); return np.log(r) - r*t
def lg_shift(x):
    d, r = abs(x[0]), abs(x[1]); out = np.where(t >= d, np.log(r) - r*(t-d), -50.0); return out   # zero risk before age d, constant after
def lg_genexp(x):
    k, r = abs(x[0]), abs(x[1]); e = -np.expm1(-r*t); return np.log(k*r) - r*t + (k-1)*np.log(e)   # max of k exponentials, k real
def lg_k(kk):
    return lambda x: lg_genexp([kk, x[0]])
for nm, c, h, n in (("MOROS", 0.0065, 67.3, 324), ("Seshat", 0.0165, 161.4, 291)):
    for form in ("monod", "expsat"):
        f, S, lam = ref(c, h, form)
        m, cv, q1, q5, q9 = stats(f)
        self_ll = ell(np.log(np.maximum(f, 1e-300)), f)
        print(f"{nm} [{form}]: mean {m:.0f} yr, CV {cv:.2f}, 10% {q1:.0f}, median {q5:.0f}, 90% {q9:.0f}; hazard at 50/100/200/400 yr: " + ", ".join(f"{lam[np.searchsorted(t,a)]*1000:.2f}" for a in (50,100,200,400)) + " per 1000 yr")
        for name, fn, x0 in (("constant risk", lg_exp, [1/m]), ("safe youth then constant (harsh rule)", lg_shift, [q1*0.5, 1/m]),
                             ("last of k foundations (soft rule), k free", lg_genexp, [2.0, c]), ("soft rule k=2", lg_k(2), [c]), ("soft rule k=3", lg_k(3), [c])):
            name, x, l = fit(name, fn, x0, f, n)
            print(f"    {name}: params {np.round(np.abs(x),5)}; expected log-lik shortfall over {n} states: {n*(self_ll-l):.1f}")
