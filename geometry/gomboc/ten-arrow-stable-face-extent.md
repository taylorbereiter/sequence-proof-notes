# Ten uphill comparisons force a visibly off-center stable face

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

On a uniform convex polyhedron with nine faces and one stable face, let $b$ be the point where the stable face rests and $c$ the area centroid of that face. Let $r$ be the distance from the volume centroid of the body to the stable face. With the nondegenerate conventions of the nine-face census, ten uphill polar comparisons force $|c-b|>\sqrt{17}\,r/12$. This lower bound is independent of the body's outer radius and edge count. For three of the six remaining patterns the required sideways displacement exceeds six inradii. [Nine-face census](nine-face-weighted-arrow-census.md) · [Previous radius bounds](nine-face-radius-from-centroids.md)

Normalize $r=1$ and use the volume centroid as origin. The resting point satisfies $b=q_0$. The planar centroid inclusion puts the point $p=(3c-b)/2$ inside the stable face. All its points have scalar product one with $b$, so

$$ |p|^2=1+\tfrac94|c-b|^2. $$

| Ordered pattern | Proved $|p|>$ | Resulting $|c-b|>$ |
|---|---:|---:|
| 5 | $6/5$ | $2\sqrt{11}/15$ |
| 20 | $10$ | $2\sqrt{11}$ |
| 24 | $9/8$ | $\sqrt{17}/12$ |
| 26 | $10$ | $2\sqrt{11}$ |
| 30 | $2$ | $2\sqrt3/3$ |
| 35 | $12$ | $2\sqrt{143}/3$ |

To prove each row, assume $|p|\le S$ for the stated number $S$ and introduce the single vector $p/S$. It has length at most one and $Sq_h\cdot(p/S)\le1$, with equality for $h=0$. The area weights obey $4W_{h0}=u_0(3-G_{h0}-2Sq_h\cdot(p/S))$. The lifted Gram model uses these equations together with the extra positive semidefinite matrix for this stable-face point alone. Every other physical point can have arbitrary norm. In particular, the global radius inequality $|q_8|\ge1/S$ is omitted. Each row has a separate integer certificate with 236 matrix blocks. For the three diagrams using earlier strict face-centroid signs, those certificates are included in the replay. [Stable-face weight identities and angle bound](stable-face-centroid-offset.md)

### Additional radius information

The preceding whole-body radius certificates also locate the elongation geometrically. Write $c_j$ for the other eight face area centroids. In the certificates selected for the published radius table, the sole lower bound involving the smallest polar radius follows from $q_8\cdot c_8=1$. The remaining physical radius tests use only $p$ and the $c_j$. None of those six selected certificates uses a bound on edge-intersection points. Thus $\max(|p|,|c_1|,\ldots,|c_8|)$ must exceed **eight** in all six patterns and **twelve** in patterns 20, 26 and 35, even if the farthest corner extends much farther. [Frozen six-case replay](nine-face-radius-from-centroids.md)

When the whole body satisfies $R/r\le41/2$, two further exact certificates for patterns 20 and 26 rule out $|p|^2/(41/2)^2\le1/4$. In the original scale these give $|c-b|>\sqrt{185}\,r/2$. The bound $R/r<41/2$ applies in particular to a possible 17-edge mono-monostatic polyhedron. In pattern 35, a separate certificate rules out $R/r\le14$. [Seventeen-edge upper bound on the radius ratio](seventeen-edge-radius-20-5.md)

Run `python -B -S verify.py` in the extracted archive with assertions enabled to replay the six unconditional extent bounds, the three additional radius results and their prerequisite signs. [Integer certificates and Python checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-arrow-stable-face-extent.zip)
