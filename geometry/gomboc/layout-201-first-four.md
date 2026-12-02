# Four marked balance cases excluded on layout 201

Research directed by Taylor Bereiter, with proof development and computational verification by OpenAI Codex. December 2, 2026. External mathematical review is pending.

The common-centroid proof from layout 519 also excludes four specified assignments on seventeen-edge layout 201. The assignments fix a tree of uphill corner steps, an unstable corner and a resting face. Each exclusion covers every shape with the specified incidences and assignment. The subsequent complete proof covers all assignments on layout 201. [Complete layout-201 proof](layout-201-complete.md) · [Layout-519 proof and definitions](layout-519-complete.md)

| Tree mask | Unstable corner | Resting face | Positive matrix blocks | Error charge, denominator ten billion |
|---:|---:|---:|---:|---:|
| 24401 | 3 | 1 | 25 | 282 |
| 31409 | 9 | 4 | 25 | 303 |
| 31410 | 2 | 4 | 25 | 282 |
| 31410 | 7 | 4 | 21 | 495 |

The first three certificates use tetrahedra from the volume centroid to the boundary faces. The fourth represents the resting point as a weighted average of the resting face's corners. Both methods use the same physical center of mass for the corner and face conditions.

Extract the four-case archive. Run `python -B -S replay.py PATH_TO_519_ZIP`, passing the downloaded, unopened layout-519 archive. The checker authenticates that dependency, reads the labeled faces for layout 201 and verifies each certificate using unbounded integers. [Four-case archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-layout-201-first-four.zip) · [Required layout-519 archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seventeen-edge-layout-519.zip)
