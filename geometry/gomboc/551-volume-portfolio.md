# Seventeen optimal tetrahedral templates cover the 551 remaining layouts

Research directed by Taylor Bereiter. Proof development and exact computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Of the 551 combinatorial layouts still eligible for a seventeen-edge Gömböcedron, 466 admit a minimum partition into seven tetrahedra and 85 require eight. In each layout these subdivisions work in every full-dimensional convex realization, use original vertices and preserve the physical body. **Exactly seventeen different tetrahedral arrangements, counted up to vertex relabeling, suffice to provide a minimum partition on all 551 layouts.** The previously proved minimum for 555 layouts was eighteen. [Geometric partition theorem and original minimum](https://github.com/taylorbereiter/sequence-proof-notes/blob/c9e6ddec9ecf468cac582ce623be65bcd818ecc0/geometry/gomboc/optimal-volume-templates.md)

The four intervening full exclusions are 429, 605, 553 and 555. The first two and layout 555 each used seven cells. Layout 553 required eight. Its removal permits a smaller common collection for the other eight-cell layouts. [Layout 429](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-429-complete.md) · [Layout 605](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-605-complete.md) · [Layouts 553 and 555](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layout-automorphisms.md)

The original choice of fourteen seven-cell templates still covers all 466 layouts in its group. The rational covering certificate places weight \(215/16>13\) on these layouts in total, with at most one unit of weight covered by any template. Fourteen are therefore necessary. For the eight-cell group, 174 templates still occur. Exactly thirteen triples cover all 85 layouts. One such triple consists of templates 92, 109 and 136 in the frozen enumeration. The remaining rational weight is \(8/3>2\); this also proves that two templates cannot suffice. The verifier separately checks every pair and every triple. Since a seven-cell template and an eight-cell template have different numbers of tetrahedra, the two minima add.

Extract the archive and run `python -B -S check_551_volume_portfolio.py` with assertions enabled. The verifier replays the earlier portfolio proof, regenerates every eligible minimum subdivision, and reports all thirteen triples and the face-size census. [Data and exact checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-551-volume-portfolio.zip)

| Triangles | Quadrilaterals | Pentagons | Hexagons | Remaining layouts |
|---:|---:|---:|---:|---:|
| 5 | 1 | 3 | 0 | 63 |
| 4 | 4 | 0 | 1 | 68 |
| 3 | 5 | 1 | 0 | 102 |
| 5 | 2 | 1 | 1 | 122 |
| 4 | 3 | 2 | 0 | 196 |

The independent replay reproduced all five rows and all thirteen triples. The archive contains 34,709 bytes and has SHA-256 `c54425cb0e679a242f8a90828c140e71e415feedc30465a5fef7e5b7e307d519`.
