# Why one covariance test leaves two seventeen-edge balance patterns open

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. Computational research note awaiting external mathematical review.

Fix the eight reference corners of seventeen-edge layout 0 and vary its other two corners over the remaining sector at $C$, allowing arbitrary invertible affine transformations. Two patterns of uphill steps remain possible in this family. **For each pattern, an explicit rational certificate proves that the constant-weight test defined below cannot eliminate it.** The existence of either pattern on a physical body remains open. The minimum edge count is unchanged. [Earlier sector theorem and coordinates](affine-fiber-seven-eighths.md) · [Exact data and standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-remaining-sector-covariance.zip)

## A common bound on the metric

For a solid $P$ of uniform density write $J(P)=\int_P(x-g)(x-g)^T\,dx$, where $g$ is its centroid. In direction $u$, $u^TJ(P)u=\min_a\int_P(u\cdot x-a)^2\,dx$. Thus inclusion $K\subseteq P\subseteq H$ gives $J(K)\preceq J(P)\preceq J(H)$ in the positive-semidefinite order.

Take $K$ to be the convex hull of the eight fixed corners. For $H$, take the hull at the maximum first-tip parameter $t=1/3$ and the second-tip position $(C+A)/2$ in the earlier sector coordinates. The first tip moves on the segment from fixed vertex 8 to its endpoint. Of the four vertices of the second tip's sector, the other three lie in the closed fixed triangle 359. Hence $H$ contains every admissible position of both tips. Both bounding solids have positive volume.

If an affine map $L$ produced exactly one stable face and one unstable corner, the covariance of $LP$ would have largest-to-smallest eigenvalue ratio at most 81. The eigenvalues of $LJ(P)L^T$ are those of $J(P)^{1/2}L^TLJ(P)^{1/2}$. After choosing a positive scalar multiple of $M=L^TL$, inversion and the inclusion bounds give the simultaneous necessary conditions

$$J(H)^{-1}\preceq J(P)^{-1}\preceq M\preceq 81J(P)^{-1}\preceq 81J(K)^{-1}.$$

The test retains the first and last bounds on $M$ over the entire sector. The actual inertia $J(P)$ varies with the two tip placements. [Covariance theorem](affine-spectral-covariance.md)

## The constant-weight test

The two surviving trees have atlas codes 95537 and 124209. For each tree let $A_i$ be the symmetric matrix for a signed necessary comparison, oriented so that $\operatorname{tr}(MA_i)\ge0$. Include uphill steps, distance order between the two leading corners and all others, and downhill comparisons supplied by the earlier rooted-tree exclusions. Every physical edge direction outside the union of the two trees must also have a nonpositive uphill comparison. A strictly uphill alternative cannot form a cycle, because it strictly increases squared distance along the edge. Rerouting the corresponding step would produce a third tree. The farthest vertex itself has no strictly uphill neighbor. These rules give 66 and 64 distinct signed comparisons respectively.

Use the published cubic Bernstein expansion after division by the positive length parameters on the two colliding edges. Write $A_{ij}$ for its 160 coefficient matrices for row $i$, with $j$ indexing the two intervals and the triangle. A natural exclusion would assign fixed nonnegative weights $w_i$, at least one positive, then show $\sum_i w_i\operatorname{tr}(MA_{ij})\le0$ for every coefficient $j$ and every $M$ between the common bounds, with enough strictness to contradict the physical comparisons. Even this weak coefficientwise bound is impossible.

The archived data give nine pairs $(j_k,M_k)$ with positive integer weights $d_k$ for each tree. Each rational $M_k$ lies strictly between the common bounds after the same global change of scale. For every signed comparison $i$ the verifier establishes

$$\sum_{k=1}^{9}d_k\operatorname{tr}(M_k A_{i,j_k})>0.$$

Multiplying by any candidate $w_i$ and summing gives a strictly positive total. At least one of the nine pairs must therefore violate the proposed coefficientwise bound. The two certificates use six and seven distinct Bernstein controls. A control is a polynomial coefficient and need not correspond to a physical tip placement. Point-dependent covariance bounds, parameter-dependent weights, and direct tests of simultaneous physical inequalities remain open approaches.

The Python standard-library replay rebuilds the body inertia from tetrahedral centroids and their second moments, verifies the two matrix inequalities by rational principal minors, and reconstructs the Bernstein controls by division at positive interpolation nodes. From the extracted archive run `python -B -S affine-fiber-covariance-check.py`.
