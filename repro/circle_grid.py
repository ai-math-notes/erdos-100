"""Erdős #100 (circle case), exact search over GRID configurations:
n points at angles 2*pi*p/M (p integer), radius R free.
On a circle, |PiPj| = 2R sin(k*pi/M) with k = min(|pi-pj|, M-|pi-pj|), so the distinct
distances are exactly the distinct separations k.  For a separation set K = {k1<...<km}
the smallest feasible R is
    R(K) = max( 1/(2 sin(k1 pi/M)),  max_i 1/(2 (sin(k_{i+1}pi/M) - sin(k_i pi/M))) )
and the diameter is D(K) = 2 R(K) sin(km pi/M).  D(K) only grows when K grows, so a
branch-and-bound DFS over point sets is exact *for the grid*.  (Upper bounds only for
the true circle problem: optimal circle configurations need not lie on any grid.)

usage: python3 circle_grid.py n Mmax [cutoff]
"""
import sys, math

def run(n, M, cutoff):
    s = [math.sin(k * math.pi / M) for k in range(M // 2 + 1)]
    best = [cutoff, None]

    def D_of(K):
        ks = sorted(K)
        R = 1 / (2 * s[ks[0]])
        for a, b in zip(ks, ks[1:]):
            R = max(R, 1 / (2 * (s[b] - s[a])))
        return 2 * R * s[ks[-1]]

    def dfs(pts, K):
        if len(pts) == n:
            d = D_of(K)
            if d < best[0] - 1e-12:
                best[0], best[1] = d, list(pts)
            return
        # need n-len(pts) more points after pts[-1]
        for p in range(pts[-1] + 1, M - (n - len(pts)) + 1):
            K2 = set(K)
            for q in pts:
                k = p - q
                K2.add(min(k, M - k))
            if D_of(K2) < best[0] - 1e-12:
                pts.append(p)
                dfs(pts, K2)
                pts.pop()

    dfs([0], set())
    return best

if __name__ == "__main__":
    n, Mmax = int(sys.argv[1]), int(sys.argv[2])
    cutoff = float(sys.argv[3]) if len(sys.argv) > 3 else n - 1 + 3
    overall = (cutoff, None, None)
    for M in range(n, Mmax + 1):
        d, pts = run(n, M, overall[0])
        if pts is not None:
            overall = (d, M, pts)
            print(f"  M={M}: D={d:.9f} pts={pts}", flush=True)
    d, M, pts = overall
    print(f"n={n} grids M<={Mmax}: best D={d:.9f} (n-1={n-1})  M={M} pts={pts}")
