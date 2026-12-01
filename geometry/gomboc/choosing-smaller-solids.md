# Choosing smaller self-righting solids by their proportions

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

The [multi-path and transport bounds](routing-spherical-directions.md) improve the floor for faithful approximations of the two Fourier-phase examples below to 620 edges.

Let K be the greatest distance from the volume centroid to a corner divided by the least distance from that centroid to a supporting face plane. For a uniform-density convex polyhedron with one nondegenerate stable and one nondegenerate unstable equilibrium, both excessive roundness and excessive elongation rule out constructions. The project’s universal upper limit is K ≤ 27. The following lower bounds on edges hold whenever K is at most the value in the left column. [Universal upper limit](fan-volume.tex) · [Sphere-coverage proof](sky-coverage.md)

| Upper limit on K | Required edges |
| ---: | ---: |
| 1.048 | at least 626 |
| 1.052 | at least 576 |
| 1.075 | at least 396 |
| 1.10 | at least 292 |
| 1.105 | at least 278 |
| 1.20 | at least 144 |
| 1.25 | at least 114 |
| 1.50 | at least 54 |
| 1.75 | at least 34 |
| 2.00 | at least 26 |

The antipodal shadow path in the sphere-coverage proof needs at least π²/(2 log K) vertex endpoints. If it uses n endpoints and the solid has V vertices, its entire sphere coverage in units of 2π is at most

    1 − 1/K + (log K) sqrt(2n)/π + (V−n) I(K).

Here I(K) is the earlier upper bound on the area added by a single child cap. If this expression is below two for every permissible n at a particular V, then the solid has more than V vertices. Apply the same argument to the polar, which has the same ratio K and a single unstable vertex. This also gives more than V faces. Euler’s formula now gives at least 2V edges. The checker uses rational upper bounds for each term. Its logarithm enclosure sums a positive series for twice the inverse hyperbolic tangent with a geometric upper bound on the tail. [Run the table calculation](compact_radius_floor.py) · [Sharp cap-increment checker](check_sharp_cap_increment.py)

## Applying the bound to a recent smooth family

Two examples in Table 5 of Vincent Wesley Couey’s revised Sloan-phase preprint have β=1/40 and phase frequencies k=2 and k=3. Write z=cos θ, η=(3π/2)(z−z³/3), and P=η+a sin(kη). Their fourth-power radial function is 1+4β sin θ cos(φ−P). Their uniform centroid is the stated origin. Indeed the vertical first moment vanishes by azimuthal integration. The complex horizontal first moment is (2β/3) times the integral of exp(i(s+a sin(ks))) over a complete period, by performing the φ integral and substituting s=η. Shifting s by 2π/k multiplies this integral by exp(2πi/k), so it is zero for k=2 and 3. The minimum and maximum radial distances are attained at opposite equatorial directions, hence K⁴=11/9 and K<1.052. [Couey, Table 5 and the radial formula](https://arxiv.org/html/2604.17120v3#S6.SS2)

Consequently every homogeneous prize-class polyhedron that retains K≤1.052 needs at least 576 edges. In particular, this holds for all sufficiently close convex polyhedral approximations of either example that have the required equilibria, since the volume centroid and centered radii converge. A successful shape substantially altered during simplification can leave this range. The result does not presume that a particular meshing procedure preserves the equilibrium counts.

## Which constructions merit a closer look?

Five exact uniform-density constructions have two stable faces, one saddle edge and one unstable corner. Their edge counts are 27, 28, 36, 37 and 132. The first three have K above 500, so they need a large change of proportions even to enter the admissible range. The 37-edge and 132-edge solids have K approximately 9.80 and 6.55, respectively. They are starting geometries for changing the unwanted second stable face while retaining the unstable corner. These observations place no upper bound on the prize minimum below the certified 278-edge example. [27-edge exact check](binary14-allpairs.json) · [Uniform-centroid radius calculation](measure_centered_radii.py) · [Current prize bounds](README.md)

No invertible affine transformation of the 27-, 28- or 36-edge specimen can give the required equilibria. The three certificates cover all 14 possible unstable corners in each specimen. Their verifiers replay 5,055, 7,508 and 65,195 branches ending in contradictions, respectively. The 37-edge specimen also has no qualifying affine image. Its proof covers all 19 corners. This makes independent changes to its corners or faces essential when using it as a starting shape. [Affine exclusions and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-27-28-affine-orbit-exclusions.zip) · [36-edge supplement](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-36-affine-orbit-exclusion.zip) · [37-edge proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-37-affine-orbit-exclusion.zip)

No invertible affine transformation of the original 132-edge tent attains the prize conditions. The proof replays 816,211 contradiction leaves covering all 67 possible unstable corners. Together with the earlier 27-, 28-, 36- and 37-edge proofs, this excludes the entire affine family of every one of the five original near misses. Other realizations with the same faces remain possible. [132-edge affine exclusion and verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-132-affine-orbit-exclusion.zip)

Subsequent wall adjustments preserve 132 edges on one example and 174 edges on two others. The best extra-face peak-to-saddle ratio in the new 132-edge construction is in [2.337126, 2.337127]. At 174 edges it is in [2.199879, 2.199880], with both consecutive ratios of principal standard deviations below three. The extra stable face persists in every example. [Three coordinate sets and exact checks](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-132-and-174-edge-wall-refinements.zip)

Independent adjustments to tent walls produced a 174-edge solid with two stable faces and one unstable corner. Its extra stable face has a peak-to-saddle radius ratio between 2.210427 and 2.210428, down from 2.375483 to 2.375484 on a comparable 132-edge deformation. The value one is the limit at which this extra resting position can disappear. Both consecutive ratios of principal standard deviations are below three on the 174-edge example. [Coordinates, measurements and both equilibrium verifiers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-174-edge-tent-near-miss.zip)

Domokos and coauthors also described a 34-edge pyramid with two stable faces and one unstable corner. A shape in that family must cease to be a pyramid to meet the prize conditions, by the project’s theorem on homogeneous pyramids. [Published 34-edge example, Figure 11](https://arxiv.org/pdf/1810.05382#page=23) · [Pyramid obstruction](pyramids.pdf)
