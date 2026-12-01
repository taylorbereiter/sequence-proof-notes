# Searching whole intervals of shapes

Research directed by Taylor Bereiter with OpenAI Codex, December 1, 2026. External mathematical review is pending.

Given two rational convex solids A and B, take all the points (1−t)a+tb with a in A and b in B. Their set is again a convex solid. For 0<t<1, its face structure stays fixed. Its equilibrium counts at its own homogeneous volume centroid can change. With the method below, each decision about an equilibrium on this interval is the sign of a polynomial of degree at most four. Subdivision can sometimes certify a whole family in just a few steps. [Source coordinates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-whole-blend-search.zip)

## Constructing the surface

The supporting face of a Minkowski sum in a given direction is the sum of the two supporting faces in that direction. An output facet therefore comes from an input facet or from two nonparallel edges. The code enumerates the input normals and the two possible cross-product directions for each edge pair. For an edge-edge facet it tests that the candidate normal is inside both edge normal cones. A direction on a cone boundary is already an input facet normal. Projecting the exposed sums onto a coordinate plane and taking their planar convex hull gives the vertices and the face cycle. Each extreme vertex of the sum has a unique decomposition into a vertex of each summand. The same cycles and the same vertex labels work for every strictly positive choice of the two weights.

The checker also allows B to be a segment. In that case a new facet comes from an edge of A parallel to the supporting plane of the segment. The zero-volume segment occurs only at the excluded endpoint t=1.

## Checking all mixing proportions

Each labeled vertex x(t) moves linearly. Each facet normal n and the direction of every true edge are constant over the open interval. Triangulate each facet and cone each triangle to an interior origin. Its signed sixfold volume is a cubic polynomial. Its first volume moment is one quarter of its volume times the sum of its three nonzero vertices, a polynomial of degree at most four. Thus V is a positive cubic or lower-degree polynomial and the moment M has degree at most four. The vector Vx−M is polynomial and points from the physical centroid toward x.

A vertex is strictly unstable when every incident outward edge direction from the neighbor toward the vertex has positive dot product with Vx−M. For a face with normal nᵢ and original support hᵢ(t), put bᵢ=Vhᵢ−nᵢ·M. Its perpendicular foot lies inside the face exactly when |nᵢ|²bⱼ−(nᵢ·nⱼ)bᵢ>0 for each adjacent face j. Every test is a polynomial of degree at most four.

Five rational evaluations determine each polynomial. The checker converts these to exact Bernstein coefficients. On the interior of an interval, nonnegative coefficients with at least one positive coefficient prove strict positivity. A box with two strict resting faces or two strict unstable corners cannot contain a qualifying body. Otherwise the checker can determine the two counts, split the interval or return it as unresolved after its depth limit. A nondegenerate qualifying configuration persists on an open neighborhood of any internal subdivision endpoint. Every candidate used as a construction is individually checked by two exact hull and equilibrium implementations.

## Outcomes

Four blends of small rational constructions have respectively 162, 212, 225 and 233 edges. The exact checker excludes **every positive mixing ratio** in each of the four families. The 108-edge family obtained by extruding the 76-edge cut roof along (1,2,−3) is excluded throughout as well. The certificates cover the five families with 16 terminal intervals. These conclusions concern the stated coordinates and relative orientations.

For a positive control we extruded the known 278-edge example along (1,2,−3). The new solid has 181 faces, 384 edges and 205 corners. The search found a dyadic interval 0<t<2⁻²¹ passing the two strict-extremum counts in the packet’s normalization, and both exact verifiers confirmed one stable, zero saddles and one unstable equilibrium at t=2⁻²². This interval provides a guaranteed subset of the allowed lengths. The example tests detection of a narrow interval. The project upper bound is still 278 edges.

For a symmetric extrusion P+[−d,d], a cheaper preliminary calculation is available. Write Aᵢ for the outward area vector of face i and cᵢ for its area centroid. The added volume is Σ|Aᵢ·d|. The added first moment is Σ|Aᵢ·d|cᵢ. To see this, partition the added layer into the prisms swept out by the faces. Their centroids are cᵢ±d/2. The terms with d/2 cancel because the outward area vectors sum to zero. For a fixed direction these formulas reduce the sign tests to quadratics in a suitable length parameter. The included numerical screen uses those events to propose lengths for exact recertification. The general quartic checker supplies the interval proofs above.
