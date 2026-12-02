# The workload at seventeen edges after layout 546

Research directed by Taylor Bereiter, with enumeration and verification by OpenAI Codex. December 3, 2026. The project proofs await external mathematical review.

**546 of the original 633 layouts remain.** Across these layouts the current tests leave **790,836 possible assignments**, with a median of 1,473.5 per layout. An assignment specifies a tree of physical edges, its putative unstable corner and its putative resting face. Different assignments can share one proof. The number of additional geometric certificates needed to finish the remaining layouts is unknown. [Layout 546](layout-546-complete.md) · [Layout 201](layout-201-complete.md) · [Layout 519](layout-519-complete.md)

| Stage of the whole-layout proofs | Layouts remaining | Assignments after the catalog, symmetry and degree tests | Median | Assignments after also applying the quadrilateral theorem | Median |
|---|---:|---:|---:|---:|---:|
| After layouts 519 and 201, historical count | 547 | 878,071 | 1,619 | 791,135 | 1,473 |
| After layouts 519, 201 and 546, current count | 546 | 877,757 | 1,619 | 790,836 | 1,473.5 |

The three completed layouts were unusually small jobs under the same test. Before the quadrilateral rule, layouts 519, 201 and 546 had 135, 205 and 314 assignments respectively. The quadrilateral rule removes 86,921 assignments from the current workload, about 9.9 percent. All 546 remaining layouts still have candidates, ranging from 380 to 2,637 assignments each. An actual solid would have to meet all the geometric conditions as well. [Quadrilateral theorem](nine-face-quadrilateral-returns.md)

The calculation enumerates spanning trees in the ten-corner graph, potential roots of each complementary face tree, the recorded tree-shape and angular conditions, the prior fan catalog and the two shared-certificate manifests. It identifies assignments related by a combinatorial relabeling. It then applies the corner and face degree tests. For a quadrilateral rest, both neighboring walls with forced returns must link directly to the rest in the chosen face tree. Three or more rim edges in the physical tree would leave at most one such link in its complement. This grounds the last row of the table. [Tree-pair construction](shadow-pair.tex) · [Triangular tests](triangular-rest-two-return-walls.md)

## Reproduce the count

Extract the archive and run `python -B -S jointcut_workload_census.py` with Node.js on the path. It uses standard Python and Node.js. The archived table contains the 548 layouts preceding the layout-201 exclusion, plus layout 519 as a control. Exclude keys 519 and 201 to reproduce the historical row, and also exclude 546 to reproduce the current row. For each retained layout take the count in `after_two_transfer_families`, then subtract `extra_cuts_from_quadrilateral_rest` to obtain the count after the quadrilateral test. The three control layouts retain 133, 201 and 299 assignments respectively after that test.

A fresh extraction reproduced the complete per-layout results byte for byte. The archive includes the inputs and counting programs. Proofs underlying the catalog entries are available with the earlier geometry releases. The workload archive is 580,882 bytes with SHA-256 `78fac7a3f39511bc8d1cf73a12fec661828381f519fe991444b275eeda00cfeb`. [Download the census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-workload-census.zip)
