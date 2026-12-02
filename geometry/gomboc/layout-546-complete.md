# A complete equilibrium exclusion for seventeen-edge layout 546

Research directed by Taylor Bereiter, with proof development, computation and independent certificate replay by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

**Theorem.** No uniform-density convex polyhedron with the face incidences of layout 546 in the seventeen-edge atlas has exactly one stable face, one unstable vertex and no other equilibria, all nondegenerate.

The object has ten corners, four triangular faces, three quadrilaterals and two pentagons. Those counts also occur in layout 519. The two layouts connect their faces differently and therefore require separate proofs. Here every realization of layout 546 is covered, including shapes whose edge lengths, angles and volume centroid differ. [Earlier layout-519 theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/layout-519-complete.md)

## Counting candidate assignments

The nine faces in cyclic vertex order are (0,1,9), (0,3,7,2,1), (0,9,8,3), (1,2,4,9), (2,7,5,6,4), (3,8,7), (5,8,9,6), (4,6,9) and (5,7,8). The only nonidentity relabeling that preserves these incidences swaps the vertex pairs (0,6), (1,4) and (3,5).

A qualifying realization has a spanning tree made of nine physical edges leading toward the unstable corner. The complementary eight edges determine a tree of faces leading to the stable face. The two trees use a common physical center of mass. Enumerating the trees, root candidates and possible geometric contradictions gives the following count. [Complementary-tree theorem](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/shadow-pair.tex)

| Test | Remaining |
|---|---:|
| Spanning trees before either root is chosen | 5,397 trees |
| Tree shapes and angular bounds | 3,602 rooted corner trees, 10,654 assignments including the stable face |
| Previous fan and projection certificates | 1,640 rooted corner trees, 4,756 joint assignments |
| Identify assignments related by relabeling | 2,378 joint cases |
| Require two incoming edges at a resting triangle | 1,950 |
| Dual rule at an unstable corner with three incident edges | 1,097 |
| 190 certificates transferred using verified vertex bijections | 314 |
| Integer certificates on the actual layout | 0 |

A triangle with the resting foot strictly inside has at most one boundary edge on which a physical corner can step uphill toward the other endpoint. At least two edges of the complementary face tree therefore touch its root. The dual assertion applies to a trivalent unstable corner. The verifier removes 428 and 853 cases using these two tests. For each transferred certificate, it independently recovers the marked tree, the actual tetrahedral subdivision and the other signed geometric assumptions. Forty-one of the 190 certificates are already in the authenticated layout-519 archive. This supplement contains the other 149. [Triangular contact proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/72c893a9619db581bc353c75d9c604b3acf1b107/geometry/gomboc/triangular-rest-two-return-walls.md)

## How the local proof works

Each tetrahedral partition computes the first moment of the physical body. A tetrahedron contributes its volume times the average of its four vertices. Normals of the marked faces, the nearest points on those faces and uphill steps of the marked corners must all agree with this same first moment. The integer certificates show that the required scalar-product inequalities contradict these constraints. A certificate conditioned on a resting face covers only that face. A certificate using just the rooted corner tree covers each face still available for that tree. [Common-centroid equations and proof format](https://github.com/taylorbereiter/sequence-proof-notes/blob/e90cd0c9a36be8e73ea2740354cb384e6721a8dc/geometry/gomboc/layout-201-complete.md)

The 314 remaining joint cases are covered by 250 local certificates. Sixty-seven certificates use the rooted corner tree alone, 74 use the tetrahedra from the centroid to the boundary, and 91 couple the nearest face points to one or two decompositions. The remaining 18 add a tetrahedral fan centered at the marked unstable corner to the centroid-based decomposition. Computing each of the last 18 contradictions with integer arithmetic gave 32 or 34 positive matrix blocks per case.

## Reproduction

Extract the layout-546 archive and run `python -B -S replay.py PATH_TO_519_ZIP --workers 2`. The second argument names the unopened layout-519 archive. The checker authenticates it, reruns the upstream certificates, enumerates the trees and requires that every remaining assignment has a valid integer proof. Python 3 with its standard library and assertions enabled is sufficient. [Layout-546 archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-546.zip) · [Required layout-519 archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
