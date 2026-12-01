# A covariance bound on each polar centroid weight

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. The result below is a consequence of the affine subspace concentration theorem of Freyer, Henk and Kipp. External mathematical review is pending.

Let P be a full-dimensional convex polytope of uniform density with centroid zero in dimension d. Write Σ for the covariance of a uniformly distributed point p in P. Vertex xⱼ of the polar represents the face Fⱼ given by xⱼ·p = 1. Let sⱼ equal the area of Fⱼ times its supporting distance from zero divided by the volume of P, and let cⱼ be its face centroid. For q in the polar put Wⱼ(q) = sⱼ(1 − q·cⱼ). Then

$$
(1+q^{\mathsf T}\Sigma x_j)W_j(q)\;\le\;\frac{d+1}{d+2}.
$$

In three dimensions this has a useful consequence. A coefficient exceeding 4/5 requires negative covariance between the linear measurements q·p and xⱼ·p. The earlier individual upper bound for a coefficient allows values above one, so such a coefficient constrains two face directions simultaneously. [Definition of the centroid weights](coupled-opposition-weights.md)

## Proof

Form the (d+1)-dimensional polytope K of points (p,t) with p in P and 0 ≤ t ≤ 1 − q·p. Its volume equals that of P by centering. Integrating p(1 − q·p) gives the horizontal component −Σq of its centroid. The vertical side above Fⱼ has d-dimensional volume equal to the area of Fⱼ times (1 − q·cⱼ). Its perpendicular distance from the centroid of K is the original supporting distance multiplied by (1 + qᵀΣxⱼ). The cone from the centroid to that side therefore occupies the fraction (1 + qᵀΣxⱼ)Wⱼ(q)/(d+1) of K. A side of zero volume contributes zero. For every genuine side, the single-facet case of the affine subspace concentration theorem in dimension d+1 bounds this fraction by 1/(d+2). [Freyer, Henk and Kipp, Theorems 1.1 and 1.2](https://arxiv.org/html/2207.08477v1)

When q = xᵢ and i ≠ j, equality holds exactly when P is a pyramid on Fⱼ. Indeed equality forces K to be a pyramid on the vertical side, so all bottom vertices outside Fⱼ project to a single point. Conversely, if P is a pyramid on Fⱼ, every other facet contains the apex, so the height over that apex is zero and K is a pyramid on the vertical side. A simplex thus attains the bound.

The bottom face of K gives a second application. Its distance from the centroid is the mean height of the points in K, equal to (1 + qᵀΣq)/2 by integration. At q = xᵢ, this gives xᵢᵀΣxᵢ ≤ d/(d+2), with equality exactly for a pyramid on Fᵢ. Indeed the bottom face can be the base of a pyramid in K precisely when there is just one original vertex of positive height.

For a three-dimensional nonpyramid there cannot be four faces for which every pair (i,j) satisfies max(Wⱼ(xᵢ),Wᵢ(xⱼ)) ≥ 1. All six pairwise covariances would then be at most −1/5, and the four diagonal covariances are strictly below 3/5. The variance of the sum of the four measurements would be strictly negative.

The rational checker computes Σ by integrating over tetrahedra with their apex at the volume centroid. It checks the bounds, the stated equality cases, and additional interior choices of q on its supplied examples. Run `python -B -S check_opposition_matrix.py`. [Exact checker](check_opposition_matrix.py)
