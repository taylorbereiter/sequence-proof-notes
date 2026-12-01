# Edge counts for nearly spherical self-righting polyhedra

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let a three-dimensional convex polyhedron contain an interior reference point. Its largest and smallest radial distances about that point have ratio \(K\), and \(T=\log K\). Write \(V,F,E\) for its vertex, facet and edge counts. After translation and scaling the unit ball lies inside the polyhedron, whose vertices have length at most \(K\). The conclusions apply at the physical centroid of a homogeneous solid.

**Theorem.** For a solid with exactly one stable and one unstable equilibrium, both nondegenerate, every \(q>0\) gives

$$E\ \ge\ \frac{\pi^2/2-2}{T}-2+4q\log(2q)-4Tq^2.$$

In particular, along any sequence of these solids with \(K\downarrow1\),

$$\liminf\frac{(K-1)E}{\log^2(1/(K-1))}\ \ge\ 1.$$

There is a separate finite bound obtained by finding several distant directions on the sphere. It is stronger at some moderate radius ratios. The [exact numerical checker](routed_coverage.py) implements both.

| Upper bound on the centered radius ratio | Required edges |
| ---: | ---: |
| 1.001 | 87,244 |
| 1.01 | 4,630 |
| 1.025 | 1,342 |
| 1.0446 | 724 |
| 1.051448 | 620 |
| 1.052 | 614 |
| 1.10 | 302 |
| 1.105 | 288 |
| 1.108 | 280 |
| 1.15 | 196 |
| 1.20 | 146 |
| 1.25 | 116 |
| 1.50 | 58 |
| 1.75 | 38 |
| 2 | 30 |

Two smooth Fourier-phase bodies at \(\beta=1/40\) have centered radius ratio \((11/9)^{1/4}<1.051448\). Every sufficiently close convex polyhedral approximation of either body that satisfies the prize conditions therefore needs at least 620 edges. More generally, a qualifying solid with at most 278 edges must have \(K>1.108\). [Derivation of the Fourier-phase ratio](choosing-smaller-solids.md) · [Smooth examples in Couey's Table 5](https://arxiv.org/html/2604.17120v3#S6.SS2)

## Routing directions to corners

Let \(\sigma\) be uniform probability measure on the unit sphere. Give each direction \(u\) to a vertex \(v\) maximizing \(u\cdot v\), with ties broken by label. Because the unit ball is contained in the solid, \(u\cdot v\ge1\). A vertex \(x\) other than the unique unstable corner has another vertex \(y\) with \(x\cdot y\ge |x|^2\). Otherwise its radial support plane touches only \(x\) and \(x\) is strictly unstable. Choose one such parent for each nonroot. Since \(|y|>|x|\), the choices form a rooted tree. Draw each move as the short spherical arc between the two normalized vertex directions. The scale change along any move controls its angular length \(\ell\) by \(\ell^2\le-2\log\cos\ell\le2\log(|y|/|x|)\). The same assertion holds for the initial move from \(u\) to \(\hat v=v/|v|\), starting at radius one. [Shadow geometry in prior work](https://arxiv.org/abs/2401.17906)

Give a tree edge mass \(m_e\), the fraction of all directions whose route uses it. Put \(A=\int|u-\hat v(u)|^2\,d\sigma\), which is positive for finitely many corners. The cosine of the initial angular distance equals \(1-|u-\hat v|^2/2\). The initial move consumes at least \(|u-\hat v|^2\) of the squared-angle budget \(2T\), by \(-\log(1-b)\ge b\). Hence

$$\sum_e m_e\ell_e^2\le2T-A.$$

There is also a lower bound on average route depth. The angular distance \(\theta\) from a uniform direction to the fixed root satisfies \(\int\theta^2d\sigma=\frac12\int_0^\pi\theta^2\sin\theta\,d\theta=\pi^2/2-2\). The arc lengths of the initial move and the tree edges sum to at least \(\theta\). Cauchy–Schwarz on each route gives \(\theta^2\le 2T(1+\text{depth})\). Therefore \(1+\sum_e m_e\ge(\pi^2/2-2)/(2T)\).

## A signed integral along each edge

Move a point \(p\) along an oriented tree arc at unit speed with tangent \(t\). For a fixed source direction \(u\), the derivative of \(\log|u-p|\) is \(D=-u\cdot t/[2(1-u\cdot p)]\). For any real \(s\), \(D\ge s\) precisely on the cap \(u\cdot(-t+2sp)\ge2s\), up to its measure-zero pole. Its area fraction is \((1-2s/\sqrt{1+4s^2})/2\). Consequently the integral of \(D\) over any set of area fraction \(m\) is bounded above by the integral of its largest \(m\)-fraction,

$$\int_0^m\frac{1-2a}{4\sqrt{a(1-a)}}\,da=\tfrac12\sqrt{m(1-m)}.$$

The derivative is absolutely integrable in \(u\), uniformly in \(p,t\), since \(|D|\le1/|u-p|\) and a chordal cap of radius \(b\le2\) has area fraction \(b^2/4\). The exceptional source directions lying on any of the finitely many arcs have measure zero. Integration and summation along the routed paths now telescope. The average \(\log|u-\mathrm{root}|\) is \(\log2-1/2\), and Jensen's inequality gives \(\int\log|u-\hat v(u)|\,d\sigma\le\tfrac12\log A\). Thus

$$\log(4/(eA))\le\sum_e\ell_e\sqrt{m_e(1-m_e)}
 \le\sqrt{(2T-A)\big(V-1-\sum_e m_e\big)}.$$

For any \(q>0\), twice \(q\) times the square root on the right is at most \(q^2(2T-A)+V-1-\sum m_e\). Minimizing \(2q\log(4/(eA))+q^2A\) over positive \(A\) gives \(2q\log(2q)\), attained at \(A=2/q\). Together with the depth estimate this proves

$$V\ge\frac{\pi^2/2-2}{2T}+2q\log(2q)-2Tq^2.$$

Polarity about the reference point preserves \(K\) and interchanges strictly stable facets with strictly unstable vertices. Applying the bound again gives the same inequality for \(F\). Euler's formula \(E=V+F-2\) proves the theorem. Take \(q=\log(1/T)/(2T)\) to obtain the asymptotic result. For the numerical table with \(0<T<2/e\), the maximizing \(q\) is \((y+2)/(2T)\), where \(y>0\) solves \(T e^{y+1}=y+2\). The optimum value of \(2q\log(2q)-2Tq^2\) is \(y(y+2)/(2T)\).

More generally, if the tree is a forest with \(U\) unstable roots, the assigned root is at least as far from each \(u\) as the nearest of their \(U\) directions. The union of \(U\) chordal caps of radius \(b\) has area fraction at most \(Ub^2/4\). Integrating this distribution bound gives a mean log distance at least \(\log(2/\sqrt U)-1/2\). The same argument without the depth term gives \(V-U\ge 2q\log(2q/U)-2Tq^2\). For example \(U\ge e^{-1/2-TV}/T\) follows by setting \(q=1/(2T)\). This holds for any reference point under the same nondegeneracy convention. Transport of measures along branching networks has a broader mathematical literature. [Devillanova and Solimini, *On the dimension of an irrigable measure*](https://www.numdam.org/item/RSMUP_2007__117__1_0/)

## Several paths and a finite edge count

For each vertex \(x\) the spherical cap \(u\cdot x\ge1\) has area \(1-1/|x|\) in units of \(2\pi\). The caps cover the sphere, whose area in these units is two. Insert parents before children. Write \(D(K)\) for an upper bound on the area added by a single child outside its parent's cap. The earlier note supplies a closed formula and a rational upper enclosure for \(D(K)\). [Single-step area bound](sharp-cap-increment.md)

The following selection uses a connected subtree drawn on the sphere. First follow a route from the direction opposite the root. If it adds \(m\) actual tree edges, it takes \(m+1\) angular steps including the initial support move. Consequently \(m\ge\lceil\pi^2/(2T)\rceil-1\). Discard the initial move and keep the vertex-to-vertex arcs. On every subsequent round pick a direction farthest from the retained network and follow its support assignment and parents up to the first vertex already retained. Again add only the \(m\) new tree arcs. Crossings in the drawing do not identify distinct tree vertices.

If \(L\) bounds the sum of drawn arc lengths, some direction has angular distance at least \(\rho=\min\{\pi/2,2\arctan(\pi/L)\}\) from the network, with the value \(\pi/2\) allowed at \(L=0\). Indeed sweeping a cap of angular radius \(d\le\pi/2\) along an arc of length \(a\) adds at most \(2a\sin d\) in ordinary spherical area. In coordinates along the equator containing the arc, the union is its latitude strip together with two endpoint half-caps. Adding the arcs outwards from the root gives normalized neighborhood area at most \(1-\cos d+(L/\pi)\sin d\). This is below two for \(d<\rho\). Compactness gives the claimed distance. The new route must therefore have \(m\ge\lceil\rho^2/(2T)\rceil-1\). Its retained length is at most \(\sqrt{2Tm}\) by Cauchy–Schwarz.

On a newly retained path put \(s_i=\log |x_i|\) in ascending order toward the root. Its child cap has angular radius \(\delta_i\) with \(\sin^2\delta_i=1-e^{-2s_i}\). The parent cap is larger, so the area of child cap outside parent cap is at most \(\ell_i\sin\delta_i/\pi\) by the sweep bound. Summing over \(m\) edges and using \(\ell_i^2\le2(s_{i+1}-s_i)\) gives a normalized area increase at most

$$\frac{\sqrt{m\int_0^T 2(1-e^{-2s})\,ds}}{\pi}
 =\frac{\sqrt{m(2T-1+K^{-2})}}{\pi}.$$

Here the left-endpoint sum for \(1-e^{-2s}\) is bounded by its integral. If the input \(K\) bounds the true ratio from above, the same inequality holds using that input since the integral is increasing. Compared with using \(D(K)\) for all \(m\) edges, the saving is at least the positive part of \(mD(K)-\sqrt{m(2T-1+K^{-2})}/\pi\). These savings add because the retained tree edges in successive rounds are disjoint. The initial support moves carry no vertex caps. Starting from \(1-1/K+(V-1)D(K)\), subtract the total saving and require the result to be at least two. The polar gives the identical lower bound on \(F\).

The checker minimizes the sum of guaranteed savings over the allowed integer path counts. Each saving is nonnegative and nondecreasing in the number of edges. At a given recursion level, trial values can stop as soon as that saving alone matches the best upper bound already found for the relaxed minimum. All length bins are rounded up, all distance cutoffs are rounded down, and all comparisons are rational. This produces certified bounds applying to every polyhedron under the stated roundness condition.
