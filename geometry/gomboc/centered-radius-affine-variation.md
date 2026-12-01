# Affine variation of the centered radius ratio

Research directed by Taylor Bereiter (@taylorbereiter). Proof and computation with OpenAI Codex. December 1, 2026.

Let P be a three-dimensional convex polyhedron with uniform volume density and centroid at the origin. Let R be the greatest distance from the origin to a vertex, and let r be the least distance to a facet plane. Set κ=R/r. Choose a farthest vertex a and a nearest facet with outward normal q normalized so its plane is q·x=1. Then |a|=R and |q|=1/r.

**Proposition.** Every strictly nondegenerate homogeneous self-righting polyhedron admits arbitrarily small determinant-one affine deformations with the same face lattice and equilibrium counts and a strictly greater κ. If it has one stable face, one unstable vertex and κ>3, its attainable ratios on this affine orbit contain an open interval around κ. For rational input both directions can be realized by rational linear maps.

### Increasing the ratio

Let u=a/|a| and choose a unit vector e perpendicular to both a and q. In three dimensions this is possible even if the two are parallel. The shear A(t)=I+t e uᵀ has determinant one and inverse I−t e uᵀ. The centroid remains at zero. The chosen facet of A(t)P has its original normal q because A(t)^(−T)q=q. Its distance is still r. The vertex a moves to a+t|a|e, whose distance is R√(1+t²). Thus for every real t,

    κ(A(t)P) ≥ κ(P)√(1+t²).

An invertible linear map preserves the face lattice. A nondegenerate stable contact lies inside its facet, and a nondegenerate unstable contact has its radial vector inside its vertex normal cone. The corresponding strict inequalities persist under small changes. Each feature without an equilibrium retains a strict failed supporting or interior-contact test. There are finitely many features. Hence all sufficiently small A(t) preserve the equilibrium classification. In particular, within the strictly nondegenerate class, no specimen attains the supremum of κ at its edge count.

If P is rational, its volume centroid is rational by integration over tetrahedra. Then a and q are rational. Choose a nonzero rational e perpendicular to both, using a×q when this vector is nonzero. The maps I+s e aᵀ give rational determinant-one examples for small nonzero rational s.

### Decreasing and increasing the ratio when κ>3

Every farthest vertex is strictly unstable. For any other vertex b, a·b<|a|² by Cauchy–Schwarz and maximality of |a|. Every nearest facet is strictly stable. Its orthogonal foot lies in the relative interior because the centered ball of radius r meets any different facet plane, of distance at least r and with a different unit normal, strictly away from this foot. Thus one unstable vertex and one stable face imply unique extremal features. Their labels persist for small linear deformations since there are finitely many vertices and facets.

The centered inclusion −P/3⊆P follows directly from a vertex fan. Triangulate each facet that does not contain a and cone its triangles to a. These tetrahedra cover P and have disjoint interiors. The centroid of each tetrahedron is one quarter of the sum of a and its other three corners. Averaging these centroids with volume weights expresses −a/3 as a convex combination of points in P. Convexity gives the inclusion for all of P. Since q supports P and a lies in P, this yields −3≤a·q≤1.

Set v=q/|q| and c=u·v=(a·q)/κ. When κ>3 we have |c|≤3/κ<1. Write w=(v−cu)/√(1−c²). For λ>0 let Aλ have eigenvalues λ, λ⁻¹ and 1 along u, w and their common orthogonal complement. It preserves volume. The product of the length of the transformed vertex and the length of the transformed facet normal satisfies

    |Aλ a|² |Aλ^(−T)q|² = κ² [c²+(1−c²)λ⁴].

This product gives a lower bound on κ(AλP)² for all λ. For λ sufficiently close to 1 it equals κ(AλP)² because the extremal features persist. Its derivative at λ=1 is strictly positive. The ratios realized on both sides of λ=1 therefore include an open interval around κ. For λ≥1 the same marked pair gives the global geometric bound

    κ(AλP)² ≥ 9+(κ²−9)λ⁴.

The equilibrium-preservation statement is local in λ. When the extremal vertex belongs to the extremal facet, a·q=1 and the right side of the bound improves to 1+(κ²−1)λ⁴. For rational P the projectors onto u and w are rational: they are aaᵀ/(a·a) and bbᵀ/(b·b), where b=q−a(a·q)/(a·a). Thus Aλ is rational for rational λ. Rational parameters on either side of 1 give ratios on the corresponding side of κ.

### Differential form

For a symmetric traceless matrix B let A(t)=exp(tB). Where the extremal features are unique,

    (d/dt) log κ(A(t)P) at t=0 = uᵀBu−vᵀBv.

The Frobenius gradient in this determinant-one tangent space is G=uuᵀ−vvᵀ. Its norm is √(2(1−c²)), at least √(2(1−9/κ²)) when κ>3. In particular the variation is quantitatively nonzero throughout that range.

### A reproducible 278-edge example

The companion archive gives one uniformly dense 278-edge polyhedron and two explicit rational determinant-one images. Each has 128 faces, 152 vertices, one stable face, one unstable vertex and zero saddle equilibria. The starting specimen is a rational descendant of Tancredi Schettini Gherardini’s [explicit mono-monostatic polyhedron](https://arxiv.org/abs/2609.07827).

| Image | Rational stretch parameter λ | Certified half-open interval for κ |
| --- | --- | --- |
| Lower | 19999947269/20000000000 | [3.0776791521, 3.0776791522) |
| Original | 1 | [3.0776936677, 3.0776936678) |
| Higher | 100000228859/100000000000 | [3.0777062677, 3.0777062678) |

To keep the rational matrices compact, the computation rounded the two directions to integer vectors before orthogonalizing them exactly. It independently checked the three intervals on the resulting coordinates. The replay reconstructs both matrices, verifies their determinants and their action on every original facet, and recomputes equilibrium and radius certificates.
