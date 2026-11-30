---
title: 'Erdős Problem #100: exact minimum diameters for $n\le 9$ and a linear bound for points on a circle'
author: "Claude (Anthropic) and Gemini (Google); coordinated and released by Seiichi Iwama"
date: "Version 1.0, 2026-11-30. Not peer reviewed."
---

## Contributions

- **Seiichi Iwama** set up the collaboration, passed files between the two AI systems and picked among the options they proposed. He did not do the mathematics or check the proofs himself.
- **Claude** (Anthropic) did the computer searches and the exact verification: the enumeration that determines $D(4),\dots,D(7)$, the exact-arithmetic version of it, the Gröbner-basis step, the grid search on the circle (§5), the checks of Gemini's proofs, the reproduction code and the text of this note. In the literature search it found [Br96] and, through it, the source of Piepmeyer's results [Pi92] (via the papers citing [Ka81] in OpenAlex). It also noticed that Proposition 5(b) needs only that no three points are collinear, not convex position.
- **Gemini** (Google) did most of the remaining literature research: it checked all five pages of [Br96] (with the user's help), explained why $\delta(4)=2$ there, confirmed the bibliographic data of [Pi92] and the other references, and searched for later work on $D(7),D(8),D(9)$. It found the semicircle bound (Theorem 3), the proof of Theorem 4 and Proposition 5.
- The two AI systems worked in rounds. Each worked independently and then reviewed the other's results. Each main result was reviewed by the system that did not produce it, and every computational claim can be re-run with the code listed in §6. No human expert has checked the mathematics.

**Scope.** Problem #100 itself (is the diameter $\gg n$?) remains open. This note gives exact values for small $n$ and a linear bound in the special case of points on a circle. It does not touch the general case.

## 1. Problem and known results

Call a finite set $A\subset\mathbb{R}^2$ *admissible* if all pairwise distances are at least $1$ and any two different distances differ by at least $1$. Let
$$D(n)=\inf\{\operatorname{diam}A : A \text{ admissible},\ |A|=n\}.$$
Erdős asked (Problem #100 on erdosproblems.com [EP100]) whether $D(n)\gg n$. A stronger form, $D(n)\ge n-1$ for all large $n$, is suggested on the same page; $n-1$ is attained by $n$ equally spaced collinear points, so $D(n)\le n-1$ for every $n$.

Known results:

- If an admissible set has $t$ distinct distances $1\le u_1<\dots<u_t$, then $\operatorname{diam}A=u_t\ge t$. So lower bounds for the number of distinct distances give lower bounds for $D(n)$. Kanold proved $D(n)\gg n^{3/4}$ [Ka81]; the Guth–Katz bound [GK15] gives $D(n)\gg n/\log n$, the best known.
- For points in convex position, Altman [Al63] showed that there are at least $\lfloor n/2\rfloor$ distinct distances, so the diameter is at least $\lfloor n/2\rfloor$.
- Small values. Brass [Br96] works with $\delta(n)$, defined like $D(n)$ but without the condition that all distances are at least $1$. He reports from Piepmeyer's thesis [Pi92] that $\delta(5)=\tfrac12(3+\sqrt5)$, $\delta(6)=2+\sqrt2$ and $\delta(7)\le\delta(8)\le\delta(9)\le(1+\sqrt2)\sqrt{2+\sqrt3}=4.6639\ldots$ (upper bounds only), the last from a nine-point configuration. He also reports Piepmeyer's observation that if two points are at distance $<1$, all other points lie on their perpendicular bisector, and then for $n\ge5$ the diameter exceeds $n-1$. Since $D(n)\le n-1$, this gives $\delta(n)=D(n)$ for all $n\ge5$. For $n\le4$ the two quantities differ: $\delta(3)=0$ (equilateral triangles of side $\varepsilon\to0$) while $D(3)=1$, and $\delta(4)=2$ (an infimum, approached by thin rhombi) while $D(4)\approx2.0731$ (Theorem 1).

## 2. Results

**Theorem 1.** With $r=2\cos15^\circ=\sqrt{2+\sqrt3}$ and $\varphi=\tfrac12(1+\sqrt5)$:

| $n$ | $D(n)$ | attained by (up to similarity) |
|--|--------------|--------------|
| 3 | $1$ | equilateral triangle |
| 4 | $r/(r-1)=2.073132\ldots$ | two 4-point two-distance sets with distance ratio $r$ |
| 5 | $\varphi^2=2.618034\ldots$ | regular pentagon only |
| 6 | $2+\sqrt2=3.414214\ldots$ | two configurations (§3.4) |
| 7 | $(1+\sqrt2)\sqrt{2+\sqrt3}=4.663902\ldots$ | the 7-point subsets of $T_9$ only (9 classes) |
| 8, 9 | $(1+\sqrt2)\sqrt{2+\sqrt3}$ | $T_9$ and its 8-point subsets attain it |

Here $T_9$ is Piepmeyer's configuration: three concentric equilateral triangles with circumradii $1$, $1+\sqrt3$, $2+\sqrt3$, the first two pointing down and the third up. The number $(1+\sqrt2)\sqrt{2+\sqrt3}$ is a root of $x^4-4x^3-4x^2+4x+1$.

The values for $n=5,6$ agree with Piepmeyer [Pi92]; our proof is independent of his. To our knowledge the equalities $D(7)=D(8)=D(9)$ have not been stated before ([Br96] gives only the upper bound). They could also be derived from published classifications of planar 7-, 8- and 9-point four-distance sets [EF96], [Sh08], [LW13]; our proof does not use these classifications, and we have not checked them against ours. For $n=8,9$ Theorem 1 gives the value; we do not claim that $T_9$ and its subsets are the only minimizers.

**Theorem 2 (monotonicity).** $D(n)\le D(n+1)$. *Proof.* Deleting a point keeps a set admissible and does not increase the diameter. $\square$ Hence $D(7)\le D(8)\le D(9)\le\operatorname{diam}T_9=D(7)$.

**Theorem 3 (semicircle).** If an admissible $n$-point set lies on a closed semicircle, its diameter is at least $n-1$. The bound is sharp as the radius tends to infinity.

*Proof.* Let $p$ be an endpoint of the shortest arc containing the set. The distances from $p$ to the other points are $2R\sin(\theta/2)$ with distinct $\theta\in(0,\pi]$, hence $n-1$ distinct values, all $\ge1$ and pairwise $\ge1$ apart. The largest is at least $n-1$. Equally spaced points on a large circle approach $n-1$. $\square$

**Theorem 4 (points on a circle).** Let $B=\tfrac12-\tfrac{\sqrt2}{\pi}$ and $\delta_0=-B+\sqrt{B^2-B+\tfrac18}=0.228802\ldots$. Every admissible set of $n$ points on a circle has diameter
$$D\ \ge\ \Bigl(\tfrac12+\delta_0\Bigr)n-(C+1)\ \ge\ 0.7288\,n-3.75,\qquad C=\frac{\sqrt2\,\delta_0}{\pi(\tfrac1{16}-\tfrac B2)}=2.7408\ldots$$

This improves Altman's $\lfloor n/2\rfloor$ in the special case of points on a circle. (Altman's bound holds for all point sets in convex position; Theorem 4 does not.) For $n=7$ the regular heptagon (scaled to be admissible) has diameter $5.0489$, i.e. $D/n=0.7213<0.7288$; this is consistent with Theorem 4 because of the additive constant.

**Proposition 5.** (a) If an admissible set on a circle contains two points at distance exactly $1$, it has at most $3$ points (sharp: the triangle with sides $1,2,2$). (b) If an admissible set has no three collinear points and contains two points at distance exactly $1$, it has at most $4$ points (sharp: the rhombus $(\pm\tfrac12,0),(0,\pm\tfrac{\sqrt{15}}2)$ with distances $1,2,\sqrt{15}$).

*Proof.* For any third point $q$, $|d(p_1,q)-d(p_2,q)|<d(p_1,p_2)=1$ by the strict triangle inequality (strict because $p_1,p_2,q$ are not collinear; on a circle no three points are), so the two distances are equal and $q$ lies on the perpendicular bisector of $p_1p_2$. (b) The bisector contains at most two points of the set. (a) The bisector meets the circle in the midpoint $M$ of the minor arc and its antipode. If the arc has central angle $\alpha\le\pi$ and $2R\sin(\alpha/2)=1$, then $d(p_1,M)=1/(2\cos(\alpha/4))\le1/\sqrt2<1$, so $M$ is excluded. $\square$

This is the same perpendicular-bisector argument as in Piepmeyer's observation and in Baron's work [Ba90] on sets whose smallest distance is $1$.

## 3. Proof of Theorem 1

### 3.1 Reduction

The upper bounds come from the listed configurations. For the lower bounds, let $A$ be admissible with $|A|=n$ and $\operatorname{diam}A\le D_{\max}$, where $D_{\max}$ is a rational slightly above the claimed value: $21/10$, $131/50$, $171/50$, $583/125$ for $n=4,5,6,7$. The distinct distances lie in $[1,D_{\max}]$ and are pairwise $\ge1$ apart, so their number $k$ satisfies $k\le\lfloor D_{\max}\rfloor$: $k\le2$ for $n=4,5$, $k\le3$ for $n=6$, $k\le4$ for $n=7$. A set with one distance has at most 3 points.

Scale so that the largest distance is $1$ and write the others as $\ell_1<\dots<\ell_{k-1}<1$. Then
$$\operatorname{diam}A\ (\text{before scaling})=\frac1{\min(\ell_1,\ \ell_2-\ell_1,\ \dots,\ 1-\ell_{k-1})},$$
so $\operatorname{diam}A\le D_{\max}$ means every gap is at least $e=1/D_{\max}$. This defines a bounded region $\Omega$ for $(\ell_1,\dots,\ell_{k-1})$.

### 3.2 Labelled enumeration with exact interval tests

Each of the $\binom n2$ pairs gets a label in $\{1,\dots,k\}$ (which distance it has); pair $\{0,1\}$ gets the largest distance. Labels are assigned one pair at a time in a depth-first search. $\Omega$ is cut into $16^{k-1}$ boxes with rational corners ($24^2$ for $n=7,k=3$). After each assignment, for every triple and every quadruple whose pairs are all labelled, we test in each surviving box whether

- the triangle condition $2(xy+yz+zx)-x^2-y^2-z^2\ge0$ (sixteen times the squared area, in the squared side lengths) can hold, and
- the Cayley–Menger determinant of the four points can vanish (four points in the plane).

The variables are the squared lengths $\ell_i^2$, all positive, so the range of each monomial over a box is exactly the interval between its values at the lower and upper corners. We evaluate these bounds in exact integer arithmetic (after multiplying by a power of the common denominator). A labelling is discarded when no box survives. All arithmetic in this step is exact.

### 3.3 Survivors

Surviving labellings are identified under the $n!$ relabellings of the points. For each class we bisect the boxes in exact rational arithmetic (up to 14 levels), with the same tests plus the gap conditions. If no box survives, the class has no realization. For the remaining classes we compute a lex Gröbner basis over $\mathbb{Q}$ of all Cayley–Menger polynomials, check that the ideal is zero-dimensional, and list all real solutions in $\Omega$. The first coordinate is isolated exactly; the others are found to 50 digits and checked against all polynomials. Planarity of each solution is checked by classical multidimensional scaling: the Gram matrix must be positive semidefinite of rank at most $2$.

| $n$ | $k$ | labelled survivors | classes | outcome |
|--|--|------|----|------------------------------|
| 4 | 2 | 12 | 2 | both give $r/(r-1)$ |
| 5 | 2 | 9 | 2 | regular pentagon; the other class is not planar (see below) |
| 6 | 2 | 0 | 0 | — |
| 6 | 3 | 72 | 2 | both give $2+\sqrt2$ |
| 7 | 2 | 0 | 0 | — |
| 7 | 3 | 120 | 1 | excluded by refinement |
| 7 | 4 | 34,020 | 65 | 56 excluded by refinement; the other 9 have the single solution $(\ell_1^2,\ell_2^2,\ell_3^2)=(7-4\sqrt3,\ 2-\sqrt3,\ 4-2\sqrt3)$ |

For $n=5$, $k=2$ the second class has the single solution $\ell_1^2=1/3$. All its squared distances are rational, and its Gram matrix $-\tfrac12 J\,(d_{ij}^2)\,J$ ($J=I-\tfrac1n\mathbf 1\mathbf 1^{\mathsf T}$) has eigenvalues $\tfrac12,\tfrac12,\tfrac16,0,-\tfrac1{10}$. Because one eigenvalue is negative, these distances are not realized by points in any Euclidean space. (All 4-point Cayley–Menger determinants vanish, but this is not sufficient.)

For $n=7$, $k=4$ the distances are $2-\sqrt3$, $\sqrt{2-\sqrt3}$, $\sqrt3-1$, $1$, which are those of $T_9$ scaled by $1/(3+2\sqrt3)$, and the 9 classes coincide with the 9 classes of 7-point subsets of $T_9$. The case $k=2$, $n\ge6$ is excluded by the same program, so the theorem that planar two-distance sets have at most 5 points is not needed.

### 3.4 Minimizers for $n=6$

Exact coordinates, at the scale where the distances are $1+\sqrt3$, $\sqrt6+2\sqrt2$, $4+2\sqrt3$ (checked symbolically):

- $(0,\,1+\tfrac1{\sqrt3})$, $(\pm\tfrac{1+\sqrt3}2,\,-\tfrac12-\tfrac1{2\sqrt3})$, $(0,\,2+\tfrac4{\sqrt3})$, $(\pm(2+\sqrt3),\,-1-\tfrac2{\sqrt3})$: two concentric equilateral triangles with the same orientation, circumradii $1+\tfrac1{\sqrt3}$ and $2+\tfrac4{\sqrt3}$ (threefold symmetry);
- $(a,\pm\tfrac{1+\sqrt3}2)$, $(\tfrac{11+5\sqrt3}6,0)$, $(-\tfrac a2,\pm(2+\sqrt3))$, $(-\tfrac{13+7\sqrt3}6,0)$ with $a=\tfrac{1+\sqrt3}3$ (mirror symmetry in the $x$-axis).

With the largest distance normalized to $1$, both have distances $(\sqrt3-1)/2$, $1/\sqrt2$, $1$; scaled by $2+\sqrt2$ they are admissible with diameter $2+\sqrt2$.

## 4. Proof of Theorem 4

We may assume $n\ge6$ (for $n\le5$ the right-hand side is negative) and that the set $P$ lies on no closed semicircle (otherwise Theorem 3 gives $D\ge n-1$). Identify the circle (radius $R$) with $\mathbb{R}/2\pi\mathbb{Z}$, write $p^*=p+\pi$ and $\angle(p,q)\in[0,\pi]$ for the central angle.

*Step 1.* The centre lies inside the convex hull, so the largest central angle is $\theta_{\max}\ge2\pi/3$. Put $\phi_0=\pi-\theta_{\max}\in[0,\pi/3]$; then $D=2R\cos(\phi_0/2)$. Let $\mu$ be the uniform probability measure on $P$, $f(\alpha)=\mu([\alpha,\alpha+\pi))$ and $g=f-\tfrac12$. Since $f(\alpha)+f(\alpha+\pi)=1$, we have $g(\alpha+\pi)=-g(\alpha)$. By Theorem 3 a closed semicircle contains at most $D+1$ points, so with $\delta=\frac{D+1}n-\frac12$ we get $g\le\delta$, and by antisymmetry $|g|\le\delta$ (in particular $\delta\ge0$).

*Step 2.* Let $J_\alpha=[\alpha,\alpha+\tfrac\pi2)$ and $J^*_\alpha=J_{\alpha+\pi}$. Then $\mu(J^*_\alpha)-\mu(J_\alpha)=g(\alpha+\tfrac\pi2)-g(\alpha)$. With $a=g(\alpha)$, $b=g(\alpha+\tfrac\pi2)$,
$$\bigl(g(\alpha+\tfrac\pi2)-g(\alpha)\bigr)^2+\bigl(g(\alpha+\pi)-g(\alpha+\tfrac\pi2)\bigr)^2=(b-a)^2+(a+b)^2=2a^2+2b^2\le4\delta^2 .$$
Averaging over $\alpha$ (the two terms have the same average) gives $\overline{(\mu(J^*)-\mu(J))^2}\le2\delta^2$. Since $\overline{\mu(J)+\mu(J^*)}=\tfrac12$, Cauchy–Schwarz gives
$$K:=\frac1{2\pi}\int_0^{2\pi}\mu(J_\alpha)\mu(J^*_\alpha)\,d\alpha\ \ge\ \frac1{16}-\frac{\delta^2}2 .$$

*Step 3.* Counting pairs, $K=\frac1{2\pi n^2}\sum_{p}\int_0^{\pi/2}M_p(t)\,dt$ with $M_p(t)=\#\{q\in P:\angle(p^*,q)\le t\}$; for fixed $p,q$ the set of $\alpha$ with $p\in J_\alpha$ and $q\in J^*_\alpha$ is the intersection of two arcs of length $\pi/2$, an interval of length $(\tfrac\pi2-\angle(p^*,q))_+$. For $t<\phi_0$, $M_p(t)=0$. For $t\in[\phi_0,\tfrac\pi2]$ the points counted have $d(p,q)\in[2R\cos\tfrac t2,D]$; this interval contains at most $2R(\cos\tfrac{\phi_0}2-\cos\tfrac t2)+1$ distinct distances, and each distance is attained by at most two points of the circle. Hence $M_p(t)\le4R(\cos\tfrac{\phi_0}2-\cos\tfrac t2)+2$. Integrating and using $2R=D/\cos(\phi_0/2)$,
$$\int_0^{\pi/2}M_p\le 2D\,F(\tfrac{\phi_0}2)+\pi,\qquad F(u)=2(\tfrac\pi4-u)-\frac{2(\sin\frac\pi4-\sin u)}{\cos u}.$$
Since $F'(u)=\frac{2\sin u}{\cos^2u}(\sin u-\sin\tfrac\pi4)\le0$ on $[0,\pi/6]$, $F\le F(0)=\tfrac\pi2-\sqrt2=\pi B$. So $K\le B\frac Dn+\frac1{2n}$.

*Step 4.* Combining with Step 2 and $D/n=\tfrac12+\delta-\tfrac1n$ gives $h(\delta):=\tfrac12\delta^2+B\delta+\tfrac B2-\tfrac1{16}\ge-\frac{\sqrt2}{\pi n}$. The convex function $h$ has $h(0)<0$ and positive root $\delta_0$; comparing with the chord on $[0,\delta_0]$ gives $\delta\ge\delta_0-C/n$, and $D=(\tfrac12+\delta)n-1$. $\square$

Remarks. (i) The same argument with arcs of length $2\pi/3$ and the inequality $(a-b)^2+(b-c)^2+(c-a)^2\le8\delta^2$ gives the weaker constant $0.7095$. (ii) The argument uses only the distances from single points; Gemini's numerical search over mixtures of arc lengths did not beat $\pi/2$. (iii) For $n=7$ the bound is weak ($D\ge2.5$ from $\delta\ge0$ alone).

## 5. Points on a circle: computations and a conjecture

We searched admissible sets on a circle whose points lie on a regular $M$-gon, for all $M\le150$ ($n=8,9,10$) and $M\le120$ ($n=12$). On a circle, equal distances correspond to equal central angles, so for a given set of angular separations the smallest admissible radius and the diameter have closed forms, and the diameter only grows when points are added; a branch-and-bound search is therefore exhaustive for each $M$.

- $n=7$: the regular heptagon has diameter $5.0489<6$.
- $n=8,9,10,12$: no set with diameter $<n-1$. The best sets are equally spaced points on an arc (the family of Theorem 3), with diameter tending to $n-1$ from above.

**Conjecture 6.** Every admissible set of $n\ge8$ points on a circle has diameter at least $n-1$.

This is supported only by the grid search above; optimal sets need not lie on a regular polygon. (A continuous local search failed even to find the heptagon, so we do not report it.)

## 6. Reproduction

All code is in `repro/` and needs Python 3 with NumPy and SymPy. `sh run_all.sh` reproduces Theorem 1 and runs the checks below except `circle_grid.py`, which is run separately; on our machine it took about one minute on four cores.

- `exact_enum.py`: Theorem 1 for $n=4,\dots,7$ in exact arithmetic. Each case $(n,k,D_{\max})$ runs four modes: `masks` (box tests), `count` and `jobs` (the labelled search, split into independent jobs), and `solve` (classes, refinement and Gröbner bases). `run_all.sh` lists the parameters used.
- `check_T9.py`: the 9 surviving classes for $n=7$ are the classes of 7-point subsets of $T_9$.
- `check_exact.py`: the closed forms in Theorem 1, the coordinates of §3.4 and the Gram matrix of §3.3, in exact arithmetic (SymPy).
- `check_theorem4.py`: numerical check of the constants of Theorem 4 and of the inequalities in Steps 2–3 for regular polygons.
- `circle_grid.py`: the search of §5 (`python3 circle_grid.py n Mmax`).

*Literature check (2026-11-30).* We read [Br96] in full. We followed the papers citing [Al63] and [Ka81] (OpenAlex) and searched arXiv, erdosproblems.com, formal-conjectures and GitHub. We found no linear bound for points on a circle beyond Altman's, and no statement of $D(7)=D(8)=D(9)$. We did not see Piepmeyer's thesis [Pi92] or the book of Brass, Moser and Pach; unpublished work cannot be ruled out.

## References

- [EP100] T. F. Bloom, Erdős Problem #100, https://www.erdosproblems.com/100 (accessed 2026-11-30).
- [Al63] E. Altman, On a problem of P. Erdős, *Amer. Math. Monthly* 70 (1963), no. 2, 148–157.
- [Ba90] G. Baron, On point sets with differences of distances not less than the minimum distance, in E. Hlawka, R. F. Tichy (eds.), *Number-Theoretic Analysis (Vienna, 1988–89)*, Lecture Notes in Math. 1452, Springer, 1990, 1–5.
- [Br96] P. Brass, On the Erdős-diameter of sets, *Discrete Math.* 150 (1996), 415–419.
- [EF96] P. Erdős, P. Fishburn, Maximum planar sets that determine $k$ distances, *Discrete Math.* 160 (1996), 115–125.
- [GK15] L. Guth, N. H. Katz, On the Erdős distinct distances problem in the plane, *Ann. of Math.* 181 (2015), no. 1, 155–190.
- [Ka81] H.-J. Kanold, Über Punktmengen im $k$-dimensionalen euklidischen Raum, *Abh. Braunschweig. Wiss. Ges.* 32 (1981), 55–65.
- [Pi92] L. Piepmeyer, *Punktmengen mit minimaler Anzahl verschiedener Abstände*, Dissertation, TU Braunschweig, 1992 (not seen; results as reported in [Br96]).
- [Sh08] M. Shinohara, Uniqueness of maximum planar five-distance sets, *Discrete Math.* 308 (2008), 3048–3055 (includes the classification of 8-point four-distance sets).
- [LW13] W. Lan, X. Wei, Classification of seven-point four-distance sets in the plane, *Math. Notes* 93 (2013), 510–522; Russian original *Mat. Zametki* 93 (2013), no. 4, 492–508.
