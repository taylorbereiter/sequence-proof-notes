# A shared geometric test for two possible uphill parents

[Download the complete proof, updated census and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-parent-choices.zip)

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending.

The source bodies are nondegenerate, uniformly filled, convex polyhedra with ten corners, seventeen edges, one stable and one unstable equilibrium. The distance reference is the actual volume centroid. Each mark in the starting ledger chooses a physical layout, nine genuine uphill edges, the unstable corner at the end of those edges, and a resting face. The input has 57,063 marks on 510 layouts. [Starting census and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-roots-parent-census.zip)

**This round excludes 545 marks on 188 layouts.** There remain 56,518 marks on 37,681 rooted trees. All 510 layouts still have open assignments. The minimum edge count remains between 17 and 278. Across all 633 original combinatorial layouts, including cases ruled out in earlier rounds, the present certificates cover 1,626 distinctly labeled physical ascent trees and unstable corners on 488 layouts.

### One complete pair and two partial pairs

| Triangulation | Unstable corner | Physical tree masks on the triangulation | Certified labeled coarsenings and trees | Certified input marks |
|---:|---:|---|---:|---:|
| 178 | 7 | 11045460 or 11051604 | 304 of 737 | 114 of 342 |
| 178 | 8 | 1394996 or 1395252 | 337 of 854 | 133 of 329 |
| 197 | 6 | 723761 or 723762 | 837 of 837 | 298 of 298 |

On the third triangulation there are 589 possible physical coarsenings retaining the first tree and 248 retaining the second. Every one is excluded, independently of the proposed resting face. The first two pairs still have open physical coarsenings. Their exclusions are entirely on the first tree in each listed pair. Across the three selected pairs 412 of 957 prospectively targeted marks remain.

Of the 45 proofs, 43 fix the ascent parent. Two individual proofs each apply simultaneously to two possible parent choices. The first such proof applies on 17 physical masks admitting both trees, representing 14 layouts. The second proof applies on 15 masks admitting both trees, also representing 14 layouts. Their current input footprints are respectively zero and 17 marks. All 17 are independently covered here by single-parent proofs as well. The two-choice result establishes that the same certificate can tolerate branching in the physical ascent graph; this experiment generated its entire incremental ledger gain with the single-parent sources too.

All 6,467 positive matrices pass both integer pivot orders. The maximum charged error is 8,026,516,650, below the required denominator of 10,000,000,000. All nine disjunctive rows carry nonzero weight in each of the two new paired proofs. With the other weights fixed, deleting these rows raises the error to 14,757,131,694,358,483 and 56,620,115,225,041,707, respectively. An alternative proof using other weights may exist. The 81 timed solver calls used a combined 44.02 worker CPU minutes and spanned approximately 12 minutes 38 seconds of concurrent discovery. Separate standard-library replays checked the arithmetic and the ledger.

### The uncertain uphill step

Suppose a corner x can use either corner a or corner b as its parent. All vectors are measured from the same reference. At least one of x·(a−x) and x·(b−x) is nonnegative. By the identity 2 max(s,t)=s+t+|s−t| and by Cauchy's inequality, for every positive parameter k,

    2 x·(a+b−2x) + k ‖x‖² + ‖a−b‖²/k ≥ 0.

These inequalities are linear in the Gram matrix of the corner vectors. They can be multiplied by any nonnegative volume weight in the signed volume system. The certificates use nine rational powers of two for k, from 1/16 to 16. The implication holds for weak uphill comparisons, including ties.

More generally suppose one point vᵢ among m alternatives is uphill from x. Write v̄ for their arithmetic mean. The centered scalar projections uᵢ=x·(vᵢ−v̄) sum to zero. By Cauchy's inequality, their maximum squared is at most (m−1)/m times the sum of their squares. It follows that 2x·(v̄−x)+k‖x‖²+[(m−1)/(mk)]Σ‖vᵢ−v̄‖²≥0. The computational experiment uses two alternatives.

### Common physical geometry

For each target pair the other eight directed parents agree exactly and both trees have the same root. We use only comparison rows valid in both trees. If w is a common ancestor, the squared-distance bound through w remains valid at the larger of the two path lengths. For bounds with separate path coefficients, take the componentwise maxima. Increasing a coefficient adds a nonnegative multiple of ‖w‖²−‖xᵢ‖². For the cosine opposition bound we take the larger permitted error among the two path lengths.

Each admissible physical graph arises by erasing seven diagonals from the chosen 24-edge triangulation while retaining its ascent tree. To share a certificate over a class of graphs and both parent choices, erase the diagonals absent from every class member. Only edges present in every eligible physical graph can supply a strict link sign in the resulting common surface. The checker obtains those edges by intersecting all eligible masks, with a local degree-three check on the refined graph as in the underlying theorem. The support, radius, signed-volume and uniform centroid constraints are the established nine-family model. Each accepted certificate uses integer arithmetic and its positive matrices are checked in both pivot orders. [Earlier nine-family proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-shared-root-families.zip)

We selected three pairs on the four previous large triangulations before discovery. We omitted already tested roots, required at least 100 live marks on each individual rooted tree and eight matching parent comparisons, and chose the largest additional coverage at each step with deterministic label tie-breaking. A tree can occur in at most one selected pair on a host at a root. The pairs cover 957 distinct prospective marks. The checker counts an exclusion only after exact arithmetic and direct physical relabeling. The separate records for single parents apply only on their own branch.

Extract the archive into an empty directory and run both commands with standard Python.

    python -I -B -S plan.py --verify
    python -I -B -S check_pairs.py

The verification enumerates the physical coarsenings, their face cycles and every atlas automorphism, then compares the reconstructed union and remaining records byte-independently with the archived tables. Each row of remaining.json.gz or excluded.json.gz gives the physical tree mask, unstable-corner label and resting-face bit mask under its layout ID. The witness table also reports the integer error on holding all certificate multipliers fixed and dropping the nine disjunctive terms. This diagnostic checks whether those rows matter for the exhibited certificate.
