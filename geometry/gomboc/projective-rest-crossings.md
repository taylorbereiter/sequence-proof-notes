# Moving a resting point across an edge under projective transformations

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. The coordinates descend from Tancredi Schettini Gherardini's original construction. External mathematical review is pending.

The three inputs are the repaired 276-edge merger and its two genuinely different 277-edge diagonal openings from the [preceding construction](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/two-apex-saddle-branches.md). All start with strict rests on faces 0 and 122, one saddle, and one unstable corner at their uniform volume centroids.

## Construction

First warp all points by \(x\mapsto x/(1+p\cdot x)\). An original fan tetrahedron with three nonzero vertices acquires a volume factor equal to the reciprocal product of their three denominators. Averaging the warped tetrahedral centroids with these volume weights gives the new uniform center \(c\). Fitted perspective parameters keep all denominators positive.

Here the optimization parameter is the desired foot \(f\) itself on the selected face plane. An edge with endpoints \(a,b\) and an interior reference \(v\) gives \(f=(1+e)(a+t(b-a))-ev\). For triangle 122, \(v\) is its third corner. A positive \(e\) puts the foot strictly beyond the selected edge. In coordinates consisting of two face tangents and its unit normal, let \((w,d)=f-c\), with \(d>0\). Apply a shear that maps \((y,z)\) to \((y-zw/d,z)\), followed by a two-dimensional tangent-plane map and a positive normal scaling. Then \(f-c\) is perpendicular to the transformed face. This eliminates the original rest for every accepted trial without pretending that the pre-transformation centroid is the physical center.

With the three pole parameters, two foot coordinates, two in-plane metric coordinates and one normal scale, this gives eight continuous parameters. The earlier projective searches optimized these degrees of freedom through different coordinates and usually aimed to improve an individual comparison or a prescribed tree. The new search explicitly crosses an edge of the target resting face. The search also reversed the assignment and forced the foot off the original 23-gon.

## Exact endpoint checks

| Source | Edges | Stable, saddle, unstable | Resting faces after the change | Input SHA-256 |
|---|---:|---|---|---|
| Repaired merger | 276 | 2, 2, 2 | 42, 61 | 8d8d3214d9dd9719a026053213eb58e6013e2b297c517e6080980efd8a0da0e5 |
| Diagonal 102 | 277 | 2, 2, 2 | 0, 36 | 553f070ccd8b695320486254a8ea4cdfbe1f568c35671486a5da909c742428ca |
| Diagonal 145 | 277 | 2, 2, 2 | 60, 61 | ee7207fcb1bf6f059c37172be43de16ce9f77651721c172225d13721f5fafc4c |

The packet contains the three integer halfspace inputs. Run `python -B endpoint_replay.py` with NumPy and SciPy installed. Both checkers reconstruct the uniform centroids, facets, edges and corners and test all equilibria.

## Bounded search

The face-122 search completed 228 two-endpoint optimization runs across all three models. On the merger and diagonal 145, 12 guarded continuation trials compared an affine-only fit to a combined projective/affine fit using the same edge destinations. Small positive comparison margins limited the accepted local steps to below a millionth of the projected displacement needed to reach even the closest edge. This is a numerical limitation of the particular continuation.

The fixed-pole metric fits tried 49 nonrepeated pole values on each of the merger and diagonal 102, with six rooted one-sided tree fits per pole. The reversed assignment tried 239 starts and 956 weighted fitting stages between the merger and diagonal 145. None produced both required counts. For the independently checked 276-edge endpoint, the original model has two rests and one peak. The pole alone gives twelve rests and three peaks numerically. The linear map alone gives two rests on faces 60 and 61 and two peaks. Together they give the exact first line in the table.

The exact 276-edge endpoint came from a numerically very elongated transformation. Its two adjacent principal variance ratios were approximately 10.39 and 20,428. A qualifying model requires each ratio to be at most 9. A final fit penalized excess variance directly, computing the full uniform covariance from second moments of the transformed tetrahedra. Across 55 starts, 9,551 function evaluations met this necessary condition. The best equilibrium count among those trials was three rests and two peaks, at adjacent variance ratios of 3.214 and 8.742. The count and variance ratios for this last trial are numerical.

The search did not establish a projective-orbit exclusion. Numerical controls are kept distinct from the three verified coordinate examples.

[Download the three solids and their independent checkers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-three-projective-rest-crossings.zip)
