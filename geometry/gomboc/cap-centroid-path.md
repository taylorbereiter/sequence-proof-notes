# How the coverage of a sphere constrains the balance of a solid

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let a homogeneous convex three-dimensional polyhedron have nine faces and a unique strictly stable face in the nondegenerate class. Measure its outer radius R and its inner radius r about its actual volume centroid. Then **R/r > 4.775**. At **R/r ≤ 4.8**, the only remaining abstract shadow tree on its nine polar vertices is a path with arms of lengths two and six from the root. In particular a seventeen-edge prize candidate has **4.775 < R/r < 20.5**. The earlier unconditional edge bounds remain 17 and 278. The new argument also gives **R/r > 4.84** for a homogeneous nine-vertex polyhedron with one strictly unstable vertex. [Earlier sphere coverage](sky-coverage.md) · [Earlier upper ratio bound](seventeen-edge-radius-20-5.md) · [Complete integer replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-cap-coverage-and-centroid.zip)

## Measuring what each corner contributes

Write P for the original solid and Q for its polar about the volume centroid. A vertex x of Q records the supporting plane x·p=1 of a face of P. The unique stable face gives the unique unstable vertex of Q, which is its farthest vertex. Polarity preserves R/r. Scale Q to give it centered inradius one. Its vertex caps C(x)={u on the unit sphere with u·x≥1} cover the sphere. Divide areas by 2π, so the sphere has area two. Every nonroot can choose a parent y with x·y≥|x|². Distances strictly increase toward the root. The existing centroid exclusion leaves 33 abstract rooted possibilities out of 286. [Polar tree certificates and their hypotheses](polar-253.md)

For a child of inverse radius t and a parent of inverse radius at least c, the sharp upper bound for the new cap area added by the child is

    c γ/π + η/π − t/2,
    cos γ = sqrt((t²−c²)/(1−c²)),
    cos η = c sqrt(1−t²)/(t sqrt(1−c²)).

This expression applies for c≤t≤1. Its derivative with respect to t has a single zero, a maximum. The checker tests monotonicity on each radius interval using rational lower and upper bounds on π. It bounds γ and η from above by looking up rational upper bounds on cosines on an angle grid. It also takes the upper bound (1−t)/2 from the half of the child cap already covered by the parent. [Derivation of the spherical lens formula](sharp-cap-increment.md)

For each parent interval, maximize the child's possible new area plus the contributions of its descendants over all allowed child intervals. Add those maxima independently across siblings. A second pass starting at the root bounds the coverage of the entire tree when any specified vertex lies in any specified interval. Every interval whose upper bound falls below two is impossible. The surviving intervals give necessary upper and lower bounds on every diagonal entry of the Gram matrix G, where Gᵢⱼ=xᵢ·xⱼ, after division by the squared root radius.

## Why terminal vertices have to point apart

Delete a terminal vertex i from the tree and compute an upper bound Uᵢ on the area its remaining vertices can cover. The directions covered only by i have normalized area at least mᵢ=max(0,2−Uᵢ).

For any two terminal vertices i and j, their angular separation δ satisfies **δ ≥ π min(mᵢ,mⱼ)**. Take the smaller cap and rotate it through δ about an axis perpendicular to its center and the center of the other cap until the two centers coincide. The rotated cap fits inside the larger cap. In coordinates about the axis, each circle of fixed height meets the smaller cap in a single azimuth interval, a full circle, or the empty set. A rotation through δ loses at most δ of that interval at each height. Integrating from −1 to 1 gives a lost area of at most 2δ, or δ/π in normalized area. The directions unique to the smaller cap must all be lost. Antipodal centers admit the same choice of a perpendicular axis.

Consequently any certified nonnegative upper bound b on cos(π min(mᵢ,mⱼ)) yields 2Gᵢⱼ≤b(Gᵢᵢ+Gⱼⱼ). The last step uses the arithmetic-geometric mean inequality. When the angular lower bound is at least π/2 the checker can use b=0. Terminal siblings may be labeled in decreasing order of radius because they have identical positions in the abstract tree.

## The centroid eliminates the remaining possibilities

The necessary volume-centroid identity for the polar is x₀+Σwᵢxᵢ=0 with 0≤wᵢ≤1.1098 and Σwᵢ=3. Its coefficient polytope has 168 corners. On each of the trees reported as excluded by moments, a certificate gives one direction whose inner product with the left side is strictly positive at all of those corners. The checker verifies each positive-definite matrix using integer elimination in the reverse pivot order from discovery. Its input inequalities include the radius and separation bounds above when flagged. Alternative parent choices leading to another tree already excluded by sphere coverage give valid comparisons as well. The proof index lists the exact inputs for each tree. [Derivation of the coefficient bound](sharp-polar-coefficients.pdf) · [Verification of the separating directions](polar-253.md)

| Upper limit on R/r | Trees excluded by area among the previous 33 | Further trees excluded by centroid | Trees left |
| --- | ---: | ---: | ---: |
| 4.775 | 28 | 5 | 0 |
| 4.8 | 28 | 4 | 1 |

The 4.775 calculation uses 800 inverse-radius intervals and 8,192 angular intervals. The 4.8 calculation uses 960 and 16,384. Their moment proofs check 840 and 672 integer matrices respectively. On the primal nine-vertex side, the earlier classification leaves three trees. At R/r≤4.84 their largest sphere-area upper bound is 19791043/9912320, strictly below two. [Nine-vertex classification and application](seventeen-edges.tex)

The remaining tree at 4.8 has the stable face two steps from one end of a nine-face path. One may choose adjacent shadow parents, so each step can cross a genuine edge of the solid. Even if parents may be chosen from all polar vertices, only one vertex can have a second choice. Reattaching a subtree to a different parent depth changes the total of the depths, whereas every available tree now has the same shape. Reattaching it to another nonroot that already has a child creates a fork away from the root. The only remaining option is to reattach the third vertex on the long arm to the tip of the short arm. This interchanges the two tails. The path condition is necessary. Existence within this interval is open.

Across all 633 ten-vertex maps, the earlier fixed screen retained 12,047,135 paired rooted trees. Requiring this path at R/r≤4.8 leaves **654,962 pairs**, a reduction of 94.56% within that radius range. All 633 maps retain some pairs at this stage. These counts precede independent whole-map exclusions. One enumerator walks all Hamiltonian paths of each face graph, takes their edge complements and tests the primal roots. The second filters the previous full tree enumeration by the required polar signature.

## A lower bound on individual centroid weights

The same unique area gives additional information about the actual weights in the centroid identity. In the normalization above, P lies in the unit ball. Write R₀ for the outer radius of Q, X for the radius of a terminal polar vertex i, and m for a certified lower bound on its unique cap area. Define J=R₀m²/2 if R₀m≤1 and J=m−1/(2R₀) otherwise. Then the weight of i opposing the root satisfies **wᵢ≥3J/(2X³)**.

Indeed, let ρ be the radial distance from zero to P along direction u, V the volume of P, and Ωᵢ the radial directions landing on facet i. If the root is x₀, integration on the plane of the facet gives wᵢ=V⁻¹∫Ωᵢ ρ³(1−ρ x₀·u) dΩ. This follows from wᵢ=(Hᵢ/V)∫facet i (1−x₀·p) dA with plane distance Hᵢ, using Hᵢ dA=ρ³ dΩ. On the directions unique to i, 1/X≤ρ≤1, x₀·u<1, and 1−ρ x₀·u≥min(1,1−x₀·u). The normalized area density of z=x₀·u is 1/R₀ on its range. Integrating min(1,1−z) from the highest possible z down over area m gives J. Use V≤4π/3 to conclude. For example, on the symmetric three-tip fork before its centroid exclusion at 4.775, the checker proves weights of at least 0.0028 at each of the three deep tips and 0.0027 at the short tip.

Extract the companion archive and run `python -B -S check_cap_moments.py` with Python 3.10 or later and assertions enabled. The standard-library replay reconstructs the area bounds, the radial intervals, and every published centroid contradiction. Its list of 253 earlier unrestricted polar exclusions has a pinned digest and can be rebuilt from the separately released polar tree certificates. For the map count, run `node cap_hamilton_screen.cjs --transfer=child-final-catalog.json --output=regenerated.json`, then `node check_cap_hamilton.cjs --transfer=child-final-catalog.json --reference=regenerated.json --range=0,633`.
