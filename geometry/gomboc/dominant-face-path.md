# Which corners can be farthest from a face on the seven-step path?

Research directed by Taylor Bereiter, with mathematical development, computation and exact replay by OpenAI Codex. December 3, 2026. Computational preprint awaiting external review.

**In a seventeen-edge candidate, the corners farthest from the second face along the long face path must touch the resting face or one of the two terminal faces.** This holds when the canonical face tree consists of a seven-step arm and a single-step arm. Number the resting face 0, the long arm 1 through 7, and the short terminal face 8. The distances are perpendicular distances to the plane containing the specified true face.

| Measuring distance from | Every farthest corner belongs to at least one of these faces |
|---|---|
| Face 1 | 6, 7, 8 |
| Face 2 | 0, 7, 8 |
| Face 3 | 0, 1, 8 |

These three conditions hold for every physical corner tree, and for every corner tied for the maximum distance. A designated farthest corner need not be an unstable equilibrium.

The computation also checks the pair consisting of this face tree and a physical corner path with arms of seven and two steps. The starting census has **8,372** such assignments in **521** layouts. For each assignment we test all nine faces. After omitting the corners lying on the measuring face, there are 468,832 possible choices of farthest corner. The polar proofs exclude 37,813 of these choices. In 36 assignments the resting face has only one possible farthest corner. The corresponding counts for faces 1 and 3 are 15 and 21. [Starting census](forced-opposite-triangles.md)

The polar tests by themselves leave at least one farthest corner for every measuring face in every assignment. We then require the actual physical tetrahedron volumes and volume centroid to support the candidate farthest corners of the resting plane. The combined checks exclude **24 complete assignments**, leaving 8,348 in this particular tree pair, before other releases. The minimum edge count remains open. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-dominant-face-opposition.zip)

## The polar test

Place the volume centroid at zero and write the physical wall inequalities as \(q_i\cdot x\le1\). The \(q_i\) are vertices of the polar. Scale all polar vertices by the same factor in the matrix calculations so that the root has norm one. For a measuring face \(h\), a farthest physical corner \(v\) minimizes \(q_h\cdot v\). The ray of direction \(-q_h\) through the polar meets its boundary on every polar face corresponding to such a minimizing \(v\). Write this point as \(-kq_h\). Centroid asymmetry bounds \(1/3\le k\le3\). Indeed the physical minimum of \(q_h\cdot x\) lies in \([-3,-1/3]\), and the boundary scale is the negative reciprocal of this minimum.

Any triangulation of that polar face has a closed triangle \(T\) containing this point. Therefore zero is a convex combination of \(q_h\) and the three vertices of \(T\), with weight \(k/(1+k)\) on \(q_h\). That weight lies in \([1/4,3/4]\), including ties and contacts on a diagonal. The checker introduces four weighted copies of a single Gram matrix, whose sum is that matrix. It enforces this vector balance and the two weight bounds, as well as the polar ascent inequalities. A vector for the foot of the supporting plane of \(T\) encodes equality at all three vertices, support at the other vertices and the centered radius bound. Its scalar product with \(q_h\) is nonpositive. The uniform centroid and the seventeen-edge bound \(R/r<41/2\) supply the scale bounds. [Polar ascent model and radius prerequisites](opposite-contact-triangles.md)

There are 51 verified impossible pairs \((h,T)\). For \(h=2\), for example, all ten triples over \(\{1,3,4,5,6\}\) are impossible. If a farthest corner touched none of faces 0, 7, 8, its entire polar polygon would have vertices in that five-element set. Every triangle in that polygon would then be impossible. The two other rows in the table use the corresponding complete ten-triple tests. The program also tests all triangulations for each polar face in the marked atlas. A corner is excluded as soon as one triangulation has no triangle that could contain the opposite ray.

## Returning to the physical body

Let \(z\) be the perpendicular foot of the actual resting plane, \(x_i\) the physical corners about their volume centroid and \(v\) a remaining candidate farthest from this plane. Necessarily
\[
z\cdot x_v\le z\cdot x_i\quad\text{for all }i,\qquad
3z\cdot x_v\le-|z|^2.
\]
The second inequality follows by applying centroid asymmetry to a corner on the resting plane. In the shared tree model \(z\) is an explicit vector. In the fixed-layout model it is the convex combination of resting-face corners supplied by the existing face-projection blocks. The physical proof enforces uniform tetrahedron volumes and zero first moment using triangulations by genuine corners. Each of its 34 layout-specific certificates has the stated layout, tree, root, stable face and candidate farthest corner. The 4 shared physical certificates exclude 447 marked farthest-corner choices before taking overlaps with these fixed layouts. A complete assignment is removed only when its entire polar candidate list is covered.

Extract the archive and run the command below. The standard-library verifier rebuilds the full candidate lists, checks 1,585 integer positive definite matrices in both pivot orders and compares the exact assignment masks with the included data. The archive includes the prior geometric libraries and the frozen starting census.

    python -B -S replay.py --workers 3
