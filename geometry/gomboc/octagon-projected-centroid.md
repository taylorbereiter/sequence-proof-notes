# Why one eight-sided planar example cannot be lifted unchanged

Research directed by Taylor Bereiter with OpenAI Codex. December 2026. Research note awaiting external mathematical review.

Let K be the convex hull of the eight planar points in the accompanying checker, in their stated cyclic order. No homogeneous convex polyhedron with K as its section by a plane of reflection has exactly one stable and one unstable equilibrium. The result applies to all choices of roof heights and every number of off-plane vertices. The eight-sided planar polygon does have one strictly stable edge and one strictly unstable corner about the origin.

The orthogonal projection of a mirror-symmetric convex body onto the mirror equals its section K. The lengths of the perpendicular chords form a nonnegative concave function h on K. The projected uniform centroid is therefore the barycenter C of K with density h. This remains true for the projection of a general convex body. For a mirror-symmetric mono-monostatic polyhedron all planar radial support equilibria lift to equilibria of the solid, and the unique radial minimum and maximum are in the mirror. Thus the section must have one stable edge and one unstable vertex relative to C.

## A directional bound for every concave thickness

Fix an in-plane linear functional d. Let a minimize d on K, let m be the maximum of d on K, let M be the maximum of h, and let A be the area of K. Triangulate K by the fan from a to its boundary edges. In a triangle with opposite edge bc define δ=m−max(d(b),d(c)).

On a ray from a exiting at B, write x=a+t(B−a) for 0≤t≤1. The function h(x)/t is nonincreasing by concavity and h(a)≥0. The ray's area density is proportional to t. The mean of t with density t·h(x) is therefore at most 3/4. Indeed under probability density 3t², the increasing function t and the nonincreasing function h(x)/t have nonpositive covariance, and the mean of t is 3/4. Because d(B)≥d(a), the conditional mean of d is at most (d(a)+3d(B))/4. Consequently every fiber in triangle abc loses at least 3δ/4 relative to the baseline (d(a)+3m)/4.

For each edge of K take an inward affine slack ℓ, positive on the interior, and define

    g(x) = min over edges of ℓ(x) / max over K of ℓ.

If h(p)=M and 0≤g(x)<1, then y=(x−g(x)p)/(1−g(x)) belongs to K by the slack inequalities. Concavity gives h(x)≥g(x)M. The case g(x)=1 follows by continuity. In a fan triangle T let z be its barycenter. The integral of h on T is at least area(T)h(z)/3, by summing triangular cones from z to its three sides and using h≥0 at the side. Also ∫_K h≤MA. It follows that

    d(C) ≤ (d(a)+3m)/4 − Σ_T area(T) g(z_T) δ_T / (4A).

Every number here is rational for rational vertices and rational d.

## Excluding all equilibrium labels

For each possible stable edge f and unstable vertex u, split f at its orthogonal foot. On both boundary arms toward u every step from x to y must satisfy (x−C)·(y−x)≥0. The foot's membership in f imposes two further linear inequalities in C. Use their closed forms and intersect them with K by exact rational half-plane clipping. The resulting chambers are empty for 59 of the 64 pairs.

Of the other five pairs, (1,5) and (1,6) require a larger y-coordinate than the directional upper bound. Pair (5,2) requires a larger negative y-coordinate. Pairs (6,2) and (7,2) require a larger x-coordinate. In particular the upper bound on x is −13474046154103/48864039840395, while pair (7,2), the one realized at the origin, requires x≥−44/281. The checker prints a strict separating rational inequality for each pair and checks that all five disappear.

Run `python -B check_octagon_centroid_lifts.py` using stock Python 3. The proof addresses this specified polygon. Changing its planar vertices can change all three centroid bounds.
