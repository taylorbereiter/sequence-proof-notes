# A 73% symmetry test for seventeen-edge Gömböcedra

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational research preprint awaiting external mathematical review.

**Suppose a uniform convex solid fits between a centrally symmetric convex body and a concentric copy scaled to 73% in every length. In every direction, the larger distance from the solid's center of mass to a supporting plane is less than 1.933 times the distance to the opposite parallel supporting plane.** The center of mass may differ from the common center of the two reference bodies. This is a theorem about all full-dimensional convex solids in three dimensions.

The project's earlier equilibrium theorem requires a ratio **greater than 1.933** somewhere on any homogeneous seventeen-edge polyhedron with exactly one stable and one unstable equilibrium. Together these results exclude every seventeen-edge polyhedron in the 73% family, including every invertible affine image. The earlier unknown-center test used 77.9%. An explicit polyhedron below shows that at 72% the same bound on the support ratio can already fail. Its equilibrium counts are immaterial to this sharpness comparison. [Seventeen-edge asymmetry theorem and earlier comparison](centered-asymmetry.md)

## Reducing the three-dimensional comparison to section areas

Fix a point $o$ as the origin and write $t=73/100$. Existence of a symmetric $K$ with $tK\subseteq P\subseteq K$ is equivalent to $-tP\subseteq P$. In the forward direction use $-tP\subseteq tK$; in the reverse direction take $K=\operatorname{conv}(P\cup(-P))$. The contracted-reflection inclusion puts the origin in the interior of the full-dimensional $P$.

Normalize an arbitrary axial coordinate $x$ so its support interval on $P$ is $[0,1]$. Write $c$ for the coordinate of the old origin, and $d=(1+t)c$. The contracted reflection sends height $x$ to $d-tx$. Applying this at both support endpoints gives $t\le d\le1$.

Let $f(x)$ be the square root of the area of the section at height $x$. The section at a convex combination of two heights contains the corresponding Minkowski combination of the two sections. The planar Brunn–Minkowski inequality therefore gives concavity of $f$. The reflection inclusion gives $f(d-tx)\ge t f(x)$. These two conditions characterize the possible section functions in this one-direction problem: a nonnegative concave $f$ describes a convex body made of concentric square sections of side $f(x)$; the reflected inclusion then holds exactly when the displayed scalar inequalities hold. The longitudinal centroid is

$$g=\frac{\int_0^1 x f(x)^2\,dx}{\int_0^1 f(x)^2\,dx}.$$

It suffices to prove $g<H=1933/2933$. Reversing the axis gives the other inequality and hence the claimed upper bound on both opposite support ratios.

## Certifying every section function

The checker partitions the entire interval of possible $d$ into 43 closed rational subintervals, with disjoint interiors. In each interval $[a,b]$ choose the recorded grid size $N$ and sample $u_i=f(i/N)$, $0\le i\le N$. Nonnegativity of $u_i$ and concavity of their consecutive differences give linear inequalities. Additional inequalities retain the reflected inclusion even between sample points. In grid units put $L=Na-ti$, $U=Nb-ti$ and $j=\lfloor L\rfloor$. If $j\ge1$, the extrapolated secant from $j-1$ to $j$ is above $f$ for all arguments to its right. Since all $u_i$ are nonnegative, this yields

$$t u_i\;\le\;(1+U-j)u_j-(L-j)u_{j-1}.$$

The analogous extrapolation from the right uses $k=\lceil U\rceil<N$ and gives $t u_i\le(1+k-L)u_k-(k-U)u_{k+1}$. All these rows are necessary for the actual $f$, regardless of where $d$ lies in the interval. Write them as $r_j(u)\ge0$.

The checker constructs a homogeneous quadratic upper bound $Q(u)$ for $\int_0^1(x-H) f(x)^2\,dx$. On each portion to the left of $H$, replace $f$ by the chord joining the two adjacent samples. The chord is nonnegative and lies below $f$, while $x-H\le0$. On each portion to the right, extrapolate the secant from the preceding grid interval. This line lies above $f\ge0$. Its square therefore bounds $f^2$ from above where $x-H\ge0$. Splitting the cell containing $H$ treats both signs. Every resulting integrand is a cubic, and Simpson's formula integrates it exactly.

For each subinterval the supplied integers give nonnegative rational weights $w_{jk}$ such that **every coefficient** of the quadratic polynomial

$$Q(u)+\sum_{j,k} w_{jk}\,r_j(u)r_k(u)$$

is strictly negative in the monomials $u_i u_l$, $i\le l$. The conclusion follows because all sampled radii are nonnegative and a full-dimensional solid has a positive radius at every interior height. The replay checks 6,314 nonzero weights across grids of sizes 8, 12, 16, 20 and 24, verifies the endpoints of the interval cover, and uses exact rational arithmetic for every coefficient. The largest adjusted coefficient over all cells is $-183738521/800000000000000$.

## Why 72% cannot imply this support bound for all solids

Take a convex solid with concentric, axis-aligned square sections at these axial coordinates and half-widths. Interpolate the half-width linearly between successive rows.

| Axial coordinate | Square half-width |
|---:|---:|
| $-25/18$ | $0$ |
| $-18/25$ | $1899/3125$ |
| $-66/125$ | $39/50$ |
| $7/15$ | $43/36$ |
| $11/15$ | $13/12$ |
| $1$ | $211/250$ |

The resulting half-width is concave. For $t=18/25$ the reflected and contracted square at each breakpoint fits into its partner section at the reflected height. Convexity gives $-tP\subseteq P$ for the entire polyhedron. Integrating its piecewise quadratic section area gives axial centroid $162018460801253/871164926953500$. Its ratio of opposite axial support distances is $4115909244710009/2127439398456741>1933/1000$. Thus 72% and 73% bracket the best universal inclusion threshold for this particular support-ratio test. The example places no upper bound on the range of other possible equilibrium obstructions.

## Reproduce

Extract the archive and run `python -B -S e17dual_asym_section_check.py` with standard Python 3.10 or later and assertions enabled. This command verifies the 73% upper bound and the 72% counterexample. The optional discovery programs record how the certificates were found. The scalar bounds and hull example for the prior seventeen-edge equilibrium theorem can be checked with the included `check_centered_asymmetry.py`. The archive's SHA-256 digest is `b01cd899581e8a2800120624f4f53548eaea7667dee3e99ad478f02404373b17`. [Standalone proof and certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventy-three-percent-symmetry.zip)
