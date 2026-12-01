# A cube joined to a triangular prism cannot give a seventeen-edge Gömböc

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Imagine joining a cube and a triangular prism along a quadrilateral face, then removing that common face. The resulting boundary has two triangles, seven quadrilaterals, ten corners and seventeen edges. **Every convex polyhedron with these face connections and uniform density fails to have exactly one stable resting face and one unstable balancing corner when all equilibria are nondegenerate.** The result covers every choice of coordinates realizing the connections. The four corners where the pieces originally met may even cease to be coplanar.

![Planar diagram and a convex realization of the same layout, with the two triangular faces in amber and the three edges joining them in red.](prism-cube-layout.png)

Among the fourteen layouts with two triangle faces and seven quadrilateral faces, five have triangles sharing at least one vertex. In the other nine layouts, the triangles are disjoint. Just one, atlas layout 620, has three edges joining one triangle to the other. The accompanying counter identifies it from the atlas and checks the face cycles directly against those of the prism and cube. [Layout identification checker](check_prism_cube_layout.py)

In a qualifying generic realization, choosing the outgoing edge with the greatest positive radial slope at each nonroot corner determines a pair of compatible trees on the corners and the faces. The proof checks all 6,061 spanning trees. After the earlier tests, 2,176 rooted placements remain, giving 6,464 choices when the stable face is specified. The calculation eliminates these choices using 483 local certificates and 16,450 positive definite integer matrix checks, in addition to the shared prerequisites.

The final two choices were excluded by combining two tetrahedral partitions of the same solid with the nearest points of its faces. Suppose a directed step in the face tree crosses an edge from face $F$ to face $G$. Let $s$ be the perpendicular projection of the centroid onto the line through that edge, with the centroid taken as the origin. For every point $w$ of $F$ one has $s\cdot w\ge |s|^2$, and for every point of $G$ one has $s\cdot w\le |s|^2$. If both endpoints of the edge are excluded as minima of $F$, then $s$ itself is the nearest point. The proof archive derives these inequalities, connects them with the possible uphill edge directions at a corner, and checks the two final contradictions using integer arithmetic.

An independent enumeration tries three possible locations of the nearest point on each of eight assigned edges. It recovers 24 and 66 admissible patterns for the two final choices, respectively. The exact contradictions use 21 and 20 positive definite matrices. Run `python -B -S check_prism_cube_minima.py PATH_TO_EXTRACTED_ARCHIVE` to reproduce this comparison. [Independent check of the two final choices](check_prism_cube_minima.py)

Extract the archive and run `python -B -S check_filtered_map.py`. To identify the layout by the elementary face-count test, run `python -B -S check_prism_cube_layout.py e17dual_setup.json` with the separate layout checker and the atlas file from the archive. The archive is 32,093,034 bytes and its SHA-256 is `1db77e3b6d3cd107b182a75c9936a51d30fcdd01705968741c636a33dc461980`. [Complete proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-620-exclusion.zip)

## One or two edges must join disjoint triangles

**Suppose a qualifying seventeen-edge solid has two triangular and seven quadrilateral faces, and its triangular faces have disjoint vertex sets. Exactly one or two edges must join the two triangles.** Among the nine layouts with disjoint triangles, one has zero connecting edges, four have one, three have two, and one has three. The cube–prism result eliminates the case of three. A separate proof eliminates the unique case of zero, atlas layout 593. [Atlas enumeration](check_prism_cube_layout.py)

For layout 593 the checker inspects all 6,000 spanning trees. After the shared exclusions, 1,840 rooted vertex placements admit 5,164 choices including the stable face. The archive checks 404 local certificates and 12,673 positive definite integer matrices before its shared prerequisites. The final two marked choices each use two tetrahedral partitions, with 19 and 20 matrices respectively. Extract the 33,441,321-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `595109b7bfe0d219c42ec09e742fe586355fb688e650f65255ab3b169953d486`. [Layout 593 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-593-exclusion.zip)

## At most one corner can have five incident edges

**A qualifying seventeen-edge solid with two triangular faces and seven quadrilateral faces can have at most one corner where five edges meet.** This also applies when the two triangular faces meet. Of the fourteen layouts, eight have no such corners, five have one, and only layout 567 has two. Its full geometric exclusion proves the claim. [Combinatorial census](check_prism_cube_layout.py)

The proof checks all 5,576 spanning trees of layout 567. Following the preliminary exclusions, there are 1,328 rooted vertex placements and 3,796 choices counting the stable face. The checker verifies 599 distinct local certificates and 19,908 positive definite integer matrices before the shared prerequisites. Extract the 32,884,894-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `f541505873384f1f918944d770d9dd63244214a9e4c0bb5c6b9ab8e5ce3db02d`. [Layout 567 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-567-exclusion.zip)

## Every triangular face needs a corner with at least four edges

**Suppose a uniform-density polyhedron with two triangular and seven quadrilateral faces has exactly one stable face, one unstable corner and only nondegenerate equilibria. Each of its triangles must contain a corner at which at least four edges meet.** Of the fourteen layouts with these face sizes, only layout 562 has a triangle where all three corners have degree three. Its full geometric exclusion proves the claim. [Triangular face census](check_prism_cube_layout.py)

This rules out a simple construction. Start with any convex polyhedron and clip off one corner where three edges meet, with the cutting plane meeting those three edges in their interiors and leaving every other vertex intact. The new face is a triangle. At each of its corners, two new edges meet the surviving portion of one original edge. Thus the operation cannot produce a qualifying solid with this list of face sizes.

For layout 562 the checker enumerates all 5,111 spanning trees. After preliminary exclusions, 1,584 rooted placements give 4,442 choices counting the stable face. The proof verifies 702 local certificates and 33,312 positive definite integer matrices in addition to the shared prerequisites. Extract the 32,389,144-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `628ab21f63b942bbf7fcd726732a5c5a03a2734e399598e57e30b2bf917b68f0`. [Layout 562 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-562-exclusion.zip)

## When the triangles share an edge

**If the two triangular faces share an edge, exactly three edges meet at one corner opposite the shared edge, and exactly four meet at the other.** Among the fourteen layouts with two triangles and seven quadrilaterals, three have triangles sharing an edge. In layouts 406 and 530 the two opposite corners have degrees three and four. In layout 522 they both have degree three. The exact exclusion of layout 522 proves the claim. [Atlas check of the opposite corners](check_prism_cube_layout.py)

The checker enumerates all 5,901 spanning trees of layout 522. The earlier tests leave 1,918 rooted placements with 6,088 choices when the stable face is specified. All are excluded by 798 local certificates with 40,655 positive definite integer matrices, in addition to the shared prerequisites. The final four marked choices use two or three partitions of the same polyhedron into tetrahedra. Each partition must give the same mass and the same center of mass.

Extract the 41,619,632-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `122ce3275483ab44e5513fae6dbda99c759877aef84a3d2124bcd2226aaf44fb`. [Layout 522 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-522-exclusion.zip)

## Each triangle has both kinds of corner

**In each triangular face of a qualifying solid with two triangles and seven quadrilaterals, some corner has exactly three incident edges and another has at least four.** In the fourteen-layout atlas, only 530 has a triangle with four or more edges at every corner. Its geometric exclusion supplies the degree-three requirement. The exclusion of 562 supplies the other requirement. At this step, the separate proofs for 522 and 530 left just layout 406 with triangles sharing an edge. [Triangle degrees and edge-sharing census](check_prism_cube_layout.py)

The layout 530 checker enumerates 6,216 spanning trees. After the earlier exclusions, it resolves all 2,164 rooted placements and 6,632 choices including the stable face. Its 923 local certificates check 40,459 positive definite integer matrices before the shared prerequisites. One of the final certificates partitions the same solid twice from the same corner, changing the diagonals drawn on five quadrilateral faces. Both partitions must give precisely the same uniform mass and centroid.

Extract the 42,005,067-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `bfb98bd604c1886ebd6b2dc1b694331629c0c76377aea51b849b0b39574cf6ad`. [Layout 530 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-530-exclusion.zip)

## The only two triangular faces cannot share an edge

**If a uniform-density convex polyhedron with seventeen edges has exactly one stable face, one unstable corner and only nondegenerate equilibria, then two triangular faces sharing an edge force the existence of a third triangular face and a face with at least five sides.** The earlier vertex-count theorem gives nine faces. Their side counts total 34, two fewer than nine quadrilaterals would have. Thus if exactly two faces are triangular, all seven others must be quadrilaterals. Among the fourteen layouts with these face sizes, exactly three have triangles sharing an edge. The exclusions of 522 and 530 above and the new exclusion of 406 exhaust them. If there are three or more triangles, the same side count requires some face with five or more sides. There are two distinct layouts in which the two triangles meet only at a vertex, 565 and 626. [Atlas classification checker](check_prism_cube_layout.py) · [Vertex-count theorem](seventeen-edges.pdf)

For layout 406, the checker enumerates 5,686 spanning trees. The earlier inequalities leave 1,761 rooted placements and 5,257 choices when the stable face is specified. The archive verifies 1,512 local certificates and 84,044 positive definite integer matrices in addition to its shared prerequisites. Thirty-four certificates bound the change of centroid when one three-edge corner is removed. Forty-eight jointly constrain the changes when several nonadjacent three-edge corners are removed. In each case the corner tetrahedra and the remaining solid must account for the same total mass and centroid. [Single-corner displacement theorem](simple-corner-centroid.md)

Extract the 102,900,010-byte archive and run `python -B -S check_filtered_map.py`. Its SHA-256 is `db82eab113a72651e7a23945c03f70a9802fda4ada1068a20961522d94a5991a`. [Layout 406 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-406-exclusion.zip)

## The only two triangles must have disjoint vertex sets

![Four atlas diagrams with the two triangular faces in amber. The two ruled-out layouts illustrate triangles that share an edge or just one corner. The lower examples have disjoint triangles joined by one or two edges, highlighted in teal.](seventeen-edge-triangle-contacts.png)

**Suppose a uniform-density convex polyhedron with seventeen edges has exactly one stable face, one unstable corner and only nondegenerate equilibria. If exactly two of its faces are triangular, the triangles have six distinct corners, and exactly one or two edges join one triangle to the other.** Of the fourteen layouts with the required face sizes, three have triangles that share an edge and two have triangles that meet only at a vertex. The preceding theorem eliminated the first three. The two new full exclusions eliminate the second pair, layouts 565 and 626. The earlier connecting-edge result now applies to every possible case. Of the five layouts left by these nine exclusions, three have a single joining edge and two have a pair. [Face incidence and joining-edge enumeration](check_prism_cube_layout.py)

| Layout | Spanning trees | Rooted placements after the initial tests | Choices including the stable face | Local certificates | Positive definite matrices before shared prerequisites |
|---:|---:|---:|---:|---:|---:|
| 565 | 5,880 | 1,750 | 5,133 | 1,519 | 77,491 |
| 626 | 6,240 | 2,036 | 5,660 | 887 | 44,413 |

Extract each archive separately and run `python -B -S check_filtered_map.py` inside it. The 108,482,779-byte layout 565 archive has SHA-256 `52e286642efc51afd8a2606906a8951c61b320f141407cc31c2fb735993b99a7`. The 65,371,858-byte layout 626 archive has SHA-256 `8fcde53a6b128cc1a04a11bca53cddb9518a1e12de9a6fb6bab05f03efc76007`. [Layout 565 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-565-exclusion.zip) · [Layout 626 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-626-exclusion.zip)

## Four remaining two-triangle layouts

Layout 557, in which a single edge joins the two triangles, is also excluded. The full checker resolves 1,784 rooted placements and 4,846 choices including the stable face. It verifies 783 local certificates with 45,179 positive definite integer matrices before the shared prerequisites. At this stage, two remaining layouts had a single joining edge (558 and 622) and two had a pair (592 and 623). [Classification checker](check_prism_cube_layout.py)

Extract the 74,379,356-byte proof and run `python -B -S check_filtered_map.py`. Its SHA-256 is `b45da4521e69ecc04e28a325ad870354aec53918bded8d7cf16ad91022e8d4a3`. [Layout 557 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-557-exclusion.zip)

## Every corner has degree three or four

**If a uniform convex polyhedron with seventeen edges, nondegenerate equilibria, one stable face and one unstable corner has exactly two triangular faces, then exactly six corners have three incident edges and the other four corners have four. A four-edge corner on one triangle is joined by a true edge to a four-edge corner on the other.** At this stage of the proof, 592 and 622 were the last two of the fourteen possible face layouts. In 592 two edges join the triangles. In 622 there is just one. These counts follow from inspecting their actual face cycles. [Face-connection checker](check_prism_cube_layout.py)

| Newly excluded layout | Rooted placements | Choices including the stable face | Local certificates | Positive definite integer matrices before shared prerequisites |
|---:|---:|---:|---:|---:|
| 558 | 1,547 | 4,307 | 1,364 | 72,512 |
| 623 | 2,086 | 6,156 | 909 | 45,675 |

Extract each archive separately and run `python -B -S check_filtered_map.py`. The layout 558 archive has 119,827,854 bytes and SHA-256 `f960d5dd01345c1aa35d5bf48cfa793c65ef475a67d2e6eecc996dc031600a04`. The layout 623 archive has 77,252,983 bytes and SHA-256 `26350dbfbf0de24a0cae647e8a2c9586c00ca6b6f35d2e15cbde230fe7fbe5f7`. [Layout 558 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-558-exclusion.zip) · [Layout 623 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-623-exclusion.zip)

Independently of equilibrium, a convex polyhedron with these nine face sizes can have at most five parallelogram faces, and an integer-coordinate example attains five. A qualifying solid with one stable face and one unstable corner has at most four. [Parallelogram theorem, illustration and exact replay](two-triangle-parallelograms.md)

## Seventeen edges require at least three triangles

**A convex polyhedron of uniform density with a single stable face, a single unstable corner, nondegenerate equilibria and seventeen edges has at least three triangular faces and at least one face with five or more sides.** Equivalently, a qualifying solid with at most two triangular faces needs at least eighteen edges. The same lower bound holds when every face is a triangle or quadrilateral.

The final two proofs exclude 592 and 622 for every convex realization of their face connections. This exhausts all fourteen layouts with two triangles and seven quadrilaterals. The previously established edge and vertex lower bounds imply that a qualifying solid with at most seventeen edges must have exactly seventeen, with ten corners and nine faces. Write $t$ for the number of triangles. Counting both incidences of each edge gives $t=2+\sum_{F:\,|F|\ge5}(|F|-4)$. Thus $t=2$ would force the excluded face list, and $t\ge3$ forces a face of five or more sides. [Atlas classification checker](check_prism_cube_layout.py) · [Earlier edge and vertex bounds](seventeen-edges.pdf)

| Final layout | Rooted placements | Choices including the stable face | Local certificates | Positive definite integer matrices before shared prerequisites |
|---:|---:|---:|---:|---:|
| 592 | 1,955 | 5,583 | 1,716 | 93,093 |
| 622 | 2,124 | 6,364 | 932 | 47,671 |

Extract either archive and run `python -B -S check_filtered_map.py`. The layout 592 archive has 167,025,469 bytes and SHA-256 `f0003fc7258b713db29bc01fde1be7727dfdc3c7b249307d956c98d9b7cd6eb9`. The layout 622 archive has 88,099,265 bytes and SHA-256 `2413e683f8eeb6015be42b85f96f77b7d4323c19df2813897a85196c3ad3fe35`. [Layout 592 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-592-exclusion.zip) · [Layout 622 proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-layout-622-exclusion.zip)
