# Numerical evidence for Section 6.4 of the note (NOT a proof).
# LP relaxation of a convex polygon as a measure on edge directions (1-degree grid).
# Edges of length a: u = r*n of them, directions in [-delta, delta] mod pi (delta attained).
# Other edges: total length >= (a+1)(n-u), any direction.
# Constraints (all divided by n): polygon closes; width in every direction <= D;
# width in the normal directions of the two extreme a-edge directions +-delta <= t*D,
# t = sqrt(1-1/a^2) (Lemma 6.7, up to O(1) deleted points). Output: min D/n.
# Usage: python3 lp_dir.py      (needs NumPy and SciPy)
import numpy as np
from scipy.optimize import linprog
G = 180
th = np.arange(2 * G) * np.pi / G          # edge directions mod 2*pi, step 1 degree

def solve(a, r, delta):
    t = np.sqrt(1 - 1 / a**2)
    deg = np.degrees(th)
    S = [i for i in range(2 * G) if abs(((deg[i] + 90) % 180) - 90) <= delta + 1e-9]
    na, nL = len(S), 2 * G
    nv = na + nL + 1                         # a-edge counts, long-edge lengths, D
    A_ub, b_ub = [], []
    def width_row(v, coef):
        row = np.zeros(nv)
        row[:na] = 0.5 * a * np.abs(np.cos(th[S] - v))
        row[na:na + nL] = 0.5 * np.abs(np.cos(th - v))
        row[-1] = -coef
        return row
    for v in th[:G]:
        A_ub.append(width_row(v, 1)); b_ub.append(0)
    for s in (-delta, delta):
        A_ub.append(width_row(np.radians(s) + np.pi / 2, t)); b_ub.append(0)
    row = np.zeros(nv); row[na:na + nL] = -1
    A_ub.append(row); b_ub.append(-(a + 1) * (1 - r))
    A_eq, b_eq = [], []
    for f in (np.cos, np.sin):
        row = np.zeros(nv); row[:na] = a * f(th[S]); row[na:na + nL] = f(th)
        A_eq.append(row); b_eq.append(0)
    row = np.zeros(nv); row[:na] = 1; A_eq.append(row); b_eq.append(r)
    c = np.zeros(nv); c[-1] = 1
    res = linprog(c, A_ub=np.array(A_ub), b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq,
                  bounds=[(0, None)] * nv, method='highs')
    return res.fun

A = [1.02, 1.05, 1.10, 1.15, 1.20, 1.30, 1.414, 1.70, 1.95]
R = [0.72, 0.8, 0.9, 1.0]
print('min over u/n in', R, '; rows delta (deg), columns a =', A)
for delta in [0, 5, 10, 20, 35, 50]:
    print(f'{delta:3d}', ' '.join(f'{min(solve(a, r, delta) for r in R):.3f}' for a in A))
