"""Check for Theorem 1, n = 7: the classes that survive `exact_enum.py solve 7 4 583/125 16`
are exactly the 9 classes of 7-point subsets of Piepmeyer's configuration T9.
Run after run_all.sh (reads ex_7k4_583-125_16/solve.pkl)."""
import pickle, itertools, numpy as np
R = pickle.load(open('ex_7k4_583-125_16/solve.pkl', 'rb'))
rem = {code for code, v in R.items() if v[0] != 'excluded'}
# T9: concentric equilateral triangles, circumradii 1, 1+sqrt3, 2+sqrt3, pointing down, down, up
s3 = np.sqrt(3); P = []
for rad, ori in ((1, -1), (1 + s3, -1), (2 + s3, 1)):
    for k in range(3):
        t = ori * np.pi / 2 + 2 * np.pi * k / 3
        P.append((rad * np.cos(t), rad * np.sin(t)))
P = np.array(P)
E = list(itertools.combinations(range(7), 2)); EI = {e: i for i, e in enumerate(E)}
perms = np.array(list(itertools.permutations(range(7))))
PM = np.array([[EI[tuple(sorted((p[u], p[v])))] for (u, v) in E] for p in perms])
W = 4 ** np.arange(21, dtype=np.int64)[::-1]
codes = set(); dsets = set()
for sub in itertools.combinations(range(9), 7):
    Q = P[list(sub)]
    d = np.array([np.hypot(*(Q[u] - Q[v])) for u, v in E]); d = d / d.max()
    u = sorted(set(np.round(d, 9))); dsets.add(tuple(u))
    vec = np.array([u.index(x) for x in np.round(d, 9)])
    pv = np.empty_like(PM); pv[np.arange(len(perms))[:, None], PM] = vec[None, :]
    codes.add(int((pv * W).sum(1).min()))
print('distance sets of the 7-subsets of T9 (largest = 1):', dsets)
print(f'T9 7-subset classes: {len(codes)}, surviving classes: {len(rem)}, identical: {codes == rem}')
