# Can the same affine deformation give a solid both balance positions?

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. Computational preprint awaiting external mathematical review.

Of the 549 rational, uniform-density, seventeen-edge solids in the [three-volume-test benchmark](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/three-mass-tests-all-layouts.md), **431 cannot attain the prize equilibria under any invertible affine deformation**. The other 118 pass the necessary conditions tested here. Each input represents one affine class in a different layout. Further changes to the geometry within each layout can leave that affine class. The number of newly excluded entire layouts is zero.

| Necessary conditions applied | Corner/face root pairs remaining | Affine classes with no pair |
|---|---:|---:|
| Contact normal and foot in their original polygons, common metric | 49,383 | 0 |
| Individually admissible primal and polar tree polygons, after that contact test | 1,589 | 176 |
| Same polygons with the common-metric contact equation | 1,544 | 178 |
| Individually admissible tree polygons with complementary edge sets, after the original contact test | 152 | 419 |
| Complementary tree polygons with the common-metric contact equation | **138** | **431** |

There are 49,410 initial pairs, ten corners times nine faces for each input. Among the 118 remaining classes, 99 retain one pair, 18 retain two and layout 398's benchmark retains three. A surviving pair has yet to yield the required equilibrium counts for an actual metric. The reduction from 152 to 138 removes the final pair on the representatives of layouts 39, 60, 137, 148, 163, 240, 255, 261, 277, 352, 431 and 597. The root labels and all the survivors appear in the included machine-readable table.

## A necessary condition in arbitrary positive definite metrics

Write \(x_i\) for the vertices measured from the exact volume centroid and \(q_h\) for the polar vectors, normalized by \(q_h\cdot x_i=1\) on face \(h\). An invertible affine deformation induces a symmetric positive definite metric \(M\) on these coordinates and \(M^{-1}\) on the polar coordinates. If \(r\) is the unique unstable corner and \(f\) the unique stable face, they are the farthest vertices on their respective sides. Write

\[
R^2=x_r^TMx_r,\quad Q^2=q_f^TM^{-1}q_f,\quad
p=Mx_r/R^2,\quad z=M^{-1}q_f/Q^2,\quad s=q_f\cdot x_r.
\]

The covector \(p\) lies in the polar facet at \(r\). The point \(z\) lies on the true face \(f\). Their product must be \(p\cdot z=\lambda s\), where \(\lambda=1/(R^2Q^2)\). Cauchy's inequality requires \(\lambda s^2\le1\). The centered inscribed ball has radius \(1/Q\), so \(\lambda\le1\). We use closed intervals throughout. The [seventeen-edge aspect bound](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/seventeen-edge-radius-20-5.md) allows the additional floor \(\lambda\ge4/1681\). Either sign of \(s\), including zero, is covered. [Local contact identity](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/prescribed-corner-face-contacts.md)

For a corner \(i\) at depth \(d\ge1\) in an ascent tree directed to \(r\), the covector also satisfies

\[
p\cdot x_i\ \ge\ -\cos^{\,d+1}\bigl(\pi/(d+1)\bigr).
\]

Work in Euclidean coordinates after applying \(M^{1/2}\). The ascent inequality at each edge bounds the child/parent radius ratio by the cosine of their mutual angle. When \(x_i\) has negative root projection, add its angle to the negative root direction to the \(d\) path angles. Their sum is at least \(\pi\); all cosines are nonnegative. Concavity of \(\log\cos\) bounds their product by the displayed constant. The same argument bounds \(z\cdot q_h\) from below at each polar depth. The calculation uses exact caps \(0,1/8,1/4\) at depths 1, 2 and 3, and slightly larger rational upper bounds on the positive cosine power at each greater depth. These follow from \(\pi>3.14\), the upper Taylor bound \(1-u^2/2+u^4/24\) for cosine, and rounding the resulting power upward to a multiple of \(1/1000\).

For a specified pair of trees the depth bounds clip the two contact polygons by rational half-planes. The smallest and largest values of \(p\cdot z\) occur at pairs of polygon vertices. Every intermediate value is attained because the product of these two polygons is connected. A disjoint interval from the admissible values of \(\lambda s\) excludes this tree pair. The argument also covers one-dimensional polygons and single points.

## Exhaustion and checks

Every slope-generic prize body has complementary primal and dual ascent trees in its true edge graphs. If an incidental slope vanishes in a nondegenerate prize realization, a sufficiently small additional affine deformation preserves the equilibrium counts and removes the incidental ties. This additional deformation stays in exactly the same affine class. The calculation includes all edge-preserving embeddings of the archived 46 ten-corner rooted trees and six nine-face rooted trees. The list of 46 is a conservative prerequisite; later omissions would shorten it. The two trees match when every physical edge occurs in exactly one of them. [Complementary tree theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/shadow-pair.pdf) · [Ten-corner prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/primal-coupled-673.md) · [Nine-face prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/polar-coupled-280.md)

The proof archive includes both standard-Python checkers, all 549 input specifications, the complete list of surviving corner/face pairs, and the three prerequisite archives. Its SHA-256 is `812079471db918971e6752a7dfe6ee34d30241dedf04b77a09854d0c0a2fb602`. [Download the proof and data](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/joint-benchmark-affine-contacts.zip)

Run these commands with standard Python after extraction.

    python -B -S joint-benchmark-contacts.py --complement
    python -B -S joint-benchmark-two-check.py --complement --all

The first program embeds the rooted trees while clipping the contact polygons, then compares the resulting polygons for complementary edge masks. The second intersects pairs of supporting lines in each contact plane, checks all geometric half-planes, and finds admissible tree embeddings for each resulting point. On each tree this enumeration includes all polygon vertices. Extra feasible intersection points in the interior do not change the extreme products. This program numbers the edges in dual order and independently checks every reported surviving corner/face pair. Use its shorter `--complement` invocation to replay just the twelve last-pair failures. All twelve survive the separate tree conditions, and all twelve pair contradictions also hold after removing the aspect-ratio ceiling.

The second program also removes the aspect-ratio ceiling throughout the full benchmark. All 431 affine-class exclusions and all 138 surviving root pairs persist under that weaker hypothesis. The JSON rows have the form `[layout, local_pair_count, complementary_pair_count, surviving_corner_face_pairs]`. Feature labels start at zero. For the earlier stages of the table, run `joint-benchmark-contacts.py --catalog`. The two checkers share the benchmark's rational input coordinates and the routine computing the true volume centroid and supporting planes.
