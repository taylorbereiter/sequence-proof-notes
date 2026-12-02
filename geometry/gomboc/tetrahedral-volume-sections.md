# An upper bound on the volume of any four-corner hull in a mono-unstable solid

Research directed by Taylor Bereiter, with proof and exact computations by OpenAI Codex. December 2026. External mathematical review is pending.

**Theorem.** In a uniform convex three-dimensional polyhedron with only one strictly unstable vertex, every inscribed tetrahedron occupies strictly less than **16/17** of the volume. More than **1/17** of the solid lies outside the hull of any four of its corners. The result holds for any number of faces or corners and any number of stable faces. The four points can also be interior points of the solid.

This bound follows by testing the full range of positions of a cutting plane's section and the solid's centroid relative to the tetrahedron. The earlier four-plane proof gives a short certificate for the weaker fraction $90/91$. [Four-plane proof](inscribed-tetrahedron-volume.md) · [Certificate for the stronger bound](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-tetrahedral-section-volume.zip)

### The region containing the two sections

Let $T$ be the tetrahedron and put $E=\text{1/16}$. Suppose $\mathrm{vol}(P)/\mathrm{vol}(T)-1\le E$. For a point $x$ of $P$, the sum of the negative parts of its tetrahedral barycentric coordinates is at most $E$, since that sum equals the fractional volume added to $T$ by its convex hull with $x$. Thus $T\subseteq P\subseteq H$, where $H=T+E(T-T)$. The inscribed-simplex centroid bound puts all four barycentric coordinates of the actual volume centroid in $[(1-E)/4,(1+E)/4]$. [Sharp centroid bound](ten-percent-centroid.md)

Take the reference vertices $v_0=(1,1,1),v_1=(1,-1,-1),v_2=(-1,1,-1),v_3=(-1,-1,1)$ and pull the physical points back by the affine map matching the reference tetrahedron to $T$. Number the vertices in decreasing order of their physical distance to the tetrahedron's own centroid. The actual squared distance in reference coordinates is $w^\mathsf T M w$ for a positive definite symmetric matrix $M$. Put $R^2=v_0^\mathsf T Mv_0>0$. The possible positions of the full solid's centroid lie in the octahedron with vertices $\{\pm E e_1,\pm E e_2,\pm E e_3\}$. Indeed, the four barycentric differences sum to zero and each has absolute value at most $E/4$. The extreme points of this slice of a four-dimensional box have two entries of each sign, giving precisely the six stated chart points.

For an index set $S$ and $0<t<1$, cut by the plane on which the sum of the coordinates indexed by $S$ is $t$. Take one corner $i$ of $S$ and another corner $j$ of its complement. For each such pair we include the points

$$
 t v_i+(1-t)v_j+E(v_i-v_k)\quad(k\in S),
 \qquad
 t v_i+(1-t)v_j+E(v_j-v_k)\quad(k\notin S).
$$

Their convex hull contains the full section of $H$. To see this, write the negative mass in the two groups as $a$ and $b$, where $a+b\le E$. The positive masses are then $t+a$ and $1-t+b$. For fixed $a,b$, independently decompose the positive and negative weights in each group into point masses. The resulting point is affine in $a,b$, whose allowed triangle has vertices $(0,0),(E,0),(0,E)$. The zero-excess point is included by choosing $k=i$ or $k=j$. The checker also constructs $H$ from its twelve vertices $(1+E)v_i-Ev_j$, $i\ne j$, and intersects all 24 edges with each candidate plane to verify the containment directly. An exposed vertex of $H$ selects the largest and smallest of four vertex scores. Tying only the top or only the bottom score gives precisely those edges.

### Checking all physical metrics at once

For each plane choose the lowest-numbered tetrahedral corner on each side as a witness. A successful cut places its entire section strictly closer to the actual centroid than both witnesses. For a section point $z$, witness $v$, and possible centroid $g$, define the difference

$$
 (z-g)^\mathsf TM(z-g)-(v-g)^\mathsf TM(v-g).
$$

It is convex in $z$ and affine in $g$. Thus, if a cut fails, one of the finitely listed section points and one of the six possible centroid extremes realize a nonnegative difference for at least one witness. This necessary inequality is linear in the six entries of $M$. Allowing different extremes of the centroid at different cuts enlarges the possible failing set and preserves the implication.

The certificate branches on these finitely many possible failures. The base rows require the stated radii order and $u^\mathsf T M u\ge0$ on a finite list of integer directions. Every leaf exhibits an exact positive rational combination of base and selected failure rows giving $-R^2\ge0$. In total there are 143 branching nodes and 20,378 terminal contradictions. Hence some plane succeeds for every physical metric. The maximum of squared distance on either closed side of $P$ is strictly away from that plane, giving two distinct local maxima. Each is a strictly unstable corner, because the squared distance increases strictly along any incident edge with nonnegative initial derivative.

The geometric certificate also applies when the center is specified independently of density. Its hypotheses in that setting are $T\subseteq P\subseteq T+E(T-T)$ together with the four barycentric inequalities on the specified center.

### Exact reproduction and the coordinate atlas

Extract the archive and run **python -B -S replay.py** with Python 3. The verifier checks all section vertices, all branches and every rational linear identity. It has no numerical solver dependency. To reproduce the separate volume count, run **python -B -S atlas.py PATH-TO-ATLAS 16/17** with the published coordinate ZIP.

Among the 555 integer-coordinate seed solids for the seventeen-edge layouts under consideration after the layout 502 exclusion, the cutoff is met by 23 seeds. These are 0, 1, 2, 17, 18, 19, 30, 31, 311, 312, 313, 314, 315, 316, 317, 318, 319, 351, 352, 475, 486, 490, 610. The volume fractions survive arbitrary invertible affine transformations, so the theorem excludes every affine image of each listed seed from the mono-unstable class. The earlier exhaustive affine-orbit proof already rules out these seed orbits. Other realizations of the labeled layouts need separate analysis. [Coordinate atlas and earlier verification](affine-peak-atlas.md) · [Original coordinate archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-affine-peak-atlas.zip)

There is a larger application preserving the physical orientation and shape of the four chosen corners. At a fixed metric one can use the actual volume excess of each seed and directly compare both side witnesses to every possible section point and centroid above. For **436 of the 555** seed tetrahedra, these integer comparisons prove that every uniform convex polyhedron containing that tetrahedron and having at most the seed's volume has at least two strictly unstable corners. The other corners and faces of the surrounding solid can vary. The smallest tetrahedral volume fraction among these 436 examples is $9996/12965$, about 77.1%, on seed 298. Run **python -B -S seed_neighborhoods.py PATH-TO-ATLAS**. Equal-volume choices of tetrahedron are resolved by the lexicographic order of their listed coordinates.
