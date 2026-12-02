# A complete equilibrium exclusion for seventeen-edge layout 615

Research directed by Taylor Bereiter, with proof development, computation and exact certificate replay by OpenAI Codex. December 3, 2026. Computational preprint. External mathematical review is pending.

**No convex, uniform-density polyhedron with the face arrangement of atlas layout 615 has exactly one stable face, one unstable vertex and no other equilibria, all nondegenerate.** The proof allows every choice of physical dimensions and tests equilibrium relative to the center of mass of the solid. Layout 615 has ten corners and seventeen edges. Its nine faces consist of four triangles, three quadrilaterals and two pentagons. [Project and prize question](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/README.md)

Layout 615 was selected as a separate test after the layout-339 study. Its 348 surviving assignments were known before the new search began. The 159 certificates developed for layout 339 have no direct vertex bindings on 615. The exact models used to discover the earlier proofs can nevertheless be applied to the new geometry. [Layout-339 study](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/layout-339-transfer-round.md)

## The exhaustive reduction

Every proposed configuration determines a tree of nine physical edges pointing towards its unstable corner. The other eight edges determine a tree on the nine faces pointing towards its stable face. A marked case records the corner tree, the unstable corner and the stable face. The verifier enumerates the spanning trees and applies both tests at the same physical center of mass. A relabeling that preserves every face takes one candidate assignment to another with the same physical constraints. Layout 615 has two such relabelings, including the identity. [Complementary-tree proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/shadow-pair.tex)

| Geometric or combinatorial test | Remaining |
|---|---:|
| Spanning trees before choosing the two roots | 5,389 trees |
| Shape, angular, fan and projection tests | 1,808 rooted trees and 4,552 marked assignments |
| Identify equivalent assignments under the two relabelings | 2,276 |
| Incoming-edge rules at triangular stable faces and trivalent unstable corners | 1,082 |
| 258 earlier certificates on compatible tetrahedral subdivisions | 427 |
| Incoming-edge rule at a quadrilateral stable face | 380 |
| A pentagonal resting-face rule and nine four-valent peak obstructions | 348 |
| Geometry certificates on this layout | 0 |

The 348 outstanding cases have 236 different marked corner trees. For 210 cases, a contradiction follows from the corner tree and the true volume centroid for every choice of resting face. The other cases use both the specified unstable corner and the specified stable face. The archive supplies 278 new local certificates, of which 140 handle corner trees without specifying a resting face. [Quadrilateral resting faces](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/nine-face-quadrilateral-returns.md) · [The ninth four-valent obstruction](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/four-valent-peak-opposite-corner.md)

## Why the finite checks include continuously varying shapes

Each tetrahedral subdivision computes the same volume and center of mass. Its individual tetrahedra have nonnegative volume, and a tetrahedron's centroid is the mean of its four corners. The certificates combine these equalities with the signed scalar products required by an uphill step. Those involving both equilibria also use the geometry of the faces at the same origin. A Gram matrix records the scalar products. Multiplying a Gram matrix by a nonnegative volume fraction preserves positive semidefiniteness, which lets the checker verify a contradiction by exact integer matrix operations. To reuse an earlier proof, the checker verifies an explicit bijection between corner labels, including the edges, the marked root, the subdivision and any coplanar tetrahedra that proof requires. [Geometric method](https://github.com/taylorbereiter/sequence-proof-notes/blob/fc6d83520d6878f8fec8077c2f8632d45204504c/geometry/gomboc/layout-201-complete.md)

The cyclic boundaries of the physical faces, in atlas order, are `(0,2,1)`, `(0,7,6,2)`, `(0,1,3,8,7)`, `(1,2,6,9,3)`, `(4,6,7,5)`, `(5,7,8)`, `(3,9,8)`, `(4,9,6)` and `(4,5,8,9)`. The proof archive contains the complete 348-case list, the binding for each reused certificate, and all local certificates selected for the cover.

## Reproduction

The 50,363,805-byte layout-615 archive has SHA-256 digest `53d42cccbd2b13308715087212edf0a71c90660a4350dd98f3e0fe2879729b86`. For the case with tree mask 27739, corner 6 and face 3, an independent check eliminated the matrix pivots in reverse order. It verified 22 positive definite integer matrices and an error allowance of 465 against a budget of 10,000,000,000.

A clean extraction verified all 536 geometric certificates. The 258 earlier proofs supplied 24,930 positive definite integer matrices and the 278 local proofs supplied another 8,119. The largest adjusted error allowance was 2,362 against a budget of 10,000,000,000. Separate Python and JavaScript enumerations agreed on the 348-case workload, and every case was excluded.

Extract the layout-615 archive. Place the layout-519, peak-return atlas and four-valent opposite-corner archives together in one directory. Run `python -B -S replay.py PATH_TO_ARCHIVES --workers 3` in the extracted layout-615 folder. The verifier needs Python 3 and Node.js with their standard libraries. The layout-615 archive includes the smaller quadrilateral and ninth-tree census supplements. If the layout-339 archive is present in the prerequisite directory, the verifier also checks its lack of direct bindings on 615. [Layout-615 data and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-615.zip) · [Layout-519 prerequisite](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip) · [Peak-return atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-peak-return-atlas.zip) · [Four-valent opposite-corner certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-valent-peak-opposite-corner.zip)
