# A single candidate face pattern for a 17-edge solid with mirror symmetry

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

**Subsequent result.** A mirror section requires at least eight sides. The heptagonal candidate described below has therefore been excluded for symmetric realizations. Every qualifying solid with a nonidentity symmetry needs at least 20 edges. [Proof](symmetry-twenty.md)

If a homogeneous convex polyhedron with exactly one nondegenerate stable equilibrium, one nondegenerate unstable equilibrium and no degenerate equilibria has 17 edges and a nonidentity Euclidean symmetry, its face pattern must be **number 519** in the project's zero-based atlas. Its mirror section is a heptagon. Its outer-to-inner radius ratio about the volume centroid satisfies **4.85 < R/r < 8**. The elimination of other patterns here applies only to symmetric realizations. Existence for pattern 519 is open.

## How the geometry reduces the atlas

The project's earlier work shows that a 17-edge candidate has ten vertices and nine faces. Rotational symmetry of order at least two requires at least twenty edges. Every symmetry fixes the centroid and the nonzero unstable vertex. An orientation-reversing symmetry restricts to a plane reflection on the orthogonal complement of that vertex direction. Two distinct such symmetries would give a nonidentity rotation. Thus the only possible nontrivial symmetry is a single mirror plane. [Complete nine-vertex exclusion](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-complete.zip) · [Rotation theorem](rotation-orbits.pdf) · [Domokos, Lángi and Várkonyi on symmetry groups](https://doi.org/10.1007/s00605-023-01847-w)

Reflection fixes the unique stable foot and unstable corner. The cross section through the mirror is also the orthogonal projection of the solid. Its equilibrium points lift to the solid, so the section has exactly one stable side and one unstable corner. A centroid inequality and a bound on how much a polygonal side can turn imply that this section needs at least seven sides. [Proof of the seven-side theorem](mirror-seven-sides.md)

The enumeration generates orientation-reversing involutions of each map that fix a vertex and a face. A section corner is either a fixed vertex or the midpoint of an edge whose endpoints are exchanged. Every point of the former kind remains extreme in the section. A point of the latter kind is also extreme because the edge is exposed and its intersection with the mirror is a single point. An invariant facet meets the mirror along a section side, and an edge fixed pointwise is also a section side. This reconstructs the section and the two boundary paths from the stable foot to the unstable corner.

| Section sides | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Eligible combinatorial reflections across all 633 maps | 10 | 33 | 26 | 11 | 1 |

There are 81 candidate reflections on 76 face patterns before the section-size restriction. The lone heptagon is on map 519, where the reflection exchanges the pairs (0,2), (6,7) and (8,9). The fixed vertices are 1, 3, 4 and 5. The fixed faces are 0, 1, 4, 6 and 8. The verifier reports the admissible labeled face and vertex choices. Two separate enumerations give the same section-size counts and mirror permutation. [Atlas, proofs and both enumerators](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/seventeen-edge-mirror-section.zip)

## Further restrictions on the heptagon

Use the notation of the seven-side proof. Let the smaller angular separation of the stable and unstable directions be α. On the longer arm the antipode of the unstable direction occurs at angle π−α and the antipode of the stable direction occurs at π, measuring from the stable foot. The monotone path between these two points has angular turn α and radial gain at most 9/K, where K=R/r. It consists of at most seven straight pieces. The cosine product bound and concavity of log cos give K ≤ 9 cos⁷(α/7). For fewer than seven pieces, one can pad their angles with zeros. Also R cos α ≤ r by the stable support plane. If K ≥ 8 then α ≥ arccos(1/8) > 7/5, and consequently K < 9 cos⁷(1/5) < 8, a contradiction. For exact scalar checks use the degree-six lower cosine Taylor polynomial at 7/5 and the degree-four upper polynomial at 1/5. The existing nine-face width bound supplies K > 4.85. [Lower radius bound and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-width-485.zip)

At least one of the two arms must have six steps, counting the initial part of the stable side as a step. To see this, the longer angular arm supports the two half-turn intervals of the seven-side proof, hence must have at least five steps. If it has exactly five, each half-turn meets all five. Their initial pieces differ in angle by D=π−α. Each piece is strictly between π/10 and 3π/10, so D < π/5. The solid contains the point opposite the unstable vertex at a third of its radius. The stable support plane then gives cos D ≤ 3/K. Since K > 4.85, this violates cos D > cos(π/5) > 3/4. On the heptagon the only remaining pairs of arm lengths are (1,7) and (2,6).

The two verifiers operate on labeled face patterns. A symmetry of a face pattern can also be realized with coordinates that break that symmetry. Such coordinates remain eligible for the general prize search.
