"""Exact (SymPy) checks of the closed forms in the note."""
import itertools, sympy as sp
s2, s3 = sp.sqrt(2), sp.sqrt(3)
x = sp.symbols('x')
T = (1 + s2) * sp.sqrt(2 + s3)
print('minimal polynomial of (1+sqrt2)sqrt(2+sqrt3):', sp.minimal_polynomial(T, x), '=', sp.N(T, 15))
r = sp.sqrt(2 + s3)
print('2cos15 = sqrt(2+sqrt3):', sp.simplify(2 * sp.cos(sp.pi / 12) - r) == 0, ' D(4) = r/(r-1) =', sp.N(r / (r - 1), 15))
print('D(5) = phi^2 =', sp.N(((1 + sp.sqrt(5)) / 2) ** 2, 15), ' D(6) = 2+sqrt2 =', sp.N(2 + s2, 15))

def dist2(P):
    return {sp.radsimp(sp.expand((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)) for p, q in itertools.combinations(P, 2)}
a = (1 + s3) / 3
A = [(0, 1 + 1 / s3), ((1 + s3) / 2, -(1 + 1 / s3) / 2), (-(1 + s3) / 2, -(1 + 1 / s3) / 2),
     (0, 2 + 4 / s3), (2 + s3, -(1 + 2 / s3)), (-(2 + s3), -(1 + 2 / s3))]
B = [(a, (1 + s3) / 2), (a, -(1 + s3) / 2), ((11 + 5 * s3) / 6, 0),
     (-a / 2, 2 + s3), (-a / 2, -(2 + s3)), (-(13 + 7 * s3) / 6, 0)]
target = {sp.expand((1 + s3) ** 2), sp.expand((s2 * s3 + 2 * s2) ** 2), sp.expand((4 + 2 * s3) ** 2)}
for name, Pt in (('n=6 first ', A), ('n=6 second', B)):
    d = dist2(Pt)
    print(name, 'squared distances:', sorted(d, key=float), ' = {(1+sqrt3)^2, (sqrt6+2sqrt2)^2, (4+2sqrt3)^2}:',
          all(any(sp.simplify(u - t) == 0 for t in target) for u in d) and len(d) == 3)
# n = 5, k = 2, second class: squared distances 1/3 and 1
E = list(itertools.combinations(range(5), 2))
lab = [1, 0, 0, 1, 0, 0, 1, 0, 0, 0]          # label of each pair (1 = largest distance)
D2 = sp.zeros(5)
for k, (u, w) in enumerate(E): D2[u, w] = D2[w, u] = [sp.Rational(1, 3), 1][lab[k]]
J = sp.eye(5) - sp.ones(5) / 5
print('n=5 non-planar class, Gram eigenvalues:', (-J * D2 * J / 2).eigenvals())
