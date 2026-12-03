# A 17-edge Gömböcedron can have at most one pair of parallel faces

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

**Theorem.** A convex polyhedron of uniform density with 17 edges and exactly one nondegenerate stable and one nondegenerate unstable equilibrium in the Gömböcedron prize class has at most one pair of parallel faces. In particular a construction retaining two pairs of parallel supporting faces of positive area needs at least 18 edges to qualify. The unrestricted minimum remains between 17 and 278.

## Reduction to five possible contacts

An earlier proof rules out three parallel pairs. With exactly two pairs it assigns canonical labels to the nine facets. About the uniform volume centroid write their inequalities as $q_i\cdot x\le1$, with $\|q_0\|=1$ for the resting face. The pairs must satisfy $q_2=-s q_8$, $q_4=-t q_7$, where $11/9<s<19/9$ and $1/3\le t<1$. At a highest corner $x$, put $A=-q_0\cdot x$. The corresponding face of the polar contains $-q_0/A$. Triangulate this face from the vertex labeled 6. At least one closed triangle contains that point. The preceding proof leaves precisely five candidate label triples for this purpose: 346, 356, 456, 468 and 568. This reduction applies to every realization, including one where the point is on a diagonal. [Parallel-pair classification](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/parallel-face-pairs.md) · [Highest-contact proof](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/parallel-pair-highest-contact.md)

## A slab bounds both facet mass and volume variance

Take either facet $h$ of a parallel pair and write $Y=q_h\cdot X$ for a uniform point $X$ in the solid. Its range is $[-1/r,1]$, where $r$ is the distance from the centroid to facet $h$ divided by the distance to its opposite. Write $U_h$ for four times the fraction of volume in the pyramid from the centroid to facet $h$.

Rescale the slab to $0\le y\le1$ and compare with a frustum whose linear section scale goes from 1 to $u$. Choose $u$ to give the same mean height $1/(1+r)$. The square root of the actual area density is concave by Brunn's theorem. Subtract the affine square root of the normalized frustum density. Where the difference is positive is an interval. Equality of mass and first moment forces the actual density to lie below the comparator on both exterior intervals, unless they agree almost everywhere. Continuity from inside at the support planes gives the same upper bound on the actual end-face area. Subtracting a secant line of $y^2$ across the positive interval and integrating shows that the frustum also bounds the second moment from above. [Brunn's concavity principle, Theorem A](https://webs.um.es/jesus.yepes/publicaciones_files/paper_grunbaum.pdf) · [Full frustum comparison](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/retained-centroid-frustum.md)

Integrating the squared linear section scale gives

$$r=\frac{u^2+2u+3}{3u^2+2u+1},\qquad
U_h\le C(u)=\frac{u^2(u^2+2u+3)}{(u^2+u+1)^2},\qquad
\mathbb E[Y^2]\le V(u)=\frac{3(u^4+4u^3+10u^2+4u+1)}{5(u^2+2u+3)^2}.$$

For example, if $g$ is the normalized comparison density on $[0,1]$ with mean $m$, the fourfold pyramid fraction at the upper plane is $4(1-m)g(1)/3$. The variance in the original $Y$ coordinate is $\operatorname{Var}_g(y)/(1-m)^2$. These give $C$ and $V$. The ratio $r$ decreases with $u$. Both bounds increase. With $z=u/(1+u)$, the derivative of $C$ with respect to $z$ is $6z(1-z)^2/(1-z+z^2)^3$. The derivative of $V$ with respect to $u$ is $24(3u^2+6u+1)/(5(u^2+2u+3)^3)$. Limiting values cover a collapsed end of the comparison frustum. The checker uses an outward rational bound for each rectangle, rounding up to a multiple of $1/10000$.

## How the four slab directions constrain one solid

For wall $i$, let $U_i$ denote its fourfold pyramid fraction, $c_i$ its area centroid and $m_i=q_h\cdot c_i$. A uniform point in the pyramid over $i$ is $RZ$, where $Z$ is uniform on $i$ and the independent radial fraction $R$ has density $3R^2$ on $[0,1]$. Thus $\mathbb E[R^2]=3/5$. On every wall the mean square of $q_h\cdot Z$ is at least $m_i^2$. If wall $i$ also touches wall $h$, its variance is at least $(1-m_i)^2/8$. To see this, fan-triangulate the wall from a contact vertex. The planar radial fraction from that vertex has first two moments $2/3$ and $1/2$ and is independent of the sampled opposite edge point. The squared displacement from the contact level therefore has mean at least $9/8$ times the squared mean displacement, giving the asserted variance.

Let $N_h$ contain the distinct walls known to touch $h$ by an edge of the polar ascent tree or at the marked highest corner. The variance bound implies

$$\frac{3}{20}\sum_i U_i\left(m_i^2+\mathbf 1_{i\in N_h}\frac{(1-m_i)^2}{8}\right)\le V(u).$$

The predecessor model already stores $U_i$, $U_i m_i/3$ and $U_i m_i^2/9$ in its scalar moment blocks. The displayed inequality is linear in these entries. For the facet mass inequality, let $G$ be the unweighted Gram matrix of the nine normals and the scaled highest point. The matrix $(C(u)-U_h)G$ is positive semidefinite. We add this condition on the ten common coordinates for each of the four paired walls. Each new block has weight at most one. Rounding $C$ and $V$ upward preserves both inequalities.

## Exhaustion and reproduction

Cover the full closed rectangle $[11/9,19/9]\times[1/3,1]$ for each candidate triangle. Ordinary contact certificates suffice on most of the rectangle. In the remaining regions the mass and variance conditions give contradictions for all four directions considered together. The exact checker verifies **41 certificates and 10,200 integer matrices in each of two pivot orders**. A second program verifies geometric coverage of endpoints, edges and interiors independently, recomputes the slab constants by direct polynomial integration and compares the added matrix coefficients with the geometric formulas. Every rectangle for every triangle is excluded. This proves the theorem without assigning any probabilities to shapes or relying on an optimizer's status.

Extract the archive, then run `python -I -B -S ratio_replay.py --slabs --full` and `python -I -B -S slab_audit.py`. Both commands use standard Python. The first also authenticates and reruns the preceding common-axis and highest-contact packets. The source includes all exact certificates. The general 17-edge census still has 54,780 marked assignments on 506 layouts because a layout can be realized with different facet orientations. [Download the complete proof packet](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-at-most-one-parallel-pair.zip)

The archive has 63,091,348 bytes. Its SHA-256 is `300678ffd59228a7de67cb0b3a3e53177f5dd7e10327a5f85d11ab15ec5a0852`.
