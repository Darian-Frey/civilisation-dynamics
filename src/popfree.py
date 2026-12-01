"""Floor-free integration of the population equations (Definition 19; C-020, BUG-004; IMP-002).

  dp/dt = r p (1 - p/rho),   drho/dt = g rho (1 - rho) - d p

pop.py applies floors to p, rho and capacity, which pin the collapsed state (BUG-004). Here the two equations are
integrated as they stand, with a tight-tolerance adaptive solver and no floors. The draw d*p does not vanish as rho
does, so beyond the stability line rho reaches zero in finite time while p is still positive; the equations are
undefined after that (p/rho), and logistic regrowth from zero gives zero, so the loss is permanent. The script
reports the peak population as a multiple of the sustainable level 1 - d/g and whether rho reaches zero.

Usage (from src/):  python3 popfree.py [p0]      (initial population; default 0.01, rho starts at 1)
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

ROWS = [(0.05, 0.03), (0.05, 0.06), (0.02, 0.065), (0.02, 0.08), (0.01, 0.09)]   # (r, d), as in the write-up


def run(p0=0.01, g=0.10, T=5000.0):
    print(f"g = {g}, start p = {p0}, rho = 1, no floors, up to t = {T:.0f}")
    print(f"{'r':>5s} {'d':>6s} {'stable (Prop. 7)':>17s} {'peak / (1 - d/g)':>17s}   outcome")
    for r, d in ROWS:
        f = lambda t, y: [r*y[0]*(1 - y[0]/y[1]), g*y[1]*(1 - y[1]) - d*y[0]]
        gone = lambda t, y: y[1] - 1e-12; gone.terminal = True; gone.direction = -1
        s = solve_ivp(f, (0, T), [p0, 1.0], method="LSODA", events=gone, rtol=1e-10, atol=1e-14, dense_output=True)
        peq = 1 - d/g; stable = d < g and 2*d < r + g
        peak = s.y[0].max()/peq
        if s.t_events[0].size:
            out = f"resource exhausted at t = {s.t_events[0][0]:.0f}, population then {s.y[0][-1]/peq:.2f} of sustainable"
        else:
            tail = s.y[:, s.t > T - 500]
            out = f"settles: last 500 time units p in [{tail[0].min()/peq:.3f}, {tail[0].max()/peq:.3f}] of sustainable, rho min {tail[1].min():.3f}"
        print(f"{r:5.2f} {d:6.3f} {str(stable):>17s} {peak:17.2f}   {out}")


if __name__ == "__main__":
    run(float(sys.argv[1]) if len(sys.argv) > 1 else 0.01)
