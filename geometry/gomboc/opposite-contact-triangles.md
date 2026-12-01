# Locating the boundary opposite the stable face

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Fix the stable face of a homogeneous nine-faced polyhedron in the nondegenerate equilibrium class. Measure perpendicular distance to its plane and mark a farthest corner. The depth-five condition eliminates **1,594,966** choices of that marked corner beyond the previous depth-four test in the frozen seventeen-edge census. Two independent enumerators agree on all 582 layouts. Every one of the 2,334,012 labeled tree pairs in that census still has at least one eligible corner after this test. [Depth-five theorem](opposite-depth-five.md) · [Original census and its precise scope](six-pattern-layout-screen.md)

| Choices being counted across the frozen tree pairs | Off the stable face | With an incident face of depth ≥4 | With an incident face of depth ≥5 |
|---|---:|---:|---:|
| Any marked corner | 14,574,626 | 13,144,248 | 11,549,282 |
| The specified unstable corner serving as the marked corner | 1,601,204 | 1,356,941 | 1,102,130 |

The following geometry gives finer restrictions on triangles at the contact. For each of the six polar trees, canonically number its nonroot vertices from 1 to 8 as in the prerequisite archive. There are 56 triples of these labels per tree. **58** of the resulting 336 labeled triangles cannot contain the opposite-ray boundary contact at any radius ratio. With the centered radius ratio at most 20.5, which holds for seventeen-edge prize candidates, **99** are excluded. Both figures count specified triples; the remainder are unverified. The two counts above for marked corners use just the depth condition. [Radius upper bound](seventeen-edge-radius-20-5.md) · [Six-tree prerequisite](polar-coupled-280.md)

## Probes for triangles

Normalize the polar root x₀ to unit length. Write its opposite boundary contact as −λx₀. The centroid inclusion gives λ≥1/3. In each of the 58 unrestricted exclusions the checker constructs a fixed linear combination v of the nine polar vertices. It verifies that v·x₀>0 and v·(x₀+3xᵢ)>0 for each of the three labels i in the specified triangle. It follows that v·(xᵢ+λx₀)>0 for all three. Their convex hull cannot contain −λx₀.

Each of these four sign claims is a quadratic form on the common vertex vectors. Subtracting the recorded nonnegative multiples of the tree's shadow, angular and previously certified reattachment inequalities leaves a positive definite integer matrix. The fixed vector coefficients are included in each record. [Angular inequalities and shadow trees](polar-coupled-280.md)

## Supporting plane at the contact

A second calculation independently excludes 75 triples at radius ratio at most 20.5, with overlap between the two lists. If the indicated triangle in a polar facet contains the boundary point, choose a unit outward normal n for the facet and write d for its distance from zero. Every polar vertex has projection at most d, with equality at all three labels. Set K=41/2. The polar contains the centered ball of radius 1/K. Thus d≥1/K. Since λ≤1 by normalization and d=−λ x₀·n, we also have d≤−x₀·n≤3d.

The point −x₀/3 belongs to the convex hull of zero and the indicated three vertices. Its four nonnegative barycentric coefficients sum to one. Multiply the common matrix of inner products of the nine vertices and n by each coefficient. These four positive semidefinite matrices sum to the original one. The barycentric vector equation gives a linear identity against each of the ten vectors. The model also applies the bounded centroid opposition equations at x₀ and x₁, each using eight pairs of complementary nonnegative matrices. The checker reconstructs every row from the geometry and verifies the integer separating matrices and their rounding error. Across the two calculations it checks 3,007 positive definite matrices. [Centroid coefficient theorem](sharp-polar-coefficients.pdf)

Extract the archive and run `python -B -S check_opposite_contacts.py` with assertions enabled and Python 3.10 or newer. Run `python -B -S check_opposite_depth.py` for the short depth proof. The embedded 280-tree archive contains its own complete replay. To reproduce the atlas counts with both Rust and Node.js installed, run `python -B -S recount_contact_depth.py`. [Complete archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/nine-face-opposite-contact-triangles.zip)
