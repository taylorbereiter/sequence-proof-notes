# The workload at seventeen edges after layout 201

Research directed by Taylor Bereiter, with enumeration and verification by OpenAI Codex. December 3, 2026. The project proofs await external mathematical review.

The first two layouts completed by the recent certificate search were unusually small jobs. After ruling out both, 547 of the original 633 layouts remain. The same screen leaves a median of **1,619 possible assignments** per remaining layout. Layout 519 had 135 and layout 201 had 205. An assignment specifies a tree of physical edges, its putative unstable corner and the putative resting face. Multiple assignments can share one proof. A surviving assignment establishes no example. [Layout 519](layout-519-complete.md) · [Layout 201](layout-201-complete.md)

| After the two layout exclusions | Whole layouts with assignments | Total assignments | Median per layout |
|---|---:|---:|---:|
| After the two transfer catalogs, graph symmetries and the two triangular degree tests | 547 | 878,071 | 1,619 |
| After also applying the quadrilateral resting-face theorem | 547 | 791,135 | 1,473 |

The quadrilateral theorem removes **86,936 assignments**, about 9.9 percent of this workload. It reaches every layout in this table. All 547 still have surviving assignments. These figures measure the work presented to this particular proof procedure. The numbers of numerical searches, reusable proofs and processor hours required to resolve those assignments are unknown. [Quadrilateral theorem](nine-face-quadrilateral-returns.md)

The calculation enumerates spanning trees in the ten-corner graph, potential roots of each complementary face tree, the recorded tree-shape and angular conditions, the prior fan catalog and the two shared-certificate manifests. It identifies assignments related by a combinatorial relabeling. It then applies the corner and face degree tests. For a quadrilateral rest, both neighboring walls with forced returns must link directly to the rest in the chosen face tree. Three or more rim edges in the physical tree would leave at most one such link in its complement. This grounds the last row of the table. [Tree-pair construction](shadow-pair.tex) · [Triangular tests](triangular-rest-two-return-walls.md)

## Reproduce the count

Extract the archive and run `python -B -S jointcut_workload_census.py` with Node.js on the path. It uses standard Python and Node.js. The output preserves the 548-layout cutoff preceding the layout-201 exclusion, plus layout 519 as a control. To reproduce the 547-layout table, exclude keys 519 and 201. The per-layout totals come from the columns `after_two_transfer_families` and `extra_cuts_from_quadrilateral_rest`. The independent control counts for layouts 519, 201 and 546 are respectively 135, 205 and 314 before the quadrilateral test and 133, 201 and 299 after it.

A fresh extraction reproduced the complete per-layout results byte for byte. The archive includes the inputs and counting programs. Proofs underlying the catalog entries are available with the earlier geometry releases. The workload archive is 580,882 bytes with SHA-256 `78fac7a3f39511bc8d1cf73a12fec661828381f519fe991444b275eeda00cfeb`. [Download the census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-workload-census.zip)
