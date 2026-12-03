# Three possible face trees at seventeen edges

Research directed by Taylor Bereiter. Mathematical development, computation and independent internal checks with OpenAI Codex. December 3, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** A convex homogeneous 17-edge polyhedron with exactly one stable and one unstable equilibrium, both nondegenerate and in the nondegenerate prize class, cannot have the canonical rooted face tree with parent list \(0,1,2,3,4,5,4,0\) for faces 1 through 8. Face 0 is the stable face. This removes one of the four previously admissible tree shapes. Each surviving tree is a path with two arms at the root, or has a single branch point away from the root at which both children are leaves.

In the fixed census, the excluded tree accounts for **8,953 of 70,543 assignments**. The remaining 61,590 comprise 29,476 assignments on a path with arms of lengths 7 and 1, 18,372 on a path with arms of lengths 6 and 2, and 13,742 on the tree with a fork five steps from the root. They span 514 layouts, 39,999 rooted physical corner trees and 77 pairs of corner-tree and face-tree shapes. A single layout admits multiple assignments. The certified bounds on the minimum edge count remain **17 through 278**. [Earlier face-tree census](stable-face-support-width.md) · [Prize problem](https://doi.org/10.26493/1855-3974.2120.085)

## Why the individual wall centers matter

Write the centered solid as \(q_i\cdot x\le1\), normalize \(|q_0|=1\), and stand it on face 0. Let \(p\) be a highest vertex, \(A=-q_0\cdot p\), and \(c_i\) the area centroid of face \(i\). If \(b_i\) is the fraction of the volume in the pyramid from the volume centroid to that face, put \(u_i=4b_i\). Then \(\sum u_i=4\), \(\sum u_iq_i=0\), and \(\sum u_ic_i=0\). The last identity follows by decomposing the solid into these pyramids. Their individual volume centroids are \(3c_i/4\).

Previously derived weights \(w_{hi}=(27/40)u_i(1-q_h\cdot c_i)\) encode the mean slack of wall \(h\) averaged over face \(i\). Write \(w_{ii}=0\). The new constraints require all nine of these means for face \(i\) to arise at the *same point* \(c_i\). They also require the second moment of vertical position on that face to agree with the range allowed by this mean. [Underlying area and volume identities](nine-face-pyramid-masses.md) · [Preceding height and contact certificates](five-roof-height-interval.md)

## A single contact at the top of the actual solid

The incident normals of \(p\) form a polar face containing \(-q_0/A\). Triangulate that face and select a closed triangle containing this point. On an interval \(a\le A\le H\), rescale its barycentric coordinates to nonnegative \(r_j\) satisfying \(H\sum_jr_j q_j=-q_0\) and \(\sum_jr_j=A/H\). The fourth index denotes the unused weight \(1-A/H\). This applies when the point lies on a side of a triangle and when several vertices attain the maximum height.

Use the common vectors \(q_0,\ldots,q_8,y\), with \(y=2p/41\), and the wall-specific vector \(S_i=2c_i/41\). Each vector has norm at most one by the preceding centered-radius bound. Take Gram matrices of these vectors weighted by \(u_i\) and by \(u_ir_j\). Summing the four children gives the parent matrix for face \(i\). Restricting to the common vectors and summing over \(i\) gives four times the original \(r_j\)-weighted matrix. Also \(\sum_i u_ir_j q_i=\sum_i u_ir_j S_i=0\). Dotting \(H\sum r_jq_j=-q_0\) with every common vector and with \(S_i\), after multiplication by \(u_i\), links the top point to the centroids of **every face**. The weight definition gives \(80w_{hi}=54u_i-1107u_i q_h\cdot S_i\). [17-edge centered-radius bound](seventeen-edge-radius-20-5.md)

If \(x\) belongs to polygonal face \(i\), then \((3c_i-x)/2\) also belongs to it. Triangulate from \(x\). The area-weighted average of the midpoints of the opposite edges equals \((3c_i-x)/2\). This applies to \(x=p\) on the three contact walls and to the perpendicular foot \(x=q_0\) on the stable face. The checker uses the support inequalities and norm bounds for these additional points. Nonnegative multiples of the published tree inequalities and of the depth-specific cone-volume floors remain valid for each corresponding weight.

## First and second moments on the same face

For wall \(i\), form the rank-one positive semidefinite matrix \(u_i g_i g_i^T\) with
\[
g_i=(1,\ q_0\cdot c_i/3,\ldots,q_8\cdot c_i/3,\ 0).
\]
Every entry involving two wall evaluations is already expressible through measured first moments, since
\[
u_i(q_h\cdot c_i)(q_d\cdot c_i)
  =(u_i-40w_{hi}/27)(q_d\cdot c_i).
\]
It suffices to impose positive semidefiniteness and the stated linear identities. Dropping the rank-one condition enlarges the set of possibilities and preserves every actual solid.

Let \(s=q_0\cdot c_i\), and let \(Y=q_0\cdot X\) for a uniform point \(X\) on face \(i\). The original area-moment blocks supply \(u_i E[Y^2]\). Jensen gives \(s^2\le E[Y^2]\). On a two-dimensional convex polygon every nonnegative affine function \(d\) obeys \(E[d^2]\le3(E[d])^2/2\) by Berwald's inequality. Apply this to both \(1-Y\) and \(H+Y\). When a point of the face has \(d=0\), triangulation from that point additionally gives \(E[d^2]\ge9(E[d])^2/8\). Indeed on a triangle with vertex values \(0,v,w\), the first two moments are \((v+w)/3\) and \((v^2+vw+w^2)/6\). Average over the fan and apply Jensen. [Berwald's inequality and its integral formulation](https://arxiv.org/abs/2210.04438)

On a top wall this last inequality says \(8\operatorname{Var}(Y)\ge(s+A)^2\). Throughout \(a\le A\le H\) its right-hand side is at least \((s+a)^2-(H-a)^2\), since \(s+A\ge0\). A wall adjacent in the tree to face 0 has a point at \(Y=1\), giving \(8\operatorname{Var}(Y)\ge(1-s)^2\). These are linear inequalities in the lifted first- and second-moment entries. Each actual solid satisfies them in the angular and incidence branches where they are used.

## Exhaustion and replay

The prior proofs give \(27/10<A\le3\) on this tree and exclude 47 of the 56 possible triangles throughout the interval. They also remove subintervals on the nine other triangles. The new archive supplies 29 further certificates. For each of those nine triangles the old and new closed intervals cover \([27/10,3]\). Consequently no highest vertex exists with the proposed tree, a contradiction. No fitted coordinates for the solid enter this proof.

The checker reconstructs every new integer linear combination and checks 6,977 positive-definite matrices in each of two pivot orders with zero rounding charge. It checks all interval endpoints and each intervening open interval. A separate selection of 31 new certificates gave the same coverage. Exact polygon controls check the moment and reflection identities, including equality and zero-weight cases. The independent census also removes the tree by its branching pattern directly.

Extract the [new proof and surviving census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-wall-tree-exclusion.zip) and put the [preceding height archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-roof-height-interval.zip) in a directory called ARCHIVES. Run the following from the extracted folder with Python 3.11 or later.

    python -B -S check_facet_variance_geometry.py
    python -B -S replay.py ARCHIVES --full

To independently rebuild the surviving assignments from the branching pattern, also put the [earlier upright census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-upright-joint-census.zip) and [highest-wall archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-roof-highest-wall.zip) in ARCHIVES and run:

    python -B -S census/recount.py ARCHIVES

The sorted surviving assignments have SHA-256 <code>b166180543db831c3f2727f09bb9c32a84e6c5728b5eaab03fd1cc097f004987</code>.
