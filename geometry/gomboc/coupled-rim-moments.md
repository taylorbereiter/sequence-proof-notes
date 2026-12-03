# Two moving rim corners on the 276-edge precursor

Taylor Bereiter and OpenAI Codex, 3 December 2026. The construction descends from Tancredi Schettini Gherardini's polyhedral construction. The archive preserves its attribution and license.

Consider the specified uniform convex solid with 151 vertices, 276 edges and 127 faces. Its resting faces are 0 and 59. On polygon 125 the four consecutive corners B,V,C,Z have three triangular side faces sharing the same apex A. We move V and C freely in the plane of 125 while fixing every other vertex and refitting all three triangles. The results below concern configurations that keep the original faces, incidences and convexity.

**Result.** Every such placement that keeps the original volume centroid has at least two strictly stable faces. The same conclusion holds throughout the four-dimensional region below when the volume centroid moves with the solid. This gives an obstruction to removing the extra rest by a coupled change of two neighboring corners. The certified homogeneous upper bound remains 278 edges.

### The four coordinates

Put the affine plane coordinates B=(0,0), Z=(1,0), and set the old V=(0,1). Write d for twice the positive area of the quadrilateral B,V,C,Z and (G/3,H/3) for its planar centroid. Set u=d/H−1. Subscript 0 means the original rational precursor. The region in the theorem is

$$0<t<1,\qquad .9\le u/u_0\le1.1,\qquad |G-G_0|\le0.1,\qquad .9\le H/H_0\le1.1.$$

If V=(x,h), C=(y,k), the positive signed triangle contributions to twice the area are d−k=hy−xk and k. The vertical moment gives dH=(d−k)h+dk, so k<H<d since strict convexity also gives h<d. Put t=k/H and r=(1+u)(1−t)/(1+u−t). The horizontal moment gives dG=(d−k)x+dy+k. Solving these equations gives

$$V=(-u+(G-1)r,Hr),\qquad C=(1+u+(G-2)t,Ht).$$

Thus the interval test covers every admissible rim shape having those moments. Only configurations in which the fixed face layout is genuine enter the conclusion. In particular the limiting quadrilaterals at t=0,1 need not be genuine.

### The physical centroid

Write M for six times the old physical volume, g₀ for its volume centroid, a,b for physical A,B, and Dₓ,Dᵧ for the two chart directions. Let K=|det(a−b,Dₓ,Dᵧ)|. Removing the old pyramid over B,V,C,Z and adding its new one changes six times the volume by KΔd. The mean of a uniform pyramid is one quarter of its apex plus three quarters of its base centroid. The true new center therefore satisfies

$$4(M+K\Delta d)(g'-g_0)
= K[\Delta d(a+3b-4g_0)+D_x\Delta(dG)+D_y\Delta(dH)].$$

The source verifies that the normal of wall 125 has nonzero dot product with a+3b−4g₀. Taking its dot product in the identity shows that g′=g₀ forces Δd=0. Independence of Dₓ,Dᵧ forces both remaining moment changes to vanish. Conversely those equalities preserve the center. In particular every fixed-centroid placement lies on the entire single-parameter locus u=u₀, G=G₀, H=H₀. Here g₀ is the uniform center of the rational precursor in this packet.

### How the inequalities give two stable faces

For a convex facet with outward normal n and an oriented boundary edge x→y, its center projection lies strictly on the inner side of that edge if n·[(x−g′)×(y−x)]>0. The face is strictly stable when every edge passes. A cluster of faces has a strictly stable member if every test on its exterior boundary passes. Indeed choose a member whose supporting plane is at minimum distance dᵢ from the interior center. At its shared edge with another member j, its foot has projection dᵢ nᵢ·nⱼ strictly below dⱼ because the unit normals differ and dᵢ≤dⱼ. The test across that edge passes. All the remaining tests on the chosen face are exterior boundary tests. The argument uses distinct true face planes.

For the fixed-centroid locus, clearing the denominator (d₀−tH₀)² gives signed polynomials of degree at most four for the three triangular faces. To see the degree bound, V is affine divided by an affine function of t and C is affine. The normal of each triangle and the cross product (x−g₀)×(y−g₀) each have a numerator of degree at most two over that affine denominator. Rational interpolation and subdivision in the Bernstein basis certify seven intervals by a single stable triangle and an eighth by the cluster test. The disjoint fixed face 0 stays strictly stable there.

For the four-dimensional region, the checker evaluates the centroid identity by interval arithmetic with integer bounds rounded outwards at scale 2⁹⁰. For each box in (u,G,H) it first tries two strictly stable untouched polygons. Otherwise it subdivides t and proves stability of face 0 together with one of the three refitted triangles, possibly using the cluster criterion. It subdivides the three moment coordinates as needed. All interval boxes include their common boundaries. Exactly 1,623 boxes certify two untouched faces and 534 remaining boxes certify the second test on 15,808 intervals of t. The computation needs no numerical optimizer or tolerance assumption.

### Two exact physical controls

Both examples use t=3/4 and keep all 276 edges. At the original moments there are exactly two stable positions, one saddle and one unstable position. When u and H are multiplied by 1001/1000 and G is increased by 1/1000 there are exactly 30 stable positions, 41 saddles and 13 unstable positions. The checker reconstructs both hulls from integer planes, reintegrates their centers using two volume triangulations, and verifies every contact sign. The archive includes reports from two earlier independent full-solid verifiers.

The standalone replay uses Python's standard library. From the extracted directory run `python -B -S replay.py`. [Certificate and inputs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-coupled-rim-moments.zip) · [Rational precursor](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-two-face-tip-pocket.zip) · [Underlying equal-moment rim construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-triangular-wall-strips.zip)
