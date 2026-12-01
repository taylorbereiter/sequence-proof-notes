# Exactly ten ten-vertex layouts have an octagonal face

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2026. Research note awaiting external mathematical review.

**Subsequent result.** The project has excluded every realization of all ten layouts from having one strictly unstable corner. A ten-vertex solid with precisely one such corner therefore has at most seven vertices in any face. [Complete family proof and exact replay](ten-vertex-octagonal-face-family.md)

If a homogeneous ten-vertex convex solid has a unique strictly unstable corner, its largest face has at most eight corners: a nine-corner face would make it a pyramid, already excluded. **At the eight-corner maximum there are exactly ten possible layouts**, without any restriction on the number of stable faces. Three have seventeen edges, three have eighteen edges, and four have nineteen edges. The archive gives integer coordinates for a full-dimensional convex realization of every layout. These examples certify the face incidences. Their equilibria are unrestricted. [Pyramid exclusion](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/pyramids-through-nine-sides.md)

## Four triangulated caps suffice

Write $A,B$ for the two vertices outside the octagonal face. Their joining segment is a true edge. Indeed, measure height above the face. If the two heights differ, the lower positive vertex has some strictly higher neighbor, since the local edge directions generate its tangent cone. Its only possible higher neighbor is the other positive vertex. If their heights are equal, the exposed top face is exactly their segment.

Any other facet meets the octagonal face in at most an edge. Thus outside the base every triangular facet has either a base edge and one exterior vertex, or both exterior vertices and one base vertex. A nontriangular facet must be a quadrilateral with opposite edges $AB$ and one base edge. At most two such quadrilaterals occur because only two faces contain $AB$. Triangulate any such quadrilaterals without adding vertices.

The result has one triangle above every rim edge: label that edge by its exterior vertex, $A$ or $B$. The two triangles containing $AB$ have distinct third rim corners. The cyclic list of edges incident to $A$, with neighbor $B$ deleted, gives one path along the rim between those two corners. The corresponding list at $B$ supplies the complementary path. Each path contains at least one rim edge because an actual corner has at least three neighbors; in particular $A$ and $B$ each have at least two different rim neighbors. The lengths are therefore $m$ and $8-m$. Reversing or rotating the rim and exchanging the two exterior labels leaves exactly four triangulated templates, $1\le m\le4$.

To recover an original quadrilateral at an end of a path, merge its transition triangle on $AB$ with one adjacent rim-edge triangle by deleting their common spoke. Each of the two transitions admits either of these deletions or no deletion. The enumeration keeps three-connected graphs and rejects a merged side facet containing three distinct base vertices. It quotients by every rim rotation, rim reversal and exterior swap. This covers every possible polyhedron by the preceding argument. For sufficiency, the checker independently takes supporting planes of the integer coordinates, verifies that every point is a true vertex, computes all edges, and compares the resulting ten different graphs against the entire enumerated list.

## A volume constraint shared by all ten layouts

For a physical realization and a corner $h$, triangulate its boundary faces away from $h$ and cone to $h$. Define $w_{hi}$, for $i\ne h$, as the fraction of the solid volume belonging to tetrahedra of that fan which contain $i$. Every tetrahedron contains $A$ or $B$, since the other eight corners are coplanar. For every base corner $h$ this gives

$$0\le w_{hA}+w_{hB}-1\le1.$$

Choose the positive heights $H_A,H_B$ above the base. Write $d$ for the height of the volume centroid. Computing the height of a tetrahedron centroid in each fan gives

$$4d=H_Aw_{hA}+H_Bw_{hB}=H_A+H_Bw_{AB}=H_B+H_Aw_{BA}.$$

Thus $w_{hB}\ge w_{AB}$ and $w_{hA}\ge w_{BA}$. If $H_A\ge H_B$, then

$$w_{AB}\ \le\ w_{hA}+w_{hB}-1\ \le\ w_{BA}.$$

Indeed the first equality gives $H_A(1-w_{hA})=H_B(w_{hB}-w_{AB})$, and the second gives $H_B(1-w_{hB})=H_A(w_{hA}-w_{BA})$. The reverse height order exchanges $A$ and $B$. These equations hold for any choice of the individual fans. Multiplying the nonnegative scalar differences by the vertex Gram matrix yields positive semidefinite constraints on all ten layouts.

Extract the 12,415-byte archive and run `python -B -S e17dual_octagon_layout_check.py` to reproduce the enumeration and all ten coordinate verifications. Its SHA-256 is `b1126fb8c1c4df77b28089cc67d7549248c4bf5d160b3cbecb57447b9b88f1c8`. [Integer realizations, proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-octagonal-layouts.zip)
