# Ten uphill comparisons on nine faces force a large outer radius

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

Consider a uniform convex polyhedron with nine faces, a unique stable face and the nondegenerate comparisons of the nine-face census. Measure the largest distance to a corner, $R$, and the smallest distance to a face, $r$, from the volume centroid. If $R/r\le8$, the polar vertices admit at most nine uphill comparisons. The eight compulsory comparisons count toward that total. An uphill comparison from $q_i$ to $q_h$ means $q_i\cdot(q_h-q_i)>0$ and can connect a pair of polar vertices even when they are not joined by an edge. [Earlier ten-arrow ceiling and enumeration](nine-face-weighted-arrow-census.md) · [Reduction to six ten-arrow patterns](stable-foot-weight-census.md)

The six surviving patterns give the following individual lower bounds. In each row the actual ratio must strictly exceed the tabulated value.

| Ordered pattern | Lower bound on $R/r$ |
|---|---:|
| 5 | 8 |
| 20 | 12 |
| 24 | 8 |
| 26 | 12 |
| 30 | 8 |
| 35 | 12 |

### Using the area centroids

Normalize $r=1$, let $q_0$ denote the largest polar vertex, and write the original solid as $q_h\cdot x\le1$. The stable face $F_0$ contains its tangency point $b=q_0$, with $|b|=1$. Suppose $R\le K$. Write $u_j$ for four times the fraction of the physical volume in the pyramid over face $F_j$ with apex at the volume centroid. The geometric weights are $W_{hj}=\tfrac34u_j(1-q_h\cdot c_j)$, where $c_j$ is the area centroid of $F_j$. The existing lifted model contains $G=(q_h\cdot q_i)$, the common weights multiplied by $G$, and the common opposition identities. The certificates add these two uses of physical points. [Geometric weight identities](coupled-opposition-weights.md)

1. For a selected face $j\ne0$, include the vector $y_j=c_j/K$ in the common Gram matrix. Its length is at most one. Its products obey $Kq_j\cdot y_j=1$, $Kq_h\cdot y_j\le1$ and $4W_{hj}=3u_j(1-Kq_h\cdot y_j)$. For the stable face, take $y_0=(3c_0-b)/(2K)$. The two-dimensional centroid inclusion puts $Ky_0$ in $F_0$. Its support and length bounds also hold, and $4W_{h0}=u_0(3-G_{h0}-2Kq_h\cdot y_0)$.
2. A separate positive semidefinite matrix can impose the radius bound on each of the nine area centroids. For face $j$, take the Gram matrix of the nine polar vertices followed by $y_j$ as defined above. Multiply it by $u_j$ and increase the last diagonal entry to $u_j$. The upper-left block is $u_jG$. For $j\ne0$ its last column has first nine entries $(u_j-4W_{hj}/3)/K$. For $j=0$ these entries are $(3u_0-4W_{h0}-u_0G_{h0})/(2K)$. Consequently every matrix entry is already a linear expression in the lifted variables. The positive semidefinite condition imposes all the corresponding quadratic-form inequalities at once.

For patterns 20, 26 and 35, the known signs of $q_h\cdot c_0$ give $G_{h0}+2Kq_h\cdot y_0\le-1$ for the specified labels. The stable-centroid displacement gives $|y_0|^2\ge52/(27K^2)$. The replay includes the independent sign certificates used by its six radius tests. [Derivation of the angular bound and signs](stable-face-centroid-offset.md)

The comparison $|q_8|\ge1/K$ follows because the most distant physical supporting plane meets the solid within the ball of radius $K$. An additional check available whenever a face $i$ has a sole possible uphill parent $h$ uses a physical point $v$ on their common edge. Both $q_i\cdot v$ and $q_h\cdot v$ are one. For every real $t$, Cauchy–Schwarz gives $\|(1+t)q_i-tq_h\|\ge1/K$ because $|v|\le K$. Squaring this inequality at rational $t$ gives linear constraints on the Gram matrix.

All weights used in the ordinary Gram blocks are nonnegative and at most one. The nine extra matrices have entries of absolute value at most $u_j\le1$. These bounds allow an integer dual certificate with a strictly smaller rounding charge than the normalized contradiction. The checker verifies positive definiteness using fraction-free elimination and computes the entire charge.

The conclusion applies regardless of edge count or the number of unstable corners. It gives a necessary condition for each of the six patterns. Run `python -B -S verify.py` in the extracted archive to reproduce the six row bounds using the Python standard library. [Exact certificates and standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-radius-from-centroids.zip)
