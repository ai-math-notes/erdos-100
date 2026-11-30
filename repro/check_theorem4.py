"""Numerical check of Theorem 4 of the note (arcs of length pi/2): the constants, and for
regular polygons the inequalities K >= 1/16 - delta^2/2 (Step 2) and K <= B D/n + 1/(2n) (Step 3)."""
import math, numpy as np
B = 0.5 - math.sqrt(2)/math.pi
d0 = -B + math.sqrt(B*B + 1/8 - B)
h0 = B/2 - 1/16
Cerr = d0*math.sqrt(2)/(math.pi*abs(h0))
c0 = 0.5 + d0
print(f"B={B:.6f} delta0={d0:.6f} c0={c0:.6f} h0={h0:.6f} Cerr={Cerr:.4f} -> c0 n - {Cerr+1:.4f}")
n = 7; c = h0 + math.sqrt(2)/(math.pi*n)
dq = -B + math.sqrt(B*B - 2*c) if B*B - 2*c >= 0 else 0
print(f"n=7: quadratic bound {(0.5+max(dq,0))*n-1:.3f}, linear {c0*n-Cerr-1:.3f}")
def check(name, ang, R):
    n = len(ang); ang = np.mod(np.array(ang), 2*np.pi)
    dif = np.abs(ang[:, None]-ang[None, :]); dif = np.minimum(dif, 2*np.pi-dif)
    D = (2*R*np.sin(dif/2)).max(); delta = (D+1)/n-0.5
    al = np.linspace(0, 2*np.pi, 200001)[:-1]
    mu = lambda a, L: (np.mod(ang[None, :]-a[:, None], 2*np.pi) < L).sum(1)/n
    K = np.mean(mu(al, np.pi/2)*mu(al+np.pi, np.pi/2))
    print(f"{name}: n={n} D={D:.4f} K={K:.5f} lower(Step2)={1/16-delta**2/2:.5f} upper(Step3)={B*D/n+1/(2*n):.5f} bound={c0*n-Cerr-1:.3f}")
for m in (5, 7, 9, 11):
    s = [math.sin(k*math.pi/m) for k in range(m//2+1)]
    R = max([1/(2*s[1])]+[1/(2*(s[k+1]-s[k])) for k in range(1, m//2)])
    check(f"regular {m}-gon", [2*math.pi*k/m for k in range(m)], R)
