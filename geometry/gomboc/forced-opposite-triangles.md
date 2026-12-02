# When a resting face forces a triangle across the solid

Research directed by Taylor Bereiter with mathematical development and exact computation by OpenAI Codex. December 3, 2026. The results await external mathematical review.

**For certain 17-edge layouts, specifying where a uniform polyhedron balances forces three distant corners to form a triangular face.** This gives a way to rule out whole choices of resting face without varying a single edge length. After combining the proofs from this round, 76,544 assignments remain on 522 layouts. The project bounds for the prize remain 17 through 278 edges. [Starting census](522-layout-contact-census.md)

## Which three corners have to meet?

Take the canonical uphill tree on the ten corners, pointing toward the only unstable corner. Suppose its two arms have lengths six and three. Call the unstable corner 0, number the long arm 1 through 6 away from it, and number the short arm 7 through 9. A list of four corners gives their cyclic order on the stable face.

| If the body rests on these corners | What the geometry requires |
|---|---|
| 0, 1, 5 | Impossible |
| 4, 5, 6, 9 | Impossible |
| 0, 5, 7 or 3, 4, 9 | Corners 5, 6 and 9 form a triangular face |
| 5, 6, 8, 7 | Corners 5, 6 and 9 form a triangular face |

There is a second instance. Take a five-step arm numbered 1 through 5 and a four-step arm numbered 6 through 9. If the body rests on the quadrilateral 5, 7, 8, 9, then corners 4, 8 and 9 form a triangular face.

To see how the proof works, divide each face away from the unstable corner into triangles. Joining these triangles to the unstable corner cuts the body into tetrahedra. Their volumes and centers must reproduce the body's actual center of mass. For three of the resting faces above, every division that avoids the triple 5, 6, 9 contradicts this requirement and the balance inequalities. If those three corners belonged to a larger face, we could draw all its diagonals from a fourth corner, avoiding the triple. The other faces can be triangulated independently. Therefore the triple itself is a face. Google Antigravity independently checked this last geometric step. [Exact proof, examples and Python verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-expanded-volume-menus.zip)

The computation constructs 1,567 certificates with 12,821 positive definite integer matrix blocks. It rechecks the 18 earlier certificates it extends. A second method checks pairs of tetrahedra, including 66,959 additional integer matrices. Both methods allow a different choice of diagonals on each face and check that the selected triangles really can cover it. Separate rational examples recover the same mass, center and covariance by dividing two pyramids in different ways and by integrating their slices directly. The archive includes the full derivation and instructions for replay in standard Python. [Volume proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-expanded-volume-menus.zip)

## What these proofs remove

A marked assignment specifies the layout, the physical tree, the unstable corner and the stable face. A layout stays open as long as any of its assignments survives.

| Proof | Assignments excluded from the previous census | Additional after preceding rows |
|---|---:|---:|
| Volume decompositions and pairs of tetrahedra | 4,454 | 4,454 |
| Symmetry-fixed corner on a pentagonal resting face | 183 | 169 |
| Closest-face and farthest-corner tests on endpoint paths | 343 | 341 |
| **Combined** | | **4,964** |

The most frequent remaining pairing has a seven-step and a two-step arm at the unstable corner and a seven-step and a one-step arm at the stable face. It occurs in 8,372 of the 76,544 assignments. A theorem applying to this pairing would have a target across 521 layouts. Some of those layouts have many other possible assignments.

This reduces 81,508 assignments to **76,544**, covering 34 corner-tree shapes and five face-tree shapes in **112** distinct pairs. One entire tree-shape pairing disappears. All 522 layouts from the preceding census still have an assignment. The archived joint verifier checks the individual assignments and the totals for each layout. [Joint census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-expanded-joint-census.zip) · [Pentagonal resting faces](fixed-pentagon-corners.md) · [Reciprocal angle theorem](reciprocal-contacts-on-hamilton-paths.md)

On the construction side, a 276-edge body has precisely one stable face and one unstable corner when its density varies by less than 0.536% from its mean. At uniform density the identical geometry has 50 stable faces and 66 unstable corners. The smallest qualifying example we have certified still has 278 edges. [Exact density experiment](276-edge-affine-density.md) · [Uniform 278-edge certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

Volume proof archive SHA-256 `54ab564e7639d5ae1fe0f17338fefa2199d8d6f7905bd2d247b17cc7b4b5291b`.
