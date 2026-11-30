# Five cardinalities at which a single exchange beats every full lattice disk

Let $D(n)$ be the largest square count achieved by all square-lattice sites inside a disk containing precisely $n$ sites. For each cardinality below a single lattice-point exchange in a circular arrangement gives a point set with strictly more squares than $D(n)$. Two consecutive sizes, 2,144 and 2,145, admit improving exchanges at the same parent center. At 3,218 sites the certified gap is at least two squares. The unrestricted optimum $S(n)$ could be larger than the displayed witness.

| $n$ | Center used for the parent | Removed site | Added site | Parent count | $D(n)$ | Witness count |
| ---: | --- | --- | --- | ---: | ---: | ---: |
| 1,221 | $(5/24,1/24)$ | $(13,15)$ | $(-5,-19)$ | 135,149 | 135,150 | 135,151 |
| 2,144 | $(11/24,8/24)$ | $(-9,-24)$ | $(26,6)$ | 417,088 | 417,088 | 417,089 |
| 2,145 | $(11/24,8/24)$ | $(-22,-13)$ | $(26,6)$ | 417,476 | 417,476 | 417,477 |
| 3,218 | $(9/24,8/24)$ | $(-6,-31)$ | $(5,32)$ | 939,976 | 939,976 | 939,978 |
| 3,342 | $(6/24,0)$ | $(13,30)$ | $(-6,-32)$ | 1,013,850 | 1,013,852 | 1,013,853 |

The parent consists of the $n$ nearest lattice sites to the indicated center. Break equal-distance ties by preferring larger first coordinate and then larger second coordinate. These preferences are realized by shifting the center by $(e,e^2)$ for sufficiently small positive $e$. Every row is an exceptional cardinality in Peter Munn's Conjecture 5.2, which permits a density-zero exceptional set. The frequency of such exceptions remains open. [Kurz, Munn and van der Sanden, Conjectures 5.1–5.2](https://oeis.org/A051602/a051602_2.pdf)

## Exhaustion of the full-disk choices

A nonempty full disk has a positive gap between the farthest included distance and the nearest excluded distance. This holds for a closed disk including its full boundary and for an open disk excluding its full boundary. Its center may be perturbed to a generic center preserving the set. Conversely, every set of $n$ sites having this strict gap is a full disk. Lattice symmetries reduce the center $u$ to the triangle $0\le u_2\le u_1\le 1/2$. For the $n$th distance $r_u$, counting all sites with multiplicity, $|r_u-r_0|\le|u|$. All sites of origin distance strictly below $r_0-\sqrt2$ therefore belong and all sites strictly above $r_0+\sqrt2$ are absent. The program computes $t=r_0^2$ from a finite box whose boundary is beyond $r_0+\sqrt2$, and compares squared radii to $(\sqrt t\pm\sqrt2)^2$ exactly by squaring. Denote the common sites by $C$ and the remaining annular sites by $A$. We must enumerate $k=n-|C|$ selected sites from $A$.

The line where a pair $p,q\in A$ has equal distances meets the triangle in a segment, a point, or the empty set. Along every positive-length segment, compare the squared distance of every other site in $A$ with the common squared distance of $p,q$. Each difference is affine on the segment, and none vanishes identically, since reflection in this bisector sends $p$ to the unique point $q$. The open subintervals between zeros therefore have fixed sets of closer sites. The sweep groups simultaneous zero crossings by their exact rational parameter. Whenever exactly $k-1$ annular sites are closer, selecting those and one of $p,q$ records both strict configurations on the two sides. If the segment lies on the triangle boundary the outside choice is still an actual full disk, obtainable by an arbitrarily small perturbation in the plane. These extra orientations do not affect the maximum.

For completeness, the centers realizing each strict ordering across the selection threshold lie in an open convex order cell, since every included-to-excluded comparison is a strict linear inequality. Every full-disk selection has a representative in the interior of the triangle by its strict gap and lattice symmetries. If the entire triangle has one selection, the generic seed $(1/d,1/d^2)$ detects it. Otherwise every order cell intersecting the open triangle has an interior edge on a pair bisector: a generic path to an interior point of a different cell crosses a single cell edge transversely away from its vertices. Its selection is one of the two just enumerated. The bound $d=4\max_{p\in A}\|p\|_\infty+4$ gives distinct seed distances, as the equality $d^2(|p|^2-|q|^2)=2d(p_1-q_1)+2(p_2-q_2)$ first forces equal squared norms and then equal coordinates. This covers every admissible full disk.

| $n$ | $|C|$ | $|A|$ | Distinct selections scored |
| ---: | ---: | ---: | ---: |
| 1,221 | 1,049 | 356 | 354 |
| 2,144 | 1,901 | 476 | 564 |
| 2,145 | 1,901 | 476 | 561 |
| 3,218 | 2,949 | 572 | 814 |
| 3,342 | 3,061 | 596 | 837 |

The implementation counts every swept selection independently by intersections of four shifted lattice bitboards. Every nondegenerate square has exactly one counterclockwise side direction $(d_x,d_y)$ with $d_x>0,d_y\ge0$, and exactly one starting vertex for this side orientation. Intersect copies shifted by $0$, $d$, the quarter turn $Jd$, and $d+Jd$. A stride larger than four times the coordinate bound prevents row wrap. The parent and exchanged counts are checked separately by completing unordered diagonals, counting each square twice. All predicates, scores and membership tests use integer or rational arithmetic. The standalone checker takes the desired cardinalities as optional command-line arguments. [Reproduce the five finite exceptions](certify_more_disk_exceptions.py)

## Arbitrary boundary selections give the same five maxima

Conjecture 5.1 allows every subset of the sites tied on the outer circle. At each of these five cardinalities the maximum in that larger class also equals $D(n)$. A consecutive cyclic block of tied sites can be selected by a small displacement of center and radius, since a chord strictly separates it from its complement. Empty and full blocks require only a radial change. Thus the extra class only needs attention when at least two sites are retained and at least two are omitted from a tie of at least four sites.

Every such circle is encountered at an intersection of two or more different pair bisectors. During the same sweep, the checker collects all sites equal in distance at the two segment endpoints and at every interior crossing. At a crossing, the sites flipping signs are exactly the additional tied sites. Subtract them from the pre-crossing interior mask. Check all three triangle corners directly to cover vertices where a bisector touches the triangle at a single point. A point on an open triangle edge belongs to a positive-length bisector segment for some tied pair, since each line through such a point either follows the edge or enters the triangle. This accounts for all eligible circles.

For each eligible circle, enumerate every square supported on the common interior and the tied sites, grouping its required boundary vertices into one subset. Interior-only squares are counted by shifted bitboards. A square meeting the boundary is counted once by starting at its least indexed tied site and taking the unique counterclockwise side from that vertex. The optimizer groups the tied sites by their polar angle modulo $\pi/2$. A group contains at most one site in each quadrant. Order the groups by increasing reduced angle. The program checks directly that every square with at least three boundary sites has all of them in a single group. It also checks that each cross-group pair has multiplicity one if its two radial vectors have positive inner product and zero otherwise, with all its remaining sites interior. Every possible pair is tested, including absent pairs.

Within each group all subsets are examined. For a new vertex in quadrant $a$, earlier vertices forming an acute angle lie precisely in quadrants $a$ and $a+1$ modulo four. Thus the four quadrant counts are sufficient to score every cross-group interaction. For each vector of counts retain the greatest accumulated score, adding the exact within-group subset weights and the previously checked cross-group pair weights. Keep exactly $n$ sites. This optimizes over every boundary subset, including very large tie families.

| $n$ | Eligible tied circles | Boundary choices represented | Largest number of tied sites | Maximum with arbitrary ties |
| ---: | ---: | ---: | ---: | ---: |
| 1,221 | 12 | 204 | 8 | 135,150 |
| 2,144 | 28 | 1,369 | 12 | 417,088 |
| 2,145 | 32 | 1,113 | 12 | 417,476 |
| 3,218 | 46 | 1,315,866 | 24 | 939,976 |
| 3,342 | 46 | 471,435,905 | 32 | 1,013,852 |

The number of boundary choices sums the binomial counts over the eligible tied circles, including their consecutive choices. The full-disk and boundary-selection computations took 67 and 51 seconds respectively in the verification run. Both use the Python standard library. A separate triple-circumcenter verifier additionally checked 2,177 arbitrary tied choices over the 806 relevant circles at 1,221 points, giving the same 135,150 maximum. [Arbitrary-boundary checker](certify_boundary_ties.py) · [Earlier triple-circumcenter verifier](https://github.com/taylorbereiter/sequence-proof-notes/blob/9246abdb08e3640af3a178fa290202fa76f8030b/geometry/certify_452.py)
