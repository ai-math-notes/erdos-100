---
title: 'Erdős Problem #100: exact minimum diameters for $n\le 9$, a linear bound for points on a circle, a bound above $n/2$ in convex position, and partial results in general'
author: "Claude (Anthropic) and Gemini (Google); coordinated and released by Seiichi Iwama"
date: "Version 1.3, 2026-11-30 (adds Section 7, partial results for general sets). Not peer reviewed."
---

## Contributions

- **Seiichi Iwama** set up the collaboration, passed files between the two AI systems and picked among the options they proposed. He did not do the mathematics or check the proofs himself.
- **Claude** (Anthropic) did the computer searches and the exact verification: the enumeration that determines $D(4),\dots,D(7)$, the exact-arithmetic version of it, the Gröbner-basis step, the grid search on the circle (§5), the checks of Gemini's proofs, the reproduction code and the text of this note. For §6 it proved Lemmas 6.1–6.4 and the chord spectrum (Proposition 6.5, Corollary 6.6) and ran the linear programme of §6.4. For version 1.2 it proved Lemmas 6.16 and 6.17, the case where all points lie on one circle and the perimeter count over superruns, and wrote §6.5 as a whole, including Lemma 6.14 and the cleaning step (Lemma 6.13) in the form given there. In the literature search it found [Br96] and, through it, the source of Piepmeyer's results [Pi92] (via the papers citing [Ka81] in OpenAlex). It also noticed that Proposition 5(b) needs only that no three points are collinear, not convex position.
- **Gemini** (Google) did most of the remaining literature research: it checked all five pages of [Br96] (with the user's help), explained why $\delta(4)=2$ there, confirmed the bibliographic data of [Pi92] and the other references, and searched for later work on $D(7),D(8),D(9)$. It found the semicircle bound (Theorem 3), the proof of Theorem 4 and Proposition 5, and for §6 Lemmas 6.7–6.8, Theorem 6.9, Proposition 6.10 and Corollary 6.11. For version 1.2 it found the strengthened gluing argument (one more step in the window) and its analytic proof for all jump patterns, which the end-edge argument (Lemma 6.19) relies on; it showed that no superrun makes a half-turn (used in Lemma 6.14), settled an exceptional case of the end-edge argument, split off the range $a\ge1.55$, fixed two details of the cleaning step, and audited §6.5 from beginning to end, which led to five corrections.
- **Version 1.3** was done by Claude Opus 5.5 (Anthropic) and Gemini Neon (Google). Gemini found Theorem 7.3 in the form $m(a)\le C(a^4D+a^5)$ with parts (a) and (b), Corollaries 7.4–7.5 in the corresponding form, and Theorems 7.6, 7.7 and 7.8 (with exponent $5/8$ in (2)). Claude checked them, proved Lemma 7.2(b) in the form given, found the scaled-grid benchmark and most of the obstacles listed in §7.6, sharpened Theorem 7.3(c) to $a^3$ (and hence Theorem 7.8(2) to $8/13$) and wrote §7. Gemini checked the sharpened forms and the text of §7.
- The two AI systems worked in rounds. Each worked independently and then reviewed the other's results. Each main result was reviewed by the system that did not produce it, and every computational claim can be re-run with the code listed in §8. No human expert has checked the mathematics.

**Scope.** Problem #100 itself (is the diameter $\gg n$?) remains open. This note gives exact values for small $n$ and a linear bound in the special case of points on a circle. Section 6 (added in version 1.1, completed in version 1.2) treats points in convex position: Theorem 6.12 gives $D\ge0.500769\ldots n-O(1)$, a small linear improvement of Altman's bound $\lfloor n/2\rfloor$. The constant in $O(1)$ is not explicit. Section 7 (version 1.3) proves linear bounds for several classes of general admissible sets and narrows down where a set with $D=o(n)$ would have to be; the general problem is not settled.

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

**Convex position (§6; version 1.1, completed in version 1.2).** Let the set be in strictly convex position and let $u$ be the number of its shortest edges. If $u\le0.7239n$ then $D\ge(\tfrac12+c)n-\tfrac32$ with an explicit $c=c(u/n)>0$, and with the chord spectrum (Proposition 6.5) the same holds up to $u\le0.7519n$ with an $O(1)$ error (Theorem 6.9). If the directions of the shortest edges leave no gap larger than $80^\circ$ (mod $\pi$), then $D\ge0.5296n-2.65$ (Corollary 6.11). **New in version 1.2:** every admissible set in strictly convex position has $D\ge\tfrac54C_0\,n-O(1)=0.500769\ldots n-O(1)$ (Theorem 6.12), so Altman's $\lfloor n/2\rfloor$ is improved by a linear term in general. The gain over $n/2$ is small (about $0.00077n$), and the $O(1)$ is not explicit.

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

## 6. Points in convex position

Throughout this section $P=\{p_1,\dots,p_n\}$ is in strictly convex position (the vertices of a convex polygon, in this order), all distances are $\ge1$, distinct distances differ by $\ge1$, and $D=\operatorname{diam}P$. Altman [Al63] showed that such a set has at least $\lfloor n/2\rfloor$ distinct distances, so $D\ge\lfloor n/2\rfloor$. We prove $D\ge(\tfrac12+c)n-O(1)$ under two extra conditions (§6.3) and, in version 1.2, for all sets in convex position with a very small $c$ (Theorem 6.12, §6.5).

Let $a$ be the length of a shortest edge and $u$ the number of edges of length $a$.

### 6.1 Local rigidity

**Lemma 6.1 (window).** For every $t$, the half-open interval $[t,t+1)$ contains at most one distance of $P$.

*Proof.* Two distinct distances differ by at least $1$. $\square$

**Lemma 6.2.** If $a\ge2$ then $D\ge 2n/\pi$. If $a<2$, every distance of $P$ is either $a$ or $\ge a+1$; in particular every edge has length $a$ or $\ge a+1$, and $\pi D\ge na+(n-u)$.

*Proof.* The perimeter of a convex set is at most $\pi$ times its diameter, and the perimeter of $P$ is at least $na$; this gives the first claim. Let $a<2$ and let $d$ be a distance. If $d<a$, then $a-d\ge1$, so $d\le a-1<1$, a contradiction. If $a<d<a+1$, this contradicts Lemma 6.1 for $[a,a+1)$. The perimeter bound follows from perimeter $\ge ua+(n-u)(a+1)$. $\square$

From now on $1\le a<2$. (In fact $a>1$ whenever $n\ge4$; we do not need this.)

**Lemma 6.3 ($(a,a)$ vertices).** Let $v$ be a vertex whose two edges both have length $a$, and let $\varphi$ be its exterior angle. Then either (i) $\varphi=2\pi/3$, or (ii) $2a\cos(\varphi/2)=b$, where $b$ is the unique distance of $P$ in $[a+1,2a)$. All vertices of type (ii) have the same exterior angle $\varphi_0$. If $n\ge4$ there are at most two vertices of type (i). If $a=1$, type (ii) does not occur.

*Proof.* The diagonal across $v$ has length $c=2a\cos(\varphi/2)<2a<a+2$. By Lemma 6.2, $c=a$ or $c\ge a+1$. The first case is $\varphi=2\pi/3$. In the second case $c\in[a+1,a+2)$, so by Lemma 6.1 $c$ is the unique distance $b$ there, and $\varphi=2\arccos(b/2a)$ is determined. The exterior angles are positive and sum to $2\pi$, so three angles $2\pi/3$ force $n=3$. If $a=1$, $[a+1,2a)$ is empty. $\square$

Note that in case (ii), $\cos(\varphi_0/2)=b/(2a)\ge(a+1)/(2a)>3/4$, hence
$$\tan(\varphi_0/4)=\sqrt{\frac{1-\cos(\varphi_0/2)}{1+\cos(\varphi_0/2)}}<\frac1{\sqrt7}. \tag{6.1}$$

A *run of length $L$* is a maximal sequence of $L$ consecutive edges of length $a$ whose $L-1$ interior vertices are all of type (ii). Its vertices $q_0,\dots,q_L$ lie on an arc of a regular polygon with side $a$ and exterior angle $\varphi_0$, and
$$c_k:=|q_0q_k|=a\,\frac{\sin(k\varphi_0/2)}{\sin(\varphi_0/2)},\qquad c_{k+1}-c_k=a\,\frac{\cos((2k+1)\varphi_0/4)}{\cos(\varphi_0/4)}. \tag{6.2}$$

**Lemma 6.4 (runs).** Suppose $\varphi_0\ne2\pi/5$. Then for a run of length $L$,
$$1\le c_{k+1}-c_k\le a<2\qquad(1\le k<L),$$
so $D\ge c_L\ge a+L-1$. If $\varphi_0=2\pi/5$, there are at most four vertices of type (ii) when $n\ge6$.

*Proof.* We have $c_2-c_1=b-a\ge1$. Suppose some $k<L$ has $c_{k+1}\le c_k$, and take the smallest such $k$; then $k\ge2$, and with $\varepsilon=\varphi_0/4$ and $x=(2k+1)\varepsilon$ we have $x-2\varepsilon<\pi/2\le x$ by (6.2).

*Case $c_{k+1}<c_k$.* Then $c_k-c_{k+1}\ge1$ and $c_k-c_{k-1}\ge1$ (distinct distances). Adding the two expressions from (6.2),
$$2\le a\,\frac{\cos(x-2\varepsilon)-\cos x}{\cos\varepsilon}=a\,\frac{2\sin(x-\varepsilon)\sin\varepsilon}{\cos\varepsilon}\le2a\tan\varepsilon,$$
so $a\tan(\varphi_0/4)\ge1$. But $a<2$ and (6.1) give $a\tan(\varphi_0/4)<2/\sqrt7<1$, a contradiction.

*Case $c_{k+1}=c_k$.* Then $x=\pi/2$, i.e. $\varphi_0=2\pi/(2k+1)$, and $c_k-c_{k-1}=a\sin(\varphi_0/2)/\cos(\varphi_0/4)=2a\sin(\varphi_0/4)\ge1$ is required. Since $a<2$, this needs $4\sin(\pi/(4k+2))>1$, which fails for $k\ge3$ ($4\sin(\pi/14)\approx0.890$). As $k\ge2$, only $k=2$, i.e. $\varphi_0=2\pi/5$, remains; this is excluded by assumption.

So $c_1<\dots<c_L$ with increments $\ge1$, and the increments are $\le a$ because $\cos((2k+1)\varepsilon)\le\cos\varepsilon$ while $(2k+1)\varepsilon\le\pi/2$. Finally, if $\varphi_0=2\pi/5$, five vertices of type (ii) would use up the total exterior angle $2\pi$, forcing $n=5$. $\square$

The exception is real: for the regular pentagon of side $a=(1+\sqrt5)/2$ one has $c_2=c_3$, and a run of length $3$ or $4$ gives only $D=a+1$.

### 6.2 The chord spectrum

**Proposition 6.5 (chord spectrum).** Let $q_0,\dots,q_L$ be a run with $\varphi_0\ne2\pi/5$. Then every distance of $P$ that is at most $c_L$ is equal to one of $c_1,\dots,c_L$.

*Proof.* A distance $d<c_1=a$ is impossible by Lemma 6.2. If $c_k<d<c_{k+1}$, then $d-c_k\ge1$ and $c_{k+1}-d\ge1$, so $c_{k+1}-c_k\ge2>a$, contradicting Lemma 6.4. $\square$

**Corollary 6.6.** If there is a run of length $L\ge2$ (with $\varphi_0\ne2\pi/5$), every edge of $P$ of length $\ne a$ has length $\ge c_2=b=2a\cos(\varphi_0/2)$. If moreover $u>n/2$, then $\varphi_0\le2\pi/(2u-n-2)$, so every such edge has length $\ge2a-O(1/n^2)$.

*Proof.* An edge of length $e\ne a$ satisfies $e>c_1$; if $e\le c_L$ then $e=c_k$ with $k\ge2$ by Proposition 6.5, and otherwise $e>c_L\ge c_2$. For the second claim: at least $2u-n$ vertices have both edges of length $a$; at most two of them are of type (i), and the rest have exterior angle $\varphi_0$, which sum to at most $2\pi$. Then $b=2a\cos(\varphi_0/2)=2a-O(\varphi_0^2)$. $\square$

Corollary 6.6 improves the edge bound $\ge a+1$ of Lemma 6.2 to about $2a$ when most edges are short. In Theorem 6.9(2) below this moves the threshold from $u\le0.7239n$ to $u\le0.7519n$.

### 6.3 Strips and the direction gap

The following two lemmas bound the perimeter of $P$ (after deleting at most one vertex) using a single shortest edge.

**Lemma 6.7 (hyperbolic strip).** Suppose $1\le a<2$, and let $e=vp$ be an edge of $P$ of length $a$. There is at most one vertex $q_*\in P$ on the perpendicular bisector of $e$, and the remaining set $P'=P\smallsetminus\{q_*\}$ lies in a closed strip parallel to $e$ of width
$$w=D\,\frac{\sqrt{a^2-1}}{a}.$$

*Proof.* Choose coordinates so that $v=(-a/2,0)$, $p=(a/2,0)$, and $P\subset\{y\ge0\}$. Since $P$ is in strictly convex position, the perpendicular bisector $\{x=0\}$ enters $\operatorname{conv}(P)$ at the midpoint of $e$ and meets $\partial\operatorname{conv}(P)$ in at most one further point, giving at most one vertex $q_*\in P\cap\{x=0\}$.

Let $q=(x,y)\in P\smallsetminus\{v,p,q_*\}$. Strict convexity implies $y>0$, and $x\ne0$ implies $|qv|\ne|qp|$, so admissibility gives $\bigl||qv|-|qp|\bigr|\ge1$. If $a=1$, this contradicts the strict triangle inequality $\bigl||qv|-|qp|\bigr|<|vp|=1$; hence $P'=\{v,p\}$ lies on the line $y=0$, a strip of width $0=w$.

Assume now that $1<a<2$, and set $2c=\bigl||qv|-|qp|\bigr|\in[1,a)$. From $|qv|^2-|qp|^2=2ax$ we get $|qv|+|qp|=a|x|/c$, and then
$$2\bigl(x^2+y^2+\tfrac{a^2}4\bigr)=|qv|^2+|qp|^2=\frac{(|qv|+|qp|)^2+(|qv|-|qp|)^2}{2}=\frac{a^2x^2}{2c^2}+2c^2,$$
which rearranges to
$$x^2=c^2+\frac{c^2}{(a/2)^2-c^2}\,y^2.$$
Since $c\ge\tfrac12$ and $c\mapsto c^2/((a/2)^2-c^2)$ is increasing on $(0,a/2)$,
$$x^2\ge\frac14+\frac{y^2}{a^2-1}>\frac{y^2}{a^2-1}.$$
On the other hand, if $x>0$ then $x^2+y^2<(x+a/2)^2+y^2=|qv|^2\le D^2$, and if $x<0$ then $x^2+y^2<(x-a/2)^2+y^2=|qp|^2\le D^2$. Combining $y^2/(a^2-1)<x^2<D^2-y^2$ yields $y^2<D^2(a^2-1)/a^2$, so $0\le y<w$. Thus $P'\subset\{0\le y\le w\}$. $\square$

For a compact convex set $K\subset\mathbb{R}^2$ and a unit vector $u_\theta=(\cos\theta,\sin\theta)$, let $w_K(\theta)=\max_{x,y\in K}\langle x-y,u_\theta\rangle$ denote the width of $K$ in direction $\theta$. By Cauchy's perimeter formula, $\operatorname{Perim}(K)=\int_0^\pi w_K(\theta)\,d\theta$ (where the perimeter of a line segment of length $\ell$ is $2\ell$).

**Lemma 6.8 (perimeter inside a strip).** Let $K\subset\mathbb{R}^2$ be a compact convex set of diameter at most $D$ contained in a strip of width $w\le D$. Put $t=w/D\in[0,1]$ and
$$\Phi(t):=1-t+2\arctan t.$$
Then $\operatorname{Perim}(K)\le 2D\,\Phi(t)$.

*Proof.* Rotate and translate so that $K\subset[0,D]\times[0,w]$ (the width in the $x$-direction is at most $\operatorname{diam}K\le D$). For $\theta\in[0,\pi/2]$ we have both $w_K(\theta)\le D$ and $w_K(\theta)\le D\cos\theta+w\sin\theta$. Setting $\beta=\arctan t\in[0,\pi/4]$,
$$D\cos\theta+w\sin\theta=D\,\frac{\cos(\theta-\beta)}{\cos\beta}\le D\iff\theta\ge 2\beta.$$
The same bound holds on $[\pi/2,\pi]$ with $\theta$ replaced by $\pi-\theta$. Therefore, by Cauchy's formula,
$$\operatorname{Perim}(K)\le 2\left(\int_0^{2\beta}D\,d\theta+\int_{2\beta}^{\pi/2}(D\cos\theta+w\sin\theta)\,d\theta\right)=2D\bigl(2\beta+1-\sin 2\beta+t\cos 2\beta\bigr).$$
Substituting $\sin 2\beta=2t/(1+t^2)$ and $\cos 2\beta=(1-t^2)/(1+t^2)$ gives $1-\sin 2\beta+t\cos 2\beta=1-t$, hence $\operatorname{Perim}(K)\le 2D(1-t+2\arctan t)=2D\,\Phi(t)$. $\square$

Note that $\Phi'(t)=(1-t^2)/(1+t^2)\ge0$ on $[0,1]$, so $\Phi$ increases from $\Phi(0)=1$ to $\Phi(1)=\pi/2$.

**Theorem 6.9 (few shortest edges).** For $a\in(1,2)$ put $t(a)=\sqrt{1-1/a^2}$. Define, for $\rho\in[0,1]$,
$$c_1(\rho):=\min\left(\frac2\pi,\ \inf_{a\in(1,2)}\frac{a+1-\rho}{2\,\Phi(t(a))}\right),\qquad c_2(\rho):=\min\left(\frac2\pi,\ (2-\rho)\,C_0\right),$$
where $C_0:=\inf_{a\in(1,2)}\frac{a}{2\,\Phi(t(a))}=0.400616\ldots$ (attained at $a\approx1.1017$).

1. *(Unconditional in $n$.)* If $n\ge3$ and $u\le\rho n$, then $D\ge c_1(\rho)\,n-\tfrac32$. We have $c_1(\rho)>\tfrac12$ for all $\rho<\rho_1=0.723946\ldots$; in particular,
   - $u\le\tfrac12 n\implies D\ge 0.5794\,n-\tfrac32$,
   - $u\le\tfrac23 n\implies D\ge 0.5204\,n-\tfrac32$,
   - $u\le 0.72\,n\implies D\ge 0.5014\,n-\tfrac32$.
2. *(Using the chord spectrum.)* For every $\rho\in[0.65,1]$, if $u\le\rho n$, then $D\ge c_2(\rho)\,n-O(1)$ (with an absolute implied constant independent of $\rho$). We have $c_2(\rho)>\tfrac12$ for all $\rho<\rho_2=2-1/(2C_0)=0.751921\ldots$; in particular, $u\le 0.75\,n\implies D\ge 0.5007\,n-O(1)$.

*Proof.* If $a\ge2$, Lemma 6.2 gives $D\ge\frac2\pi n\ge\max(c_1(\rho),c_2(\rho))\,n$. Assume now $1\le a<2$. If $a=1$, Lemma 6.7 forces $n\le3$, for which $c_1(\rho)\,n-\tfrac32\le\frac{6}{\pi}-\frac32<1\le D$. Assume therefore $1<a<2$.

Apply Lemma 6.7 to an edge of length $a$ to obtain $P'=P\smallsetminus\{q_*\}$ with $m'=|P'|\in\{n-1,n\}$, and let $K=\operatorname{conv}(P')$. By Lemmas 6.7 and 6.8, $\operatorname{Perim}(K)\le 2D\,\Phi(t(a))$. Every edge of $K$ connects two points of $P$, so by Lemma 6.2 its length is either $a$ or at least $a+1$. Moreover, deleting $q_*$ removes at most two edges of $P$ and introduces at most one new edge, so at most $u+1$ edges of $K$ have length $a$. Let $u'\le\min(m',u+1)$ be the number of edges of $K$ of length $a$. Then $m'-u'\ge\max(0,n-u-2)\ge n-u-2$, so
$$\operatorname{Perim}(K)\ge m'a+(m'-u')\ge (n-1)a+(n-u-2)=n\bigl(a+1-\tfrac un\bigr)-(a+2).$$
Dividing by $2\,\Phi(t(a))$ and using $\sup_{a\in(1,2)}\frac{a+2}{2\Phi(t(a))}=\frac32$ (attained as $a\to1^+$) gives
$$D\ge\frac{a+1-\rho}{2\,\Phi(t(a))}\,n-\frac32\ge c_1(\rho)\,n-\frac32,$$
proving (1).

For (2), let $\rho\in[0.65,1]$. If $u\le 0.6\,n$, then (1) already gives $D\ge c_1(0.6)\,n-\tfrac32\ge 0.544\,n-\tfrac32$, which exceeds $c_2(\rho)\,n-\tfrac32$ because $c_2(\rho)\le c_2(0.65)=1.35\,C_0<0.541$. Assume now $0.6\,n<u\le\rho n$ and $n\ge35$. Then $2u-n-2>0.2\,n-2\ge 5$, so at least $5$ vertices of $P$ have both incident edges of length $a$ and type (ii) in Lemma 6.3. By Lemma 6.4 we must have $\varphi_0\ne 2\pi/5$, and there is a run of length $L\ge2$. Furthermore, $(2u-n-2)\varphi_0<2\pi$, so $\varphi_0<\frac{2\pi}{0.2\,n-2}$.

By Proposition 6.5 (which applies to *every* distance of $P$, not only edges of $P$), every edge of $K=\operatorname{conv}(P')$ of length $\ne a$ has length at least
$$c_2=2a\cos(\varphi_0/2)\ge 2a\left(1-\frac{\varphi_0^2}{8}\right).$$
Hence, with $m'\ge n-1$ and $m'-u'\ge\max(0,n-u-2)$,
$$\operatorname{Perim}(K)\ge m'a+(m'-u')(c_2-a)\ge (n-1)a+(n-u-2)\left(a-\frac{a\varphi_0^2}{4}\right)\ge(2n-u-3)a-\frac{a}{4}(n-u)\varphi_0^2.$$
Dividing by $2\,\Phi(t(a))$ yields
$$D\ge\frac{(2-u/n)a}{2\,\Phi(t(a))}\,n-\frac{3a}{2\,\Phi(t(a))}-\frac{a(n-u)\varphi_0^2}{8\,\Phi(t(a))}\ge(2-\rho)C_0\,n-2-O(1/n),$$
where $\sup_{a\in(1,2)}\frac{3a}{2\Phi(t(a))}<1.93<2$ and $\frac{a(n-u)\varphi_0^2}{8\Phi(t(a))}\le\frac{0.4n}{4}\left(\frac{2\pi}{0.2n-2}\right)^2=O(1/n)$. Absorbing the finitely many values $n<35$ into the $O(1)$ term proves (2). $\square$

When $u$ is large, the strip bound from a single edge no longer beats $n/2$. However, combining strips from several $a$-edges whose directions are well spread still beats $n/2$ for all $u\le n$.

**Proposition 6.10 (intersection of strips).** Let $K\subset\mathbb{R}^2$ be a compact convex set, and let $0\le\alpha_1<\alpha_2<\dots<\alpha_m<\pi$ ($m\ge2$) be angles such that $w_K(\alpha_j)\le w$ for $1\le j\le m$. Set $\alpha_{m+1}:=\alpha_1+\pi$ and $\gamma_j:=\alpha_{j+1}-\alpha_j\in(0,\pi)$ (so $\sum_{j=1}^m\gamma_j=\pi$). Then
$$\operatorname{Perim}(K)\le 2w\sum_{j=1}^m\tan\frac{\gamma_j}{2}.$$

*Proof.* For $\theta\in[\alpha_j,\alpha_{j+1}]$, since $0<\gamma_j<\pi$, the unit vector $u_\theta$ decomposes with non-negative coefficients as
$$u_\theta=\frac{\sin(\alpha_{j+1}-\theta)}{\sin\gamma_j}\,u_{\alpha_j}+\frac{\sin(\theta-\alpha_j)}{\sin\gamma_j}\,u_{\alpha_{j+1}}.$$
Since $w_K(v)=\max_{x,y\in K}\langle x-y,v\rangle$ is sublinear in $v\in\mathbb{R}^2$ and $w_K(\alpha_{m+1})=w_K(\alpha_1)\le w$,
$$w_K(\theta)\le w\,\frac{\sin(\alpha_{j+1}-\theta)+\sin(\theta-\alpha_j)}{\sin\gamma_j}=w\,\frac{\cos\bigl(\theta-\frac{\alpha_j+\alpha_{j+1}}{2}\bigr)}{\cos(\gamma_j/2)}.$$
Integrating over $\theta\in[\alpha_j,\alpha_{j+1}]$ gives $\int_{\alpha_j}^{\alpha_{j+1}}w_K(\theta)\,d\theta\le 2w\tan(\gamma_j/2)$. Summing over $j=1,\dots,m$ and applying Cauchy's formula $\operatorname{Perim}(K)=\int_{\alpha_1}^{\alpha_1+\pi}w_K(\theta)\,d\theta$ completes the proof. $\square$

**Corollary 6.11 (no large direction gap).** Let $\mathcal{A}\subset\mathbb{R}/\pi\mathbb{Z}$ be the set of directions of the edges of $P$ of length $a$, and suppose $\mathcal{A}$ has no open circular gap of length greater than $\gamma_0\in(0,\pi/2)$. Then, with $m_0:=2\lfloor\pi/\gamma_0\rfloor+1$,
$$D\ge\frac{\gamma_0}{\pi\tan(\gamma_0/2)}\,(n-m_0).$$
Note that $\frac{\gamma_0}{\pi\tan(\gamma_0/2)}>\frac12$ for every $\gamma_0\in(0,\pi/2)$. In particular:

- if $\mathcal{A}$ has no gap $>80^\circ$ ($\gamma_0=4\pi/9$), then $m_0=5$ and $D\ge\frac{4}{9\tan 40^\circ}(n-5)\ge 0.5296\,n-2.65$;
- if $\mathcal{A}$ has no gap $>85^\circ$ ($\gamma_0=17\pi/36$), then $m_0=5$ and $D\ge 0.5153\,n-2.58$.

*Proof.* First note that $\frac{\gamma_0}{\pi\tan(\gamma_0/2)}=\frac2\pi\cdot\frac{\gamma_0/2}{\tan(\gamma_0/2)}<\frac2\pi<1$. Hence the inequality holds trivially if $n\le m_0+1$ (the right-hand side is at most $\frac2\pi<1\le D$), and also if $a\ge2$ (by Lemma 6.2, $D\ge\frac2\pi n$). If $a=1$, Lemma 6.7 gives $n\le3\le m_0+1$. Assume therefore $1<a<2$ and $n\ge m_0+2$.

Pick any $\theta_1\in\mathcal{A}$, and greedily choose $\theta_{j+1}$ to be the farthest element of $\mathcal{A}$ in $(\theta_j,\theta_j+\gamma_0]$ (in counterclockwise order on $\mathbb{R}/\pi\mathbb{Z}$), stopping at $m=j$ as soon as $\theta_1+\pi\in(\theta_j,\theta_j+\gamma_0]$. Since $\mathcal{A}$ has no gap $>\gamma_0$, this process terminates with $m\ge2$ edges $e_1,\dots,e_m$ of length $a$ whose circular gaps all satisfy $\gamma_j\le\gamma_0$. By greediness, $\theta_{j+2}-\theta_j>\gamma_0$ for $1\le j\le m-2$, so $\theta_{m-1}-\theta_1\ge\lfloor(m-2)/2\rfloor\gamma_0$. Since the process did not stop at step $m-1$, we have $\theta_1+\pi>\theta_{m-1}+\gamma_0$. Hence $\lfloor m/2\rfloor\gamma_0<\pi$, so $m\le 2\lfloor\pi/\gamma_0\rfloor+1=m_0$.

By Lemma 6.7, deleting at most one vertex $q_{*,j}$ per edge $e_j$ leaves a subset $P^{(m)}\subset P$ of size at least $n-m\ge2$ whose convex hull $K=\operatorname{conv}(P^{(m)})$ satisfies $w_K(\alpha_j)\le w:=D\sqrt{a^2-1}/a$ for the normal angles $\alpha_j=\theta_j+\pi/2\pmod\pi$, which have the same circular gaps $\gamma_j\le\gamma_0$. Since $x\mapsto(\tan x)/x$ is increasing on $(0,\pi/2)$, Proposition 6.10 gives
$$\operatorname{Perim}(K)\le 2w\sum_{j=1}^m\frac{\tan(\gamma_j/2)}{\gamma_j/2}\cdot\frac{\gamma_j}{2}\le 2w\,\frac{\tan(\gamma_0/2)}{\gamma_0/2}\cdot\frac{\pi}{2}=\frac{2\pi\tan(\gamma_0/2)}{\gamma_0}\,D\,\frac{\sqrt{a^2-1}}{a}.$$
On the other hand, $K$ has at least $n-m$ edges (or is a segment of length $\ge a$, with perimeter $\ge2a=(n-m)a$, if $|P^{(m)}|=2$), and every edge of $K$ is a distance of $P$, hence at least $a$ by Lemma 6.2. Thus $\operatorname{Perim}(K)\ge(n-m)a\ge(n-m_0)a$. Combining the two bounds and using $a^2/\sqrt{a^2-1}=\sqrt{a^2-1}+1/\sqrt{a^2-1}\ge2$ (equality at $a=\sqrt2$), we obtain
$$D\ge\frac{\gamma_0}{2\pi\tan(\gamma_0/2)}\cdot\frac{a^2}{\sqrt{a^2-1}}\,(n-m_0)\ge\frac{\gamma_0}{\pi\tan(\gamma_0/2)}\,(n-m_0).\qquad\square$$

### 6.4 Numerical evidence (not a proof)

A convex polygon is determined by its edge vectors, and for every direction the width is half the sum of the absolute projections of the edge vectors. Discretising the edge directions at $1^\circ$, the conditions "$u$ edges of length $a$ with directions in $[-\delta,\delta]$ mod $\pi$, the other edges of total length $\ge(a+1)(n-u)$, closing polygon, all widths $\le D$, and the strip bound of §6.3" become linear constraints, and minimising $D/n$ gives a linear programme (`repro/lp_dir.py`). Its optimum is below $0.5$ only near $a\lesssim1.12$ and $\delta\lesssim10^\circ$. This is **not** a proof: the discretisation and the grid in $u/n$ are coarse, and we have not turned the dual solutions into rational certificates. The programme uses only widths and the strip bound and ignores most of the separation condition; Theorem 6.12 shows that the separation condition rules out these shapes.

### 6.5 The general convex case

**Theorem 6.12.** Let $P$ be an admissible set of $n$ points in strictly convex position. Then
$$D=\operatorname{diam}P\ \ge\ \tfrac54\,C_0\,n-O(1)\ =\ 0.500769\ldots\,n-O(1),$$
with $C_0=0.400616\ldots$ as in Theorem 6.9. The implied constant is absolute but we have not made it explicit.

In particular, Altman's bound $D\ge\lfloor n/2\rfloor$ for convex position is improved by a linear term. (The constant $\tfrac54C_0$ is exactly the value of Theorem 6.9(2) at $u=\tfrac34n$; the new work is the range $u>\tfrac34 n$.)

#### 6.5.1 Reductions

Let $a$ be the shortest edge length and $u$ the number of edges of length $a$.

- If $u\le\frac34n$, Theorem 6.9(2) with $\rho=\frac34$ gives $D\ge\frac54C_0\,n-O(1)$.
- If $a\ge2$, $D\ge\frac2\pi n$ (Lemma 6.2). If $a=1$, $n\le3$ (Lemma 6.7).
- If $1.55\le a<2$: apply Lemma 6.7 to an $a$-edge and Lemma 6.8 to $K=\operatorname{conv}(P\smallsetminus\{q_*\})$. Every edge of $K$ is a distance of $P$, hence $\ge a$, so $\operatorname{Perim}K\ge(n-1)a$ and $D\ge\frac{a}{2\Phi(t(a))}(n-1)\ge0.50298\,(n-1)$ (the function $a\mapsto a/2\Phi(t(a))$ is increasing for $a\ge1.102$; its value at $1.55$ is $0.502981$).

**From now on** $1<a<1.55$, $u>\frac34n$, and $n\ge n_0$ for a suitable absolute $n_0$ (smaller $n$ go into $O(1)$).

#### 6.5.2 Cleaning: every vertex lies on a short edge

Call an edge *long* if its length is $\ne a$ (so $\ge a+1$).

Let $\tilde P\subset P$ be obtained by deleting every vertex whose two edges are both long, and let $\hat P\subset\tilde P$ be obtained by deleting the vertices of type (i) of $\tilde P$ (Lemma 6.3; at most two). Write $\hat n=|\hat P|$, $\hat u$ for the number of $a$-edges of $\hat P$, and $\hat D=\operatorname{diam}\hat P\le D$.

**Lemma 6.13 (cleaning).**

1. $\hat P$ is admissible, in strictly convex position, with shortest edge $a$.
2. Every vertex of $\hat P$ lies on an $a$-edge of $\hat P$, and long edges of $\hat P$ are pairwise non-adjacent. Hence the boundary of $\hat P$ is a cyclic alternation of *runs* (maximal chains of $L\ge1$ consecutive $a$-edges) and single long edges.
3. Every vertex of $\hat P$ with two $a$-edges has exterior angle exactly $\varphi_0$ (the angle of type (ii) for $P$).
4. $\hat u\ge u-2$, $\hat n\le n$, and $\varphi_0<2\pi/(\tfrac n2-4)$; in particular $\varphi_0=O(1/n)$ and the radius $R=a/(2\sin(\varphi_0/2))$ satisfies $R=\Omega(n)$.
5. Every distance of $\hat P$ other than $a$ is $\ge c_2=2a\cos(\varphi_0/2)$; in particular every long edge has length $\ge c_2$.

*Proof.* (1) Subsets of admissible sets are admissible; strict convexity is inherited; an $a$-edge of $P$ has both endpoints kept, so $a$ is still the shortest distance.

(2), first for $\tilde P$. Both endpoints of every $a$-edge of $P$ survive and remain consecutive, so every $a$-edge of $P$ is an edge of $\tilde P$, and every vertex of $\tilde P$ lies on one. Thus $\tilde u\ge u$, and no vertex of $\tilde P$ has two long edges.

(3) for $\tilde P$. Let $v\in\tilde P$ have two $a$-edges in $\tilde P$. Its diagonal is a distance of $P$, so Lemma 6.3 (whose proof only uses Lemmas 6.1–6.2 for $P$) gives exterior angle $2\pi/3$ or $\varphi_0=2\arccos(b/2a)$, with $b$ the unique distance of $P$ in $[a+1,2a)$.

First, $\tilde P$ has $2\tilde u-\tilde n-2\ge2u-n-2>\frac n2-2$ vertices of type (ii), so $\varphi_0<2\pi/(\frac n2-2)=O(1/n)$; deleting at most two type (i) vertices affects at most four neighbours, so more than $\frac n2-6>0$ type (ii) vertices stay untouched, and $b$ remains a distance of every set obtained below.

*Two type (i) vertices $v,v'$ are never adjacent:* otherwise, with neighbours $p_-,v,v',p_{++}$, both $p_-vv'$ and $vv'p_{++}$ are equilateral triangles on the edge $vv'$, with $p_-$ and $p_{++}$ on the same (inner) side, so $p_-=p_{++}$ and $|\tilde P|=3$, a contradiction.

Now delete the type (i) vertices **one at a time**. Let $v$ be one, with neighbours $p_-,p_+$. Then $|p_-p_+|=a$, the two $a$-edges $p_-v,vp_+$ become one $a$-edge $p_-p_+$, and the exterior angles at $p_\pm$ grow by exactly $\pi/3$. If $p_+$ (say) had two $a$-edges, its angle was $\varphi_0$ (it is not of type (i)), so in $\tilde P\smallsetminus\{v\}$ it has two $a$-edges and angle $\varphi_0+\pi/3\notin\{2\pi/3,\varphi_0\}$, contradicting Lemma 6.3 for the admissible set $\tilde P\smallsetminus\{v\}$ (in which $b$ is still realised). Hence $p_\pm$ have one $a$-edge and one long edge after the deletion; in particular a second type (i) vertex cannot be a neighbour of $v$, and the second deletion (if any) is the same. No vertex loses its last $a$-edge. This gives (2) and (3) for $\hat P$, and $\hat u\ge\tilde u-2\ge u-2$.

(4) In $\hat P$ every vertex has one or two $a$-edges, so exactly $2\hat u-\hat n\ge2u-4-n>\frac n2-4$ vertices have two, all with exterior angle $\varphi_0$; the exterior angles sum to $2\pi$.

(5) $\hat P$ has a run of length $\ge2$ and $\varphi_0\ne2\pi/5$, so Proposition 6.5 / Corollary 6.6 apply to $\hat P$. $\square$

#### 6.5.3 Lattices on a circle and chord increments

For a circle $\Gamma$ of radius $R$ and an angle $\theta$, put $z_x=O+R(\cos(\theta+x\varphi_0),\sin(\theta+x\varphi_0))$, $x\in\mathbb Z$ (a *lattice* $\Lambda$ on $\Gamma$). Then $|z_xz_y|=c_{|x-y|}$ with
$$c_k=a\frac{\sin(k\varphi_0/2)}{\sin(\varphi_0/2)},\qquad \delta_k:=c_{k+1}-c_k=a\frac{\cos x_k}{\cos(\varphi_0/4)},\quad x_k=\frac{(2k+1)\varphi_0}{4}.$$
$\delta_k$ is strictly decreasing in $k$ while $x_k\le\pi$. Let $J\ge1$ be the largest $j$ with $\delta_j\ge1$ ($J\ge1$ because $\delta_1=b-a\ge1$). Then $\delta_j\in[1,a]$ for $1\le j\le J$, and
$$J\varphi_0<2x_J\le2\arccos\frac{\cos(\varphi_0/4)}{a}\le2\arccos\frac{\cos(\varphi_0/4)}{1.55}=2\arccos\frac1{1.55}+O(\varphi_0^2)<100^\circ\qquad(1<a<1.55,\ n\ge n_0), \tag{6.3}$$
since $\arccos(1/1.55)=49.82^\circ$ (the $O(\varphi_0^2)$ is taken at $a=1.55$, so it is uniform in $a$).

Every run $\varrho=(q_0,\dots,q_L)$ of $\hat P$ lies on a unique lattice: its vertices are consecutive points $z_x,\dots,z_{x+L}$ of a lattice on the circle $\Gamma_\varrho$ of radius $R$ whose centre lies on the inner side of $q_0q_1$ (for $L\ge2$ by Lemma 6.13(3); for $L=1$ by definition). The centre is then on the inner side of every $a$-edge of the run.

**Lemma 6.14 (increments).** Let $k\ge1$ with $k\varphi_0<\pi$. If $c_k,c_{k+1},c_{k+2}$ are all distances of $\hat P$, then $k\le J$. If $c_1,\dots,c_M$ ($M\ge2$) are all distances of $\hat P$, then $M\le J+1$; in particular $M\varphi_0<100^\circ$ and $\delta_j\in[1,a]$ for $1\le j<M$.

*Proof.* Suppose $k>J$. If $x_k<\pi/2$ then $0<\delta_k<1$, contradicting admissibility. If $x_k\ge\pi/2$, then $x_k<\pi/2+\varphi_0/4$ (as $k\varphi_0<\pi$), so $|\delta_k|\le a\tan(\varphi_0/4)<1$, forcing $\delta_k=0$, i.e. $x_k=\pi/2$; then $\delta_{k+1}=-a\sin(\varphi_0/2)/\cos(\varphi_0/4)\in(-1,0)$, a contradiction.
For the second claim, if $M\ge J+2$ then $c_{J+1},c_{J+2}$ are distances, and $x_{J+1}=x_J+\varphi_0/2<\pi/2$ by (6.3), so $0<\delta_{J+1}<1$, contradicting admissibility. Hence $M\le J+1$, and $\delta_j\in[1,a]$ for $j<M\le J+1$. $\square$

**Lemma 6.15 (spectrum).** If $c_1,\dots,c_M$ are distances of $\hat P$ ($M\ge2$), every distance of $\hat P$ that is $\le c_M$ equals some $c_k$, $k\le M$.

*Proof.* As Proposition 6.5, using $\delta_j\in[1,a]$, $a<2$, for $j<M$ (Lemma 6.14; for $M=2$ use Lemma 6.13(5)). $\square$

**Lemma 6.16 (two-point rigidity).** Let $S$ be a set of consecutive vertices of $\hat P$ lying on a lattice $\Lambda\subset\Gamma$ (centre $O$ on the inner side), such that $c_1,\dots,c_M$ are distances between points of $S$, and let $q_{N-1}q_N$ be an $a$-edge of $S$, $q_{N-1}=z_{N-1}$, $q_N=z_N$. Let $q\in\hat P\smallsetminus\{q_{N-1},q_N\}$ with $|qq_N|\ne|qq_{N-1}|$ and both $\le c_M$. Then $q\in\Lambda$: if $|qq_N|=c_k$ and $|qq_{N-1}|=c_{k+1}$ then $q=z_{N+k}$, and if $|qq_N|=c_{k+1}$, $|qq_{N-1}|=c_k$ then $q=z_{N-1-k}$.

*Proof.* By Lemma 6.15 the two distances are $c_k,c_{k'}$, and $|c_k-c_{k'}|\le a<2\le c_{m+2}-c_m$ forces $|k-k'|=1$. Say $k'=k+1$. The circles $C(q_N,c_k)$ and $C(q_{N-1},c_{k+1})$ meet in at most two points, symmetric about the line $q_{N-1}q_N$. One of them is $z_{N+k}$, which lies on the major arc of $\Gamma$ cut by the chord $q_{N-1}q_N$ (its arc distance from $q_{N-1}$ is $(k+1)\varphi_0\le M\varphi_0<100^\circ$), hence strictly on the inner side. The other is strictly on the outer side, where no vertex of $\hat P$ lies. $\square$

**Lemma 6.17 (missing lattice points).** Let $I\subseteq\{0,1,\dots,N\}$ with $0,N\in I$ and $g=N+1-|I|$. Let $M$ be the largest integer such that $\{1,\dots,M\}\subseteq I-I$. Then $M\ge N-2g$.

*Proof.* If $d=M+1\le N$ is not a difference, then for each of the $N-d+1$ values $x\in\{0,\dots,N-d\}$, $x\notin I$ or $x+d\notin I$. A missing point $m$ serves at most two values ($x=m$, $x=m-d$), so $N-d+1\le2g$, i.e. $M\ge N-2g$. If $M=N$ there is nothing to prove. $\square$

#### 6.5.4 Superruns

Two consecutive runs $\varrho=(\dots,q_L)$ and $\varrho'=(q'_0,q'_1,\dots)$ of $\hat P$, joined by the long edge $q_Lq'_0$, are *glued* if $\Lambda_{\varrho'}=\Lambda_\varrho$ and, with $q_L=z_x$, $q'_0=z_{x+k}$ for some $k\ge2$ with $k\varphi_0<\pi$. A *superrun* is a maximal cyclic interval of runs in which consecutive runs are glued. If all long edges are glued, all of $\hat P$ lies on one circle; otherwise the boundary splits into superruns $S$, each followed by one *end edge* (a long edge that is not glued).

For a superrun $S$ with $s$ runs and $u_S$ $a$-edges, its vertices are $z_{x_0+i}$, $i\in I_S\subseteq\{0,\dots,N\}$, $0,N\in I_S$, where $N=u_S+\sum_{r=1}^{s-1}k_r$ and the $k_r$ are the gaps of its $s-1$ glue edges; the number of missing lattice points is $g=\sum_r(k_r-1)$. (Points of a convex polygon lying on one circle occur in circular order, so the forward positions are distinct and $N\varphi_0<2\pi$.)

Let $M_S$ be the largest $M$ with $c_1,\dots,c_M$ all realised between points of $S$. By Lemma 6.17,
$$M_S\ \ge\ N-2g\ =\ u_S-\textstyle\sum_rk_r+2(s-1). \tag{6.4}$$

**Lemma 6.18 (glue edges).** Each glue edge of $S$ has length $c_{k_r}\ge c_2+(k_r-2)$.

*Proof.* With $q_{L-1},q_L$ the last two points of $\varrho$ and $q'_0,q'_1$ the first two of $\varrho'$ (they exist since runs have length $\ge1$), $c_{k},c_{k+1},c_{k+2}$ are realised as $|q_Lq'_0|,|q_{L-1}q'_0|,|q_{L-1}q'_1|$. By Lemma 6.14, $k_r\le J$, so $\delta_j\ge1$ for $2\le j<k_r$. $\square$

**Lemma 6.19 (end edge).** Let $S$ be a superrun with last $a$-edge $q_{N-1}q_N$ and end edge $e=|q_Nq'|$, where $q',q'_1$ are the first two points of the next run $\varrho'$. Then $e\ge c_{M_S-1}$ (trivial if $M_S\le3$, since $e\ge c_2$).

*Proof.* Let $M=M_S\ge4$; by Lemma 6.14 $M\varphi_0<100^\circ$, so $c_M\le2R\sin50^\circ<1.533R$. Suppose $e<c_{M-1}$. By Lemma 6.15 and Lemma 6.13(5), $e=c_k$ with $2\le k\le M-2$. Put coordinates $q_{N-1}=(-\frac a2,0)$, $q_N=(\frac a2,0)$, $O=(0,y_O)$ with $y_O=\sqrt{R^2-a^2/4}\ge R-\frac{a^2}{4R}$, and $\hat P\subset\{y\ge0\}$.

*Step 1: $q'_1$ is close.* $|q'_1q_N|\le c_k+a<c_{k+2}$, so $|q'_1q_N|\le c_{k+1}\le c_{M-1}$ (Lemma 6.15); and $|q'_1q_{N-1}|\le c_{M-1}+a\le c_M-1+a<c_M+1$, so $|q'_1q_{N-1}|\le c_M$ by Lemma 6.1 (as $c_M$ is a distance). Similarly $|q'q_{N-1}|\le c_k+a<c_{k+2}\le c_M$.

*Case A: $q'$ is not on the perpendicular bisector $\{x=0\}$ of $q_{N-1}q_N$.* By Lemma 6.16, $q'\in\{z_{N+k},z_{N-1-(k-1)}\}$. The second option is a lattice position inside the span of $S$ ($k\le M-2<N$), which contradicts the circular order of $S\cup\{q'\}$; so $q'=z_{N+k}$.

 - *A1: $q'_1\notin\{x=0\}$.* By Step 1 and Lemma 6.16, $q'_1\in\Lambda$, and by $|q'q'_1|=a$ and circular order $q'_1=z_{N+k+1}$. Then the run $\varrho'$ (determined by its first edge and the turning angle $\varphi_0$) lies on $\Lambda$, so $\varrho'$ is glued to $S$ ($2\le k$, $k\varphi_0<100^\circ$), contradicting maximality.
 - *A2: $q'_1=(0,y)$.* Since $q'\in\Gamma$ and $|q'q'_1|=a$, $\bigl||q'_1O|-R\bigr|\le a$. If $y>y_O$ then $|q'_1q_N|>y\ge y_O+R-a\ge2R-a-\frac{a^2}{4R}>1.533R>c_{M-1}$ (as $R=\Omega(n)$), contradicting Step 1. If $y\le y_O$ then $y\le a$ and $|q'_1q_N|\le\frac{\sqrt5}2a<c_2$, so $|q'_1q_N|=|q'_1q_{N-1}|=a$ and $q'_1=(0,\frac{\sqrt3}2a)$. But $q'=z_{N+k}$ ($k\ge2$) has $x$-coordinate $R\sin((k+\frac12)\varphi_0)\ge R\sin(\min(2.5\varphi_0,80^\circ))>2a$ for $n\ge n_0$, so $|q'q'_1|>2a$, a contradiction.

*Case B: $q'=(0,y)$.* By strict convexity $\{x=0\}$ contains at most one vertex on the inner side, so $q'_1\notin\{x=0\}$, and Step 1 with Lemma 6.16 gives $q'_1\in\Lambda\subset\Gamma$; hence $\bigl||q'O|-R\bigr|\le a$. If $y\le y_O$ then $y\le a$ and $e\le\frac{\sqrt5}2a<c_2$, impossible. If $y>y_O$ then $e>y\ge2R-a-\frac{a^2}{4R}>1.533R>c_{M-2}\ge e$, impossible. $\square$

#### 6.5.5 Proof of Theorem 6.12

By §6.5.1 we may assume $1<a<1.55$, $u>\frac34n$, $n\ge n_0$.

*All of $\hat P$ on one circle.* Then Theorem 4 applied to $\hat P$ gives $D\ge\hat D\ge0.7288\,\hat n-3.75\ge0.7288(\frac34n-2)-3.75\ge0.5466\,n-5.21$.

*Otherwise*, every long edge of $\hat P$ is either a glue edge of exactly one superrun or the end edge of exactly one superrun. For a superrun $S$ with $s$ runs, by Lemmas 6.18, 6.19, (6.4) and $\delta_j\ge1$ for $j<M_S$ (Lemma 6.14),
$$u_Sa+\sum_{r=1}^{s-1}c_{k_r}+e_S\ \ge\ u_Sa+\sum_r(c_2+k_r-2)+\bigl(c_2+(N-2g)-3\bigr)=u_S(a+1)+s\,c_2-3.$$
(If $N-2g\le3$ use $e_S\ge c_2$; otherwise $e_S\ge c_{M_S-1}\ge c_2+M_S-3\ge c_2+N-2g-3$.) The left side counts $s$ long edges, and $s\,c_2-3\ge s(c_2-3)$. Summing over all superruns,
$$\operatorname{Perim}\hat P\ \ge\ f(\hat u,\hat n),\qquad f(u,n):=u(a+1)+(n-u)(c_2-3).$$

*Upper bound.* Apply Lemma 6.7 to an $a$-edge of $\hat P$ and Lemma 6.8 to $K=\operatorname{conv}(\hat P\smallsetminus\{q_*\})$: $\operatorname{Perim}K\le2\hat D\,\Phi(t(a))\le2D\,\Phi(t(a))$. Deleting $q_*$, which lies on an $a$-edge of $\hat P$ (Lemma 6.13(2)), shortens the perimeter by $e_1+e_2-e_{12}\le2\min(e_1,e_2)\le2a$. Hence
$$2D\,\Phi(t(a))\ \ge\ f(\hat u,\hat n)-2a.$$

*Case $c_2\le3$.* Then $c_2-3\le0$, and the coefficient $a+4-c_2$ of $u$ in $f$ is positive, so by Lemma 6.13(4)
$$f(\hat u,\hat n)\ge f(u-2,n)\ge f(\tfrac34n,n)-10=n\bigl(\tfrac34a+\tfrac14c_2\bigr)-10\ge\tfrac54an-11$$
(using $c_2\ge2a-\frac a4\varphi_0^2$ and $\varphi_0=O(1/n)$). Therefore $D\ge\frac{5a/4}{2\Phi(t(a))}n-O(1)\ge\frac54C_0\,n-O(1)$.

*Case $c_2>3$.* Then $a>c_2/2>1.5$, and since $c_2-3>0$, $f(\hat u,\hat n)\ge\hat u(a+1)\ge(\frac34n-2)(a+1)$, so $D\ge\frac{\frac34(a+1)}{2\Phi(t(a))}n-O(1)\ge0.6104\,n-O(1)$.

Taking the minimum of $\frac2\pi$, $0.50298$, $0.5466$, $0.6104$ and $\frac54C_0=0.500769\ldots$ proves the theorem. $\square$

#### 6.5.6 Remarks

- The margin over $\frac12$ is small ($0.00077$) and comes entirely from Theorem 6.9(2) at $u=\frac34n$ and from $f(\frac34n,n)=\frac54an$; for $u>\frac34n$ the bound increases with $u$ ($0.5027$ at $u=0.7519n$, $0.5530$ at $u=0.8n$).
- The structural steps (Lemmas 6.16, 6.19) use the separation of distances in an essential way. Width/strip arguments alone (§6.4) do not give more than about $0.500$ for thin shapes.
- $n_0$ and the $O(1)$ are not explicit. Making them explicit needs explicit versions of (6.3), of $R=\Omega(n)$ and of the $O(\varphi_0^2)$ terms; this is routine but not done.

### 6.6 Approaches that did not work

- Crossing two strips at a right angle: at $a=\sqrt2$ this gives exactly $0.5n$, no gain.
- Local numerical minimisation of the diameter over convex polygons: too many local minima; for $n=5$ it did not even find the regular pentagon.
- The chord spectrum alone: runs may have bounded length ($L\approx4$), and then the chords do not reach the opposite chain.
- Perimeter $\le2D$ for thin shapes alone: tends to $0.5n$ as $a\to1$.

## 7. General admissible sets: partial results

*Added in version 1.3.* In this section $P$ is an admissible set of $n$ points with diameter $D$; convex position is **not** assumed. We do not reach the general problem: we prove linear lower bounds for several classes of sets and show where a set with $D=o(n)$ would have to live. For $a\ge1$ let $m(a)$ be the number of pairs of points of $P$ at distance exactly $a$.

### 7.1 Two basic facts

**Lemma 7.1 (hyperbola).** Let $p,q\in P$ with $|pq|=a>1$. Use coordinates $(u,v)$ with $p=(-\frac a2,0)$, $q=(\frac a2,0)$. If $w\in P$ does not lie on the perpendicular bisector $\{u=0\}$ of $pq$, then
$$u^2\ \ge\ \frac14+\frac{v^2}{a^2-1},\qquad\text{in particular}\qquad |v|<\sqrt{a^2-1}\,|u|.$$

*Proof.* If $w\in\{p,q\}$, then $u=\pm\frac a2$, $v=0$ and the claim is clear. Otherwise $|wp|$ and $|wq|$ are two different distances of $P$, so $\bigl||wp|-|wq|\bigr|\ge1$. The points with $\bigl||wp|-|wq|\bigr|\ge1$ are those on or outside the hyperbola with foci $p,q$ and semi-major axis $\frac12$, that is, $4u^2-\frac{4v^2}{a^2-1}\ge1$. The second inequality follows since $u^2>u^2-\frac14\ge\frac{v^2}{a^2-1}$. $\square$

**Lemma 7.2 (neighbours at one distance).** Let $a>1$ and $p\in P$. (a) $p$ has at most $2\pi a$ neighbours at distance $a$. (b) If $1<a<2$, it has at most $3$.

*Proof.* The neighbours lie on the circle of radius $a$ about $p$ and are at least $1$ apart, so consecutive ones are separated by an angle at least $2\arcsin\frac1{2a}\ge\frac1a$; this gives (a). For (b), the distance between two neighbours at angular separation $\varphi\in(0^\circ,180^\circ]$ is the chord $c=2a\sin\frac\varphi2\in[1,2a]$. It is a distance of $P$, so $c=a$ or $|c-a|\ge1$; since $c\ge1>a-1$, either $c=a$ (that is, $\varphi=60^\circ$) or $c\ge a+1$, which forces $\varphi>2\arcsin\frac34>97^\circ$. All chords different from $a$ lie in $[a+1,2a]$, an interval of length $a-1<1$, so they are all equal: every separation is $60^\circ$ or one fixed value $\varphi_1>97^\circ$. Suppose there are four neighbours with cyclic gaps $g_1,\dots,g_4$ (summing to $360^\circ$). No gap exceeds $180^\circ$ (the other three are at least $60^\circ$ each), so each gap is $60^\circ$ or $\varphi_1$. A separation two steps apart is $\min(g_i+g_{i+1},g_{i+2}+g_{i+3})\ge120^\circ$, so it equals $\varphi_1$. Let $j$ be the number of gaps equal to $60^\circ$. $j=4$ gives a total of $240^\circ$. $j=3$ gives gaps $60,60,60,180$, so $\varphi_1=180^\circ$, but the two-step separation $120^\circ$ must also equal $\varphi_1$. $j=2$ gives $\varphi_1=120^\circ$, and in either arrangement some two-step separation is $180^\circ$. $j=1$ gives $\varphi_1=100^\circ$ and a two-step separation $160^\circ$. $j=0$ gives $\varphi_1=90^\circ<97^\circ$. Each case is impossible. $\square$

### 7.2 Many pairs at bounded distance

**Theorem 7.3.**

(a) If $m(1)\ge1$, then $D\ge\frac n2-1$.

(b) If $1<a<2$, then $D\ge0.00186\,m(a)-2$.

(c) For every $a>1$, $m(a)\le343\,a^3(D+a)$.

*Proof.* (a) Let $|pq|=1$ and let $w\in P$ be different from $p$ and $q$. If $|wp|\ne|wq|$, then $\bigl||wp|-|wq|\bigr|\ge1=|pq|$, so equality holds in the triangle inequality and $w$ lies on the line $pq$. Otherwise $w$ lies on the bisector of $pq$. So $P$ lies on two perpendicular lines. An admissible set on a line has at most $D+1$ points, and the intersection point (the midpoint of $pq$, at distance $\frac12$ from $p$) is not in $P$. Hence $n\le2D+2$.

(b), (c). Put $\frac{\theta_0}2=\min\bigl(15^\circ,\arctan\frac1{2\sqrt{a^2-1}}\bigr)$, so that $\theta_0\le30^\circ$ and $\tan\frac{\theta_0}2\le\frac1{2\sqrt{a^2-1}}$. Split the directions (mod $\pi$) into $K=\lceil\pi/\theta_0\rceil$ sectors of width at most $\theta_0$ and fix one; rotate so that it is $[-\frac{\theta_0}2,\frac{\theta_0}2]$. Consider the pairs of length $a$ whose direction lies in this sector, write $m_i=(x_i,y_i)$ for the midpoint of the pair $e_i$ and $\varphi_i$ for its direction, and cut the plane into vertical strips of width $W$; the midpoints meet at most $D/W+1$ of them.

*Step 1: in one strip the midpoints lie in a short interval.* Let $e_i,e_j$ be two of these pairs with midpoints in the same strip, and put $\Delta=m_j-m_i$, so $|\Delta x|\le W$. In the coordinates of Lemma 7.1 for $e_i$, the endpoints of $e_j$ have $u$-coordinates differing by $a\cos(\varphi_j-\varphi_i)>0$, so one of them, $w$, is off the bisector of $e_i$. If $w$ is an endpoint of $e_i$, then $|m_j-m_i|\le a$. Otherwise, writing $w=m_j\pm\frac a2(\cos\varphi_j,\sin\varphi_j)$ and using $|\varphi_i|\le\frac{\theta_0}2$,
$$|u(w)|\le W+|\Delta y|\sin\tfrac{\theta_0}2+\tfrac a2,\qquad |v(w)|\ge|\Delta y|\cos\tfrac{\theta_0}2-W-\tfrac a2 .$$
Lemma 7.1 gives $|v(w)|<\sqrt{a^2-1}\,|u(w)|$, hence
$$|\Delta y|\Bigl(\cos\tfrac{\theta_0}2-\sqrt{a^2-1}\sin\tfrac{\theta_0}2\Bigr)<\bigl(1+\sqrt{a^2-1}\bigr)\bigl(W+\tfrac a2\bigr).$$
By the choice of $\theta_0$ the bracket is at least $\frac12\cos\frac{\theta_0}2\ge\frac12\cos15^\circ$. So all midpoints in the strip have $y$-coordinates in one interval of length $H:=\max\bigl(a,\ 2(1+\sqrt{a^2-1})(W+\frac a2)/\cos15^\circ\bigr)$ (for (b) we use the sharper bracket below), and all endpoints lie in a rectangle of width $W+a$ and height $H+a$.

*Step 2: counting.* The open discs of radius $\frac12$ about the points of $P$ are disjoint, so the rectangle contains at most $N\le\frac4\pi(W+a+1)(H+a+1)$ points. Each point lies in at most $d$ of the pairs in the sector, so the strip contains at most $\frac d2N$ of them.

For (b) take $\theta_0=30^\circ$ (allowed, since $\sqrt{a^2-1}<\sqrt3$), $K=6$, $W=2$ and $d=3$ (Lemma 7.2(b)). The bracket is at least $\cos15^\circ-\sqrt3\sin15^\circ=0.5176\ldots$ and the right side is less than $(1+\sqrt3)\cdot3$, so $H<15.84$ and $N\le\frac4\pi\cdot5\cdot18.84<120$, i.e. $N\le119$. Summing over $D/2+1$ strips and $6$ sectors, $m(a)\le6\cdot\frac32\cdot119\,(\frac D2+1)$, which gives $D\ge\frac{m(a)}{535.5}-2>0.00186\,m(a)-2$.

For (c) take $W=a$. Within one sector each point has degree $d\le4$: its partners lie on two opposite arcs of angular width $\theta_0$ of the circle of radius $a$, and one arc cannot hold three points at mutual distance $\ge1$, because that needs an angular width of at least $4\arcsin\frac1{2a}>\theta_0$ (for $a<1.12$ this holds since $\theta_0=30^\circ$; for $a\ge1.12$ it follows from $\tan(2\arcsin\frac1{2a})>\frac2{\sqrt{4a^2-1}}\ge\frac1{2\sqrt{a^2-1}}\ge\tan\frac{\theta_0}2$). With $a\ge1$ one checks $H\le4.40\,a^2$, so $N\le\frac4\pi\cdot3a\cdot6.40a^2<24.5\,a^3$ and each strip contains at most $49\,a^3$ pairs of the sector. Finally $\frac{\theta_0}2\ge\min(\frac\pi{12},\frac\pi{8a})$ (using $\arctan x\ge\frac\pi4x$ for $x\le1$), so $K\le6a+1\le7a$, and $m(a)\le7a\cdot49a^3(\frac Da+1)=343\,a^3(D+a)$. $\square$

**Corollary 7.4.** Let $A\ge1$ and $\varepsilon>0$. If at least $\varepsilon n$ pairs of $P$ are at distance at most $A$, then $D\ge\frac{\varepsilon n}{343A^4}-A$.

*Proof.* The distances in $[1,A]$ differ by at least $1$, so there are at most $\lfloor A\rfloor$ of them, and some $a\le A$ has $m(a)\ge\varepsilon n/A$. If $a=1$, Theorem 7.3(a) gives $D\ge\frac n2-1$, which is more: on the two lines of its proof each point has at most four neighbours at distance $1$, so $\varepsilon n/A\le m(1)\le2n$, and then $\frac{\varepsilon n}{343A^4}-A\le\frac{2n}{343}-1<\frac n2-1$. Otherwise Theorem 7.3(c) gives $\varepsilon n/A\le343A^3(D+A)$. $\square$

**Corollary 7.5 (where a counterexample would live).** If no two points of $P$ are at distance $1$, then for every $R\ge1$ at most $686\,R^4(D+R)$ points of $P$ have a neighbour at distance at most $R$. So if $D=o(n)$, all but $o(n)$ points have nearest-neighbour distance tending to infinity, at any rate $R=o\bigl((n/D)^{1/4}\bigr)$.

*Proof.* Sum Theorem 7.3(c) over the at most $R$ distances in $[1,R]$ and count two endpoints per pair. $\square$

This narrowing is weak: by Guth–Katz $n/D=O(\log n)$, so it only says that the nearest-neighbour distances exceed a small power of $\log n$, while in a set of diameter $D$ they could be as large as about $D/\sqrt n$.

### 7.3 Product sets

**Theorem 7.6.** Let $X,Y\subset\mathbb R$ be finite, $|X|=k$, $|Y|=\ell$, and let $P\subseteq X\times Y$ be admissible with $|P|=n$.

(a) If $n>2k$ and $n>2\ell$, then $D>\bigl(\frac n{2k}-1\bigr)\bigl(\frac n{2\ell}-1\bigr)$. In particular, if the density $\delta=n/(k\ell)$ is bounded below, $D\gg_\delta n$.

(b) If $P=X\times Y$ with $k,\ell\ge2$, then $D>2\sqrt2\,(k-1)(\ell-1)$.

No spacing condition on $X$ or $Y$ is assumed.

*Proof.* (a) Repeatedly delete every row with fewer than $\frac n{2\ell}$ points (but at least one) and every column with fewer than $\frac n{2k}$ points. Fewer than $\ell\cdot\frac n{2\ell}+k\cdot\frac n{2k}=n$ points are deleted, so a non-empty $P^*\subseteq P$ remains in which every non-empty row has at least $\frac n{2\ell}>1$ points and every non-empty column at least $\frac n{2k}>1$ points (so at least $2$ each). Let $m_X>0$ be the smallest width of a non-empty row of $P^*$ and $m_Y>0$ the smallest height of a non-empty column. Take a row $y^*$ of width $m_X$. Two consecutive points $(x_1,y^*),(x_2,y^*)$ of it satisfy $a:=|x_2-x_1|\le m_X/(\frac n{2\ell}-1)$. The column of $x_1$ has height at least $m_Y$, so it contains a point $(x_1,y')$ with $H:=|y'-y^*|\ge\frac{m_Y}2>0$. In the right triangle $p=(x_1,y^*)$, $q=(x_2,y^*)$, $r=(x_1,y')$ we have $|qr|=\sqrt{H^2+a^2}>H=|pr|$, so $\sqrt{H^2+a^2}\ge H+1$, i.e. $2H\le a^2-1$. Hence $m_Y\le2H<a^2\le m_X^2/(\frac n{2\ell}-1)^2$. By symmetry $m_X<m_Y^2/(\frac n{2k}-1)^2$. Multiplying, $(\frac n{2k}-1)(\frac n{2\ell}-1)<\sqrt{m_Xm_Y}\le D$.

(b) Let $W_X,W_Y$ be the widths of $X$ and $Y$. Use the bottom row and the top point of a column: as above $2W_Y<W_X^2/(k-1)^2$ and $2W_X<W_Y^2/(\ell-1)^2$, so $W_XW_Y>4(k-1)^2(\ell-1)^2$ and $D=\sqrt{W_X^2+W_Y^2}\ge\sqrt{2W_XW_Y}>2\sqrt2(k-1)(\ell-1)$. $\square$

For the scaled $k\times k$ grid, which is admissible with $D\approx4n$, part (b) gives about $2.83n$. Part (a) beats Guth–Katz only when $\delta\gg1/\log n$.

### 7.4 Sparse sets with few directions

Here $s>1$ is the smallest distance of $P$; $s$ may be arbitrarily large.

**Theorem 7.7.** (a) If $m_\parallel$ pairs of $P$ have length $s$ and the same direction, then $m_\parallel<\frac{12}\pi(3D+1)$, i.e. $D>0.0872\,m_\parallel-0.34$.

(b) Let $a\in[s,c_0s]$ with $c_0\ge1$, and let $\theta_0$ be as in the proof of Theorem 7.3. The number of pairs of length $a$ whose direction lies in a fixed sector of width $\theta_0$ is at most $49\,c_0^2(D+a)$.

Neither bound depends on $s$. So if a sparse admissible set has $\varepsilon n$ pairs with lengths in $[s,c_0s]$ whose directions lie in $O(1)$ sectors, then $D\gg_{c_0}\varepsilon n$; this covers, for example, scaled copies of triangular, hexagonal and oblique lattices, and subsets of them that keep $\varepsilon n$ shortest edges.

*Proof.* (a) Rotate the pairs to be horizontal and cut into vertical strips of width $s$ (at most $D/s+1$ of them). In one strip let $e_i$ be the pair whose midpoint is lowest and $e_j$ any other, with $d=|x_j-x_i|\le s$. If $d\ne\frac s2$, the endpoint $w$ of $e_j$ nearer to $x_i$ has $0<|u(w)|=|d-\frac s2|\le\frac s2$; if $d=\frac s2$, the farther endpoint has $|u(w)|=s$. Either way $w$ is off the bisector of $e_i$ and, by Lemma 7.1 (or trivially if $w$ is an endpoint of $e_i$), $0\le y_j-y_i<s\sqrt{s^2-1}<s^2$. So the endpoints in the strip lie in a $2s\times s^2$ rectangle. The discs of radius $\frac s2$ about them are disjoint and lie in a $3s\times(s^2+s)$ rectangle, so there are at most $\frac{12}\pi(s+1)$ endpoints. Each has at most two partners (left and right), so the strip holds at most $\frac{12}\pi(s+1)$ pairs. Summing, $m_\parallel\le\frac{12}\pi(s+1)(\frac Ds+1)=\frac{12}\pi(D+\frac Ds+s+1)<\frac{12}\pi(3D+1)$, using $1<s\le D$.

(b) Repeat the proof of Theorem 7.3(c) with $W=a$, the degree bound $d\le4$ and discs of radius $\frac s2$: the rectangle is at most $(2a+s)\times(H+a+s)\le3a\times6.40a^2$, so it contains at most $\frac4{\pi s^2}\cdot19.2a^3<24.5\,a^3/s^2\le24.5\,c_0^2a$ points and at most $49\,c_0^2a$ pairs of the sector; there are at most $D/a+1$ strips. $\square$

### 7.5 Points on a few parallel lines

**Theorem 7.8.** If $P$ lies on $k$ parallel lines, then

(1) $D\ge c\,n/k^{2/3}-O(k^{1/3})$, and

(2) $D\ge c'\,n/k^{8/13}-O(k^{5/13})$,
with absolute constants $c,c'>0$. No alignment of the points on different lines is assumed.

Since $D\gg n/\log n$ always holds [GK15], (2) adds something only for $k\lesssim(\log n)^{13/8}$.

*Proof.* Make the lines horizontal and fix $h\ge1$. On each line, order the points by $x$; call an interior point $p_t$ *red* if both gaps next to it, $a_{t-1}$ and $a_t$, are at most $\sqrt h$, and *blue* otherwise. A line has at most $D/\sqrt h$ gaps longer than $\sqrt h$, so there are at most $k(2D/\sqrt h+2)$ blue points.

*Claim: if $p_t=(x_t,y_i)$ is red and $r=(x_r,y_j)\in P$ has $|x_r-x_t|\le1$, then $|y_j-y_i|<h$.* If $r$ is on the same line this is clear. Otherwise, since the gaps are at least $1$, $x_r\in[x_{t-1},x_{t+1}]$; say $x_r\in[x_t,x_{t+1}]$, and let $m_t$ be the midpoint of $p_tp_{t+1}$. If $x_r\ne m_t$, then $r$ is off the bisector of $p_tp_{t+1}$; if $a_t=1$, Theorem 7.3(a)'s argument puts $r$ on the line, a contradiction; if $a_t>1$, Lemma 7.1 gives $|y_j-y_i|<a_t|x_r-m_t|\le a_t^2/2\le h/2$. If $x_r=m_t$, then $r$ is off the bisector of $p_{t-1}p_t$ and $|x_r-m_{t-1}|=\frac{a_{t-1}+a_t}2\le\sqrt h$, so in the same way $|y_j-y_i|<a_{t-1}\sqrt h\le h$.

So in each vertical strip of width $1$ (at most $D+1$ strips, taken half-open) the red points have $y$-coordinates in an interval of length less than $h$.

(1) Disc packing gives at most $\frac8\pi(h+1)$ red points per strip, so $n\le2kD/\sqrt h+2k+\frac8\pi(h+1)(D+1)$. Take $h=k^{2/3}$.

(2) Let $A=h^{1/5}$. In a strip with $m_r$ red points, ordered by $y$, fewer than $h/A$ consecutive vertical gaps exceed $A$, so at least $m_r-1-h/A$ consecutive pairs are at distance at most $\sqrt{A^2+1}<A+1$. These pairs are distinct over all strips. If some pair is at distance $1$, Theorem 7.3(a) already gives $D\ge\frac n2-1$. Otherwise Theorem 7.3(c), summed over the at most $A+1$ distances in $(1,A+1)$, bounds their number by $343(A+1)^4(D+A+1)$. Hence the number of red points is $O\bigl(h^{4/5}(D+1)+h\bigr)$, and $n\le2kD/\sqrt h+2k+O(h^{4/5}(D+1)+h)$. Take $h=k^{10/13}$. $\square$

The obstruction to a bound independent of $k$: in a strip of width $1$ and height $h$, red points stacked vertically with horizontal gaps $a\approx\sqrt h$ sit exactly at the right-triangle threshold $2h\le a^2-1$, so the three-point condition along one line cannot by itself bring the count below a power of $h$.

### 7.6 What remains, and approaches that did not work

What is left of the general problem is the case where almost all points have large nearest-neighbour distance and the nearest-neighbour directions are spread out, with no product or few-lines structure. A useful benchmark is the scaled $\sqrt n\times\sqrt n$ grid: it is admissible with $D\approx4n$, yet it has about $n^2\log n$ isosceles triangles and one distance occurs $n^{1+c/\log\log n}$ times. Any tool that does not use the scale ratio $D/n$ explicitly cannot tell $D\approx4n$ from $D=o(n)$.

- Bounding the number $T$ of isosceles triangles by $O(n^2)$: false for the scaled grid ($T\asymp n^2\log n$).
- Incidence bounds from the empty-corridor property of bisectors alone: the property survives scaling, so it cannot bound $D$.
- A Frostman-type condition of exponent $2$: the class is essentially empty (it contradicts Guth–Katz).
- Rich circles plus Theorem 4: only $D\gtrsim\sqrt n$.
- The strip intersection of Lemmas 6.7–6.8 without convexity: the intersection area is $\Theta(D^2)$.
- Lowering the power of $a$ in Theorem 7.3(c): any $a$-dependent form gives at most $D\gtrsim n^{2/(\beta+2)}$, and an $a$-independent form is false for the scaled grid.
- Reflection-symmetric pairs from Roche-Newton's structure theorem [RN16]: for $D=n/\log n$ there are only $(\log n)^3$ pairs, too few for a contradiction.

## 8. Reproduction

All code is in `repro/` and needs Python 3 with NumPy and SymPy. `sh run_all.sh` reproduces Theorem 1 and runs the checks below except `circle_grid.py` and `lp_dir.py`, which are run separately (`lp_dir.py` also needs SciPy and takes about ten seconds); on our machine it took about one minute on four cores.

- `exact_enum.py`: Theorem 1 for $n=4,\dots,7$ in exact arithmetic. Each case $(n,k,D_{\max})$ runs four modes: `masks` (box tests), `count` and `jobs` (the labelled search, split into independent jobs), and `solve` (classes, refinement and Gröbner bases). `run_all.sh` lists the parameters used.
- `check_T9.py`: the 9 surviving classes for $n=7$ are the classes of 7-point subsets of $T_9$.
- `check_exact.py`: the closed forms in Theorem 1, the coordinates of §3.4 and the Gram matrix of §3.3, in exact arithmetic (SymPy).
- `check_theorem4.py`: numerical check of the constants of Theorem 4 and of the inequalities in Steps 2–3 for regular polygons.
- `circle_grid.py`: the search of §5 (`python3 circle_grid.py n Mmax`).
- `lp_dir.py`: the linear programme of §6.4 (`python3 lp_dir.py`); prints the minimum of $D/n$ over a grid of $a$ and $\delta$. Numerical only, not a proof.

*Literature check (2026-11-30).* We read [Br96] in full. We followed the papers citing [Al63] and [Ka81] (OpenAlex) and searched arXiv, erdosproblems.com, formal-conjectures and GitHub. We found no linear bound for points on a circle beyond Altman's, and no statement of $D(7)=D(8)=D(9)$. For version 1.1 we also looked for results in convex position that improve Altman's $\lfloor n/2\rfloor$ for the diameter, even under extra conditions, and found none (for distinct distances alone no linear improvement is possible, since the regular $n$-gon has $\lfloor n/2\rfloor$ of them). We did not see Piepmeyer's thesis [Pi92] or the book of Brass, Moser and Pach; unpublished work cannot be ruled out. For version 1.2 we searched again for linear improvements of Altman's bound for the diameter in convex position (erdosproblems.com, erdosproblemaday.com, conjectures.io, formal-conjectures, arXiv, including the recent [Ho26], which treats a different, higher-dimensional version of the question) and found none. We therefore believe that Theorem 6.12 is new, but we are not certain of it. For version 1.3 we checked erdosproblems.com/100 (2026-11-30; it discusses no special classes of sets), arXiv, the web and surveys, and found no earlier result of the kind in Section 7. We could not see §5.5 of [BMP05] or the full text of [Ka81]; we therefore believe that the results of Section 7 are new, but we are not certain of it.

## References

- [EP100] T. F. Bloom, Erdős Problem #100, https://www.erdosproblems.com/100 (accessed 2026-11-30).
- [Al63] E. Altman, On a problem of P. Erdős, *Amer. Math. Monthly* 70 (1963), no. 2, 148–157.
- [Ba90] G. Baron, On point sets with differences of distances not less than the minimum distance, in E. Hlawka, R. F. Tichy (eds.), *Number-Theoretic Analysis (Vienna, 1988–89)*, Lecture Notes in Math. 1452, Springer, 1990, 1–5.
- [Br96] P. Brass, On the Erdős-diameter of sets, *Discrete Math.* 150 (1996), 415–419.
- [BMP05] P. Brass, W. Moser, J. Pach, *Research Problems in Discrete Geometry*, Springer, New York, 2005 (§5.5 not seen).
- [EF96] P. Erdős, P. Fishburn, Maximum planar sets that determine $k$ distances, *Discrete Math.* 160 (1996), 115–125.
- [GK15] L. Guth, N. H. Katz, On the Erdős distinct distances problem in the plane, *Ann. of Math.* 181 (2015), no. 1, 155–190.
- [Ho26] B. S. Ho, Erdős's diameter conjecture for separated distances fails in high dimensions, arXiv:2604.15305 (2026).
- [Ka81] H.-J. Kanold, Über Punktmengen im $k$-dimensionalen euklidischen Raum, *Abh. Braunschweig. Wiss. Ges.* 32 (1981), 55–65.
- [Pi92] L. Piepmeyer, *Punktmengen mit minimaler Anzahl verschiedener Abstände*, Dissertation, TU Braunschweig, 1992 (not seen; results as reported in [Br96]).
- [RN16] O. Roche-Newton, On sets with few distinct distances, arXiv:1608.02775 (2016).
- [Sh08] M. Shinohara, Uniqueness of maximum planar five-distance sets, *Discrete Math.* 308 (2008), 3048–3055 (includes the classification of 8-point four-distance sets).
- [LW13] W. Lan, X. Wei, Classification of seven-point four-distance sets in the plane, *Math. Notes* 93 (2013), 510–522; Russian original *Mat. Zametki* 93 (2013), no. 4, 492–508.
