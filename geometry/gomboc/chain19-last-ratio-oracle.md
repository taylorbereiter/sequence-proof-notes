# Exact equilibria along a moving corner

Taylor Bereiter and OpenAI Codex. Computational research note, 2 December 2026. External mathematical review is pending.

The public archive contains the general equilibrium classifier, the exact type-45 input, two certificates and independent physical checks. Its SHA-256 is `a88cf059b066a0f4b43cd55e2b74ffc0e43b76c9a8efac3ed181ab58a72de68e`. [Download code, data and certificates](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/chain19_oracle.zip)

For one rational family of uniform 17-edge polyhedra of layout 45, two particular corners are strictly unstable throughout the entire open interval in which the hull retains its layout. In the chart they are corners 7 and 9, corresponding to original atlas corners 2 and 8. Face 2 is strictly stable throughout. The family contains six open intervals with the following contact counts in increasing order of the last tetrahedron-volume ratio.

| Interval | Stable faces | Unstable corners |
|---:|---:|---:|
| 1 | 2 | 3 |
| 2 | 2 | 2 |
| 3 | 3 | 2 |
| 4 | 2 | 2 |
| 5 | 2 | 3 |
| 6 | 2 | 4 |

At each of the five intermediate ratios exactly one additional face or corner is weakly balanced. The two persistent unstable corners are strictly unstable there as well. The displayed starting polyhedron has two stable faces, two unstable corners, and radius ratio between 20.4994 and 20.4995. The certified family includes every admissible value of the last coordinate, with the other ten shape parameters and the metric fixed. Other choices of those parameters and metrics on layout 45 remain open.

## Parameter and metric

The construction accepts ten rational points in template-19 coordinates, a valid cyclic face list from that chart, and a fixed symmetric positive definite rational matrix M. The Euclidean metric is the default. The input is a full-dimensional convex solid with uniform volume density. The chart keeps nine corners fixed and moves the last corner affinely with the positive ratio t between the last two tetrahedron volumes. Its five free shape coordinates use the unnormalized bridge coefficients of the published chart. In particular, they stay fixed when t changes.

The earlier fiber study certified persistent contacts for the 172 original specimen fibers. The classifier here enumerates all strict and weak stable and unstable contacts on any supplied rational template-19 fiber and rational positive definite metric. [Template coordinates](chain19-coordinates.md) · [Original specimen fibers](chain19-fibers.md)

The replayer enumerates the supporting planes of the starting point and checks that its seven chart cells sum to the hull volume. The determinants associated with the physical face and corner incidences are affine in t. Their strict signs cut out an open interval. The fixed core determines orientation, so a realization of the same labeled cyclic face list must preserve these signs. The interval starts at zero in this example and ends at approximately 0.55322419. The exact rational endpoint is in the certificate.

Write g for the volume centroid. At a corner x, strict instability requires every adjacent edge to have positive comparison (g−x)ᵀM(y−x), where y is its other endpoint. This tests the generators of the tangent cone. On a cyclic face with normal n chosen along its cyclic orientation, a directed edge from u to v gives the inward comparison

    (adj(M)n) · ((v−u) × (g−u)).

To see this, change linearly into Euclidean coordinates with LᵀL=M. The cross product transforms by (det L)L⁻ᵀ. Taking the dot product of the two transformed cross products produces the displayed expression. Orthogonally projecting the centroid to the face leaves every Euclidean side comparison unchanged. Hence all strict face-side inequalities hold exactly when the orthogonal foot for M lies inside the polygon. Weak balance requires all inequalities nonnegative and at least one equality.

The last tetrahedron has volume proportional to t. The total volume has degree at most one and is positive inside the domain. Multiplying the centroid by four times this volume gives a polynomial vector of degree at most two. Clearing the same positive denominator in the 34 directed corner comparisons and the 34 face-edge comparisons gives 68 integer polynomials of degree at most four, up to a positive scale. The code handles identically zero rows explicitly.

## Exact arithmetic

SymPy can generate a proposed list of all interior roots with disjoint rational isolating intervals. Independent standard-library Python code checks the list against Sturm counts for each comparison on the full domain. At a shared root it verifies that the indicated polynomials have a common root in the isolator by computing their exact polynomial gcd. It evaluates every strict and weak contact group at a rational sample in each open interval and checks the exact zero rows at every event. Thus arbitrarily close and even-multiplicity roots are covered without grid spacing assumptions.

The metric controls reproduce the same 68 polynomials after a nonorthogonal rational shear with its induced metric. A second positive definite rational matrix of determinant 7, which has no rational square matrix factor LᵀL, produces four stable faces and two unstable corners at the starting ratio. A separate geometric evaluation reconstructs the moving corner from the fixed geometry, computes the centroid from the true boundary, and checks every physical face foot and every other corner at each rational interval sample in both metrics. The control script also tests a synthetic sign change through a shared irrational root of odd and even multiplicities and an identically zero comparison.

Run from the extracted directory with assertions enabled.

```
python -B -S chain19_oracle.py chain19_oracle_case45.json chain19_oracle_45.json
python -B -S chain19_oracle_controls.py chain19_oracle_case45.json chain19_oracle_45.json chain19_oracle_metric7.json
```

To classify a new input, supply a JSON object with `faces` as cyclic arrays of template labels, `vertices` as ten rational coordinate triples in template label order, and optionally `metric` as a rational 3-by-3 matrix. Entries may be integers or fraction strings. Run `python chain19_oracle.py INPUT.json RECORD.json --generate` in an environment with SymPy. Replay the resulting record using the first command with the new filenames.
