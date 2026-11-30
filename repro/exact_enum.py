"""Erdős #100: D(n) for small n by exhaustive labelled enumeration, in EXACT integer arithmetic.

Setting: n points, k distinct distances; normalize the largest to 1, the others
l_1 < ... < l_{k-1} < 1.  D = 1 / min(l_1, l_2-l_1, ..., 1-l_{k-1}), so D <= DMAX
<=> every gap >= e := 1/DMAX.  DMAX is a rational given as "p/q".
Each pair gets a label 0..k-1 (label k-1 = the largest distance); pair (0,1) has label k-1.

Pruning (all exact; boxes have rational endpoints in LENGTH space, the polynomials are in
the squared lengths, every variable is positive, so each monomial's range over a box is
exactly [value at lower corner, value at upper corner]):
  - triangle:   2(xy+yz+zx) - x^2 - y^2 - z^2 >= 0 must be possible,
  - 4 points:   Cayley-Menger determinant = 0 must be possible,
  - gaps:       l_{i+1} - l_i >= e etc. must be possible.
Modes:
  masks N K DMAX NSUB          build the exact box masks           -> ex_<tag>/masks.pkl
  jobs  N K DMAX NSUB j0 j1    DFS for prefix jobs j0..j1-1          -> ex_<tag>/jobNNNNN.pkl
  count N K DMAX NSUB          number of prefix jobs
  solve N K DMAX NSUB          iso classes, exact box refinement, Groebner basis on the rest
Environment: PDEPTH (default 8) = depth of the prefix jobs. It changes the number of jobs, so
use the same value for count, jobs and solve (run_all.sh uses PDEPTH=10 for n=7, k=3 and k=4).
"""
import sys, os, itertools, pickle, time
from fractions import Fraction as Fr
from math import lcm
import numpy as np, sympy as sp

mode, N, K, DMAX, NSUB = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Fr(sys.argv[4]), int(sys.argv[5])
NV = K - 1
e = 1 / DMAX
tag = f"{N}k{K}_{DMAX.numerator}-{DMAX.denominator}_{NSUB}"
DIR = f"ex_{tag}"; os.makedirs(DIR, exist_ok=True)
PDEPTH = int(os.environ.get('PDEPTH', '8'))
ed4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

# ---------- polynomials ----------
xs = sp.symbols('x0:6'); M = sp.zeros(5, 5)
for i in range(1, 5): M[0, i] = M[i, 0] = 1
for k_, (i, j) in enumerate(ed4): M[i + 1, j + 1] = M[j + 1, i + 1] = xs[k_]
CM4 = [(m, int(c)) for m, c in sp.Poly(sp.expand(M.det()), *xs).terms()]
y = sp.symbols('y0:3')
TRI = [(m, int(c)) for m, c in sp.Poly(2*(y[0]*y[1]+y[1]*y[2]+y[2]*y[0]) - y[0]**2 - y[1]**2 - y[2]**2, *y).terms()]

def subst(terms, labs):
    acc = {}
    for mon, c in terms:
        ex = [0] * NV
        for var, p in enumerate(mon):
            if p and labs[var] < NV: ex[labs[var]] += p
        acc[tuple(ex)] = acc.get(tuple(ex), 0) + c
    return [(ex, c) for ex, c in acc.items() if c != 0]

# ---------- exact interval test on a batch of boxes ----------
# boxes: integer numerator arrays P0[v], P1[v] (object dtype) over common denominator Q
def interval_sign(terms, P0, P1, Q, degmax):
    """returns (lo, hi) of Q^(2*degmax) * poly over each box, exact Python ints"""
    nb = len(P0[0])
    lo = np.zeros(nb, dtype=object); hi = np.zeros(nb, dtype=object)
    for ex, c in terms:
        deg = sum(ex)
        mlo = np.full(nb, Q ** (2 * (degmax - deg)), dtype=object); mhi = mlo.copy()
        for v in range(NV):
            if ex[v]:
                mlo = mlo * P0[v] ** (2 * ex[v]); mhi = mhi * P1[v] ** (2 * ex[v])
        if c > 0: lo = lo + c * mlo; hi = hi + c * mhi
        else:     lo = lo + c * mhi; hi = hi + c * mlo
    return lo, hi

def keep_cm(terms, P0, P1, Q):
    if not terms: return np.ones(len(P0[0]), bool)
    lo, hi = interval_sign(terms, P0, P1, Q, 3)
    return np.array([(l <= 0) and (h >= 0) for l, h in zip(lo, hi)], bool)

def keep_tri(terms, P0, P1, Q):
    if not terms: return np.ones(len(P0[0]), bool)
    lo, hi = interval_sign(terms, P0, P1, Q, 2)
    return np.array([h >= 0 for h in hi], bool)

def keep_gap(P0, P1, Q):
    eQ = e * Q; assert eQ.denominator == 1; eQ = int(eQ)
    ok = np.array([p >= eQ for p in P1[0]], bool) & np.array([Q - p >= eQ for p in P0[NV - 1]], bool)
    for v in range(NV - 1):
        ok &= np.array([b - a >= eQ for a, b in zip(P0[v], P1[v + 1])], bool)
    return ok

# ---------- initial grid ----------
def grid():
    lo = [e * (i + 1) for i in range(NV)]; hi = [1 - e * (NV - i) for i in range(NV)]
    pts = [[lo[i] + (hi[i] - lo[i]) * t / NSUB for t in range(NSUB + 1)] for i in range(NV)]
    Q = 1
    for row in pts:
        for f in row: Q = lcm(Q, f.denominator)
    Q = lcm(Q, e.denominator)
    P0 = [[] for _ in range(NV)]; P1 = [[] for _ in range(NV)]
    for idx in itertools.product(range(NSUB), repeat=NV):
        for v in range(NV):
            P0[v].append(int(pts[v][idx[v]] * Q)); P1[v].append(int(pts[v][idx[v] + 1] * Q))
    P0 = [np.array(r, dtype=object) for r in P0]; P1 = [np.array(r, dtype=object) for r in P1]
    ok = keep_gap(P0, P1, Q)
    return [r[ok] for r in P0], [r[ok] for r in P1], Q

def tomask(ok):
    m = 0
    for i in np.nonzero(ok)[0]: m |= 1 << int(i)
    return m

def lab(L, u, v): return L[(u, v) if u < v else (v, u)]
EDGES = [(u, v) for v in range(N) for u in range(v)]

def load_masks():
    return pickle.load(open(f"{DIR}/masks.pkl", 'rb'))

def prefixes(MASK3, MASK4, NB):
    out = []
    def rec(L, k, a):
        if k == PDEPTH or k == len(EDGES): out.append((dict(L), a)); return
        u, v = EDGES[k]
        for c in range(K):
            if k == 0 and c != K - 1: continue
            L[(u, v)] = c; b = a
            for w in range(u): b &= MASK3[(L[(w, u)], L[(w, v)], c)]
            for w1, w2 in itertools.combinations(range(u), 2):
                pts = (w1, w2, u, v); b &= MASK4[tuple(lab(L, pts[i], pts[j]) for i, j in ed4)]
            if b: rec(L, k + 1, b)
            del L[(u, v)]
    rec({}, 0, (1 << NB) - 1)
    return out

if mode == 'masks':
    t0 = time.time()
    P0, P1, Q = grid(); NB = len(P0[0])
    MASK3 = {labs: tomask(keep_tri(subst(TRI, labs), P0, P1, Q)) for labs in itertools.product(range(K), repeat=3)}
    MASK4 = {labs: tomask(keep_cm(subst(CM4, labs), P0, P1, Q)) for labs in itertools.product(range(K), repeat=6)}
    pickle.dump({'P0': P0, 'P1': P1, 'Q': Q, 'NB': NB, 'MASK3': MASK3, 'MASK4': MASK4}, open(f"{DIR}/masks.pkl", 'wb'))
    print(f"{tag}: boxes={NB} Q={Q} masks built in {time.time()-t0:.1f}s", flush=True)

elif mode in ('count', 'jobs'):
    m = load_masks(); MASK3, MASK4, NB = m['MASK3'], m['MASK4'], m['NB']
    PRE = prefixes(MASK3, MASK4, NB)
    if mode == 'count': print(len(PRE)); sys.exit()
    j0, j1 = int(sys.argv[6]), int(sys.argv[7])
    for j in range(j0, min(j1, len(PRE))):
        fn = f"{DIR}/job{j:05d}.pkl"
        if os.path.exists(fn): continue
        surv = []; nodes = [0]
        def dfs(L, k, a):
            if k == len(EDGES): surv.append((dict(L), a)); return
            u, v = EDGES[k]
            for c in range(K):
                nodes[0] += 1; L[(u, v)] = c; b = a
                for w in range(u):
                    b &= MASK3[(L[(w, u)], L[(w, v)], c)]
                    if not b: break
                if b:
                    for w1, w2 in itertools.combinations(range(u), 2):
                        pts = (w1, w2, u, v); b &= MASK4[tuple(lab(L, pts[i], pts[j]) for i, j in ed4)]
                        if not b: break
                if b: dfs(L, k + 1, b)
                del L[(u, v)]
        L, a = PRE[j]
        if len(L) == len(EDGES): surv.append((dict(L), a))
        else: dfs(dict(L), len(L), a)
        pickle.dump({'nodes': nodes[0], 'surv': surv}, open(fn + '.tmp', 'wb')); os.replace(fn + '.tmp', fn)

elif mode == 'solve':
    import glob
    m = load_masks(); P0g, P1g, Qg = m['P0'], m['P1'], m['Q']
    PRE_n = len(prefixes(m['MASK3'], m['MASK4'], m['NB']))
    files = sorted(glob.glob(f"{DIR}/job*.pkl"))
    assert len(files) == PRE_n, f"jobs done {len(files)} of {PRE_n}"
    S = []; nodes = 0
    for f in files:
        d = pickle.load(open(f, 'rb')); S += d['surv']; nodes += d['nodes']
    E = list(itertools.combinations(range(N), 2)); EI = {ed: i for i, ed in enumerate(E)}
    perms = np.array(list(itertools.permutations(range(N))))
    PM = np.array([[EI[tuple(sorted((p[u], p[v])))] for (u, v) in E] for p in perms])
    W = np.array([K ** i for i in range(len(E))][::-1], dtype=np.int64)
    classes = {}
    for L, a in S:
        vec = np.array([L[ed] for ed in E])
        pv = np.empty_like(PM); pv[np.arange(len(perms))[:, None], PM] = vec[None, :]
        code = int((pv * W).sum(1).min())
        if code not in classes: classes[code] = (vec, a)
        else: classes[code] = (classes[code][0], classes[code][1] | a)
    print(f"{tag}: prefix jobs={PRE_n} nodes={nodes} labelled survivors={len(S)} iso classes={len(classes)}", flush=True)

    def class_terms(vec):
        cms, tris, seen = [], [], set()
        for q in itertools.combinations(range(N), 4):
            labs = tuple(int(vec[EI[(q[i], q[j])]]) for i, j in ed4)
            if labs not in seen:
                seen.add(labs); t = subst(CM4, labs)
                if t: cms.append(t)
        for q in itertools.combinations(range(N), 3):
            labs = tuple(int(vec[EI[(q[i], q[j])]]) for i, j in ((0, 1), (0, 2), (1, 2)))
            t = subst(TRI, labs)
            if t: tris.append(t)
        return cms, tris

    DEPTH = int(os.environ.get('RDEPTH', '14')); CAP = int(os.environ.get('RCAP', '4000'))
    def refine(vec, amask):
        idx = [i for i in range(m['NB']) if amask >> i & 1]
        P0 = [r[idx] for r in P0g]; P1 = [r[idx] for r in P1g]; Q = Qg
        cms, tris = class_terms(vec)
        for depth in range(DEPTH + 1):
            ok = keep_gap(P0, P1, Q)
            for t in tris:
                if not ok.any(): break
                ok &= keep_tri(t, P0, P1, Q)
            for t in cms:
                if not ok.any(): break
                ok &= keep_cm(t, P0, P1, Q)
            P0 = [r[ok] for r in P0]; P1 = [r[ok] for r in P1]
            nb = len(P0[0])
            if nb == 0: return 'excluded', depth
            if depth == DEPTH or nb > CAP: return 'remaining', nb
            # bisect every coordinate
            nP0 = [[] for _ in range(NV)]; nP1 = [[] for _ in range(NV)]
            for bits in itertools.product((0, 1), repeat=NV):
                for v in range(NV):
                    mid = P0[v] + P1[v]
                    nP0[v].append(2 * P0[v] if bits[v] == 0 else mid)
                    nP1[v].append(mid if bits[v] == 0 else 2 * P1[v])
            P0 = [np.concatenate(r) for r in nP0]; P1 = [np.concatenate(r) for r in nP1]; Q = 2 * Q

    V = sp.symbols(f'X0:{NV}')
    SQ = list(V) + [sp.Integer(1)]
    def cmdet(d):
        Mx = sp.zeros(5, 5)
        for i in range(1, 5): Mx[0, i] = Mx[i, 0] = 1
        for k_, (i, j) in enumerate(ed4): Mx[i + 1, j + 1] = Mx[j + 1, i + 1] = d[k_]
        return sp.expand(Mx.det())
    def groebner_solve(vec):
        polys = set()
        for q in itertools.combinations(range(N), 4):
            f = cmdet([SQ[int(vec[EI[(q[i], q[j])]])] for i, j in ed4])
            if f != 0: polys.add(f)
        if not polys: return 'no-equations', []
        G = sp.groebner(list(polys), *V[::-1], order='lex')     # last variable X0 eliminated last
        if list(G.exprs) == [1]: return 'inconsistent', []
        if not G.is_zero_dimensional: return 'positive-dimensional', [str(g) for g in G.exprs]
        sols = [{}]
        for v in V:                       # X0 first (univariate), then X1, ...
            new = []
            for s in sols:
                cand = [sp.expand(g.subs(s)) for g in G.exprs if g.free_symbols - set(s) == {v}]
                cand = [c for c in cand if c != 0]
                if not v in s and cand:
                    if v == V[0]:
                        roots = []
                        for fac, _ in sp.factor_list(cand[0])[1]:
                            roots += [sp.N(r, 50) for r in sp.Poly(fac, v).real_roots()]
                    else:
                        roots = [sp.re(r) for r in sp.Poly(cand[0], v).nroots(n=50, maxsteps=3000, cleanup=True) if abs(sp.im(r)) < 1e-35]
                    for r in roots:
                        s2 = dict(s); s2[v] = r
                        if all(abs(sp.N(c.subs(v, r), 50)) < 1e-30 for c in cand): new.append(s2)
            sols = new
        out = []
        for s in sols:
            ls = [sp.sqrt(s[v]) for v in V if s[v] > 0]
            if len(ls) != NV: continue
            ls = [float(x) for x in ls] + [1.0]
            if not all(0 < ls[i] < ls[i + 1] for i in range(NV)): continue
            gaps = [ls[0]] + [ls[i + 1] - ls[i] for i in range(NV)]
            D = 1 / min(gaps)
            if D > float(DMAX) + 1e-12: continue
            Dm = np.zeros((N, N))
            for k_, (u, w) in enumerate(E): Dm[u, w] = Dm[w, u] = ls[int(vec[k_])]
            J = np.eye(N) - 1 / N; ev = np.sort(np.linalg.eigvalsh(-0.5 * J @ (Dm ** 2) @ J))[::-1]
            out.append({'squares': [float(s[v]) for v in V], 'D': D, 'eig': [round(float(x), 12) for x in ev]})
        return 'points', out

    res = {}
    t0 = time.time()
    for code, (vec, amask) in classes.items():
        st, info = refine(vec, amask)
        if st == 'excluded': res[code] = ('excluded', info); continue
        kind, sols = groebner_solve(vec)
        res[code] = (kind, sols, vec.tolist())
    pickle.dump(res, open(f"{DIR}/solve.pkl", 'wb'))
    from collections import Counter
    print("refinement/algebra:", Counter(v[0] for v in res.values()), f"({time.time()-t0:.0f}s)")
    Ds = []
    for code, v in res.items():
        if v[0] == 'excluded': continue
        print(f"  class {code}: {v[0]} {v[1]}")
        if v[0] == 'points':
            for s in v[1]:
                if s['eig'][2] < 1e-9 and s['eig'][-1] > -1e-9: Ds.append(s['D'])   # rank <= 2 and PSD
    print(f"RESULT {tag}: min D over planar solutions = {min(Ds) if Ds else None}")
