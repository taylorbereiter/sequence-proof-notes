# A seventeen-edge family with a pentagonal face always has two unstable corners

Research directed by Taylor Bereiter, with proof development and computation by OpenAI Codex. December 2, 2026. External mathematical review is pending.

**Every uniformly filled convex polyhedron with the face incidences below, a centrally symmetric hexagon and two parallelogram faces has at least two strictly unstable corners.** The pentagon is unrestricted. The theorem allows arbitrary lengths, angles and aspect ratios and assumes nothing about stable faces. A strictly unstable corner is one at which the supporting plane perpendicular to the line from the center of mass touches only that corner.

The ten corner labels are 0 through 9. In layout 173 the face cycles are

    081   187   098   017329   4578   4896   269   23546   375

These conditions describe actual solids. In label order, one example has integer coordinates

    (-7,0,8) (-6,0,8) (0,0,0) (1,0,0) (5,3,0)
    (4,1,0)  (0,1,0)  (-1,0,4) (0,2,4) (-5,0,4).

Together with the earlier classifications, this leaves **ten layouts** in which a 17-edge prize solid can have at most one nontriangular face lacking half-turn symmetry. They are 136, 235, 298, 299, 300, 377, 398, 450, 468 and 501. Each has just one outstanding choice for the exceptional face. The unrestricted census still contains 556 layouts, including unrestricted realizations of 173. [Face classification and earlier metric proof](one-exception-volume-classification.md) · [Five exclusions from planar projections](prismatoid-ten-corner-outline.md) · [Unrestricted census](small-face-seventeen.md)

## Volume and metric constraints

Suppose the solid has a unique strictly unstable corner $a$. Every farthest corner is strictly unstable, so $a$ is strictly farther from the volume centroid than any other corner. Express the positions relative to corner zero as $A t_i$. The midpoint equalities on the three constrained faces give five scalar coordinates in $t_i$. The signed volumes of all tetrahedra are linear in the three-column minors of $A$. The planar face equations reduce these ten minors to five coordinates. All ordered triples in cyclic order on a face have strictly oriented volume against every off-face corner, after choosing the global orientation.

The verifier supplies five independent rays satisfying all the resulting supporting inequalities. For each ray it finds an original strict inequality vanishing on the other four and positive on that ray. Consequently the true minor vector is a linear combination of these rays with strictly positive coefficients. Triangulate each face away from corner zero and cone it to zero. Its tetrahedron volumes, and all facet heights of corners, are linear in those same coefficients. The height of the mass centroid above each facet is the volume-weighted mean of the four-corner average heights in the tetrahedra. The explicit quadratic coefficient test in the earlier proof therefore bounds the opposite support distances for each possible peak. [Full volume and Gram equations](one-exception-volume-classification.md#recovering-the-true-centroid-from-signed-volumes)

The rows of the metric proof use the five multiples of a single position Gram matrix by the respective positive ray coefficients. They include the exact volume-centroid identity and the alternating cofactor identity on every set of four of the five physical columns. They also express positivity of distances between distinct corners, strict maximality of the peak radius and nonnegativity of selected squared lengths. The verifier uses these conditions only as necessary conditions on the physical geometry.

## Covering all uphill trees

With the centroid at zero, let $b_a$ be the maximum, over supporting facet inequalities $q_f\cdot x\le1$, of $-q_f\cdot a$. The opposite point $-a/b_a$ is on a facet attaining that maximum. Some vertex $w$ of that facet satisfies $a\cdot w\le-|a|^2/b_a$. At any corner $x\ne a$, some neighbor $y$ satisfies $x\cdot(y-x)\ge0$, since the incident edge rays generate its tangent cone. Each move strictly increases the endpoint radius. From any starting vertex, including $w$, the chosen neighbors therefore give a path ending at $a$. The choices at all vertices form a tree.

An uphill step with angular turn $\theta$ increases the radius by a factor of at least $1/\cos\theta$. Jensen's inequality on the path from the opposite point to $a$ gives $b_a\ge\sec^{10}(\pi/10)>1.651$. The verifier discards starting facets only when their ratio at $a$ is certified at most 1.651. For each peak the corresponding upper bound $b\ge b_a$ gives the weaker virtual start $-a/b$, which is still uphill to $w$. If $b\cos^j(\pi/j)<1$ for $j\ge3$, at least $j+1$ steps are required. Enumerating these simple edge paths gives the first data row below. [Angular and support proof](centered-asymmetry.md)

| Peak | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Initial paths | 482 | 482 | 400 | 400 | 446 | 250 | 207 | 190 | 308 | 153 |
| Upper bound on opposite-support ratio | 5/2 | 5/2 | 14/5 | 14/5 | 3 | 5/2 | 7/3 | 5/2 | 3 | 7/3 |
| Integer contradictions used | 109 | 109 | 100 | 100 | 202 | 115 | 72 | 72 | 134 | 54 |

For each candidate path, the verifier checks its suffixes, then the complete path with its virtual start. A suffix certificate drops the start comparison. For every path still possible, the verifier adds a parent edge at each remaining vertex, examining every neighbor that would avoid a directed cycle. Whenever two installed branches already have a common ancestor it adds the established angular lower bound on their dot product at their tree distance. This is valid before assigning parents to the rest of the tree. An integer certificate is a weighted sum of the necessary rows equal to zero in every coordinate, with all inequality weights nonnegative and at least one strict inequality weighted positively. Such a partial tree is impossible together with all its completions. The verifier finds zero surviving complete trees. [Angular bounds for two branches](shallow-hull-volume.md)

Extract the archive and run `python -B -S check_marked_pentagon.py` with assertions enabled. The standard-library verifier reconstructs the integer example's convex hull, checks the five-ray volume argument, enumerates all 3,318 initial paths, and replays all 1,067 integer contradictions. [Proof data and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-marked-pentagon.zip)
