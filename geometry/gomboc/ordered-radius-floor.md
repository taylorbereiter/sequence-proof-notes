# A nine-face solid with one stable face needs a radius ratio above 5.18

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

Let $P$ be a full-dimensional homogeneous convex polyhedron with nine faces, precisely one stable face and nondegenerate equilibria. About its volume centroid let $R$ denote the largest distance to a vertex and $r$ the smallest distance to a supporting plane. Then **$R/r>259/50=5.18$**. This strengthens the previous bound of $41/8=5.125$ for every such solid. In particular a seventeen-edge prize candidate must satisfy $5.18<R/r<20.5$. The minimum edge count remains open. [Previous lower bound](width-41-over-8.md) · [Upper radius bound](seventeen-edge-radius-20-5.md)

## Ordering the cap radii

Center $P$ at its centroid and take its polar $Q$. Normalize its farthest vertex $q_0$ to have length one. Suppose the radius ratio is at most $K=259/50$. The ball of radius $1/K$ about the origin lies in $Q$. For the following spherical calculation multiply the polar by $K$. Each of its vertex vectors $x_i=Kq_i$ covers the unit directions $u$ for which $x_i\cdot u\ge1$. Together these caps cover the unit sphere. Radii decrease in the order of the labels.

The preceding classification at $R/r\le21/4$ leaves six possible complete diagrams. Each is the same tree with a single leaf beside the long root branch. The leaf can occupy six different positions in the radius order. For each order partition its inverse radius into 16 groups of grid bins. Every earlier label then has inverse radius at most the group's upper endpoint, and every later label has inverse radius at least its lower endpoint. [Complete diagram classification](nine-face-ordered-width.md)

On each tree edge, the increased squared-radius condition bounds the angular separation of the endpoint caps. An existing integer table bounds the area that the child cap can add beyond the parent. Fix a candidate inverse-radius bin at one vertex. Maximizing these increments down each subtree and then from its parent side gives an upper bound for the whole sphere area with that particular bin. Discard a bin only when the upper bound is below the area required. Propagating the radius order further shrinks the surviving integer intervals. The verifier reconstructs this table at 360 radial bins and 12,288 angular subdivisions. A finer, separately regenerated 900-bin table supplies bounds for the unrestricted tree. [Cap increments and area bounds](cap-centroid-path.md)

## A margin for an alternate parent

Suppose $j<i$, and replace the edge from $i$ by one to $j$. Write $U$ for the global upper bound on the cap area of the resulting tree *if this alternate comparison were uphill*, in units of $2\pi$. Suppose $U<2$. Put $\rho=|q_i|/|q_j|$, $\theta_0=\arccos\rho$ and $g=\pi\min(1/2,2-U)$. The actual angle between these vectors is at least $\theta_0+g$.

Indeed, the bound for a cap union is the area of its root cap plus the sum of the child-cap additions beyond their parents. Only the replacement edge can fail the angle hypothesis. Rotating its child cap to the angle $\theta_0$ can change its addition by at most $\delta/\pi$ in the chosen units, with $\delta$ the excess angle. A circle of fixed height about the rotation axis loses at most an azimuthal interval of length $\delta$. Integrating over its full height interval of length two gives the claim. All other edge increments are bounded separately at their original radii. Since the actual union has area two, $\delta\ge\pi(2-U)$. [Spherical rotation estimate](cap-centroid-path.md)

Let $G_{ij}=q_i\cdot q_j$. Taking cosines yields

$$
G_{ij}\le G_{ii}\cos g-\sqrt{G_{ii}(G_{jj}-G_{ii})}\sin g.
$$

When the cap table is computed at $K_0=21/4$, $G_{jj}\le K_0^2G_{ii}$. Thus the square root is at least $(G_{jj}-G_{ii})/K_0$. The code rounds the resulting linear bound outward using rational Taylor inequalities. Seven replacement-tree shapes supply such bounds on the 260-by-4096 grid.

## Connecting the face centroid to the resting point

Let $c_0$ be the area centroid of the stable face. Its resting point is $q_0$. Planar centroid asymmetry puts $(3c_0-q_0)/2$ in the same face. Dividing this point by $K$ gives a vector of length at most one. It lies on the known scaled support plane and inside every physical halfspace. Its inner products also encode the polar opposition coefficient of that face for every selected row. The two sides of a transverse diameter in $Q$ are convex combinations of the nine normals. The certificates enforce these relations simultaneously with the area bounds and original volume-centroid equations. [Stable-face centroid proof](stable-foot-weight-census.md) · [Polar volume coefficients](coupled-opposition-weights.md)

Some cases distinguish the label minimizing $q_0\cdot q_i$. Its value is at most $-1/3$ because $-q_0/3\in Q$. The established path-angle bound rules out any label whose depth is at most three. The checker enumerates every remaining minimizer, allowing ties. Some certificates also use rational fits by an affine plane. The archive lists every fitted table and checks its inequality before using the integer multipliers. [Path-angle inequalities](nine-face-weighted-arrow-census.md) · [Plane fit](plane-width.md)

The verifier covers all six radius orders and every surviving interval and minimizer choice. It checks 25 certificates and 2,525 positive definite integer matrices beyond the six-order prerequisite. Extract the archive and run the two commands below with Python's standard library and assertions enabled. [Proof data and arithmetic replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/nine-face-ordered-radius-floor.zip)

    python -B -S audit_ordered_polar_width.py
    python -B -S audit_ordered_radius_floor.py 5.18
