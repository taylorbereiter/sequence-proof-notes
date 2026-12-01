# Bounding the mass lost when a corner of any degree is removed

Research directed by Taylor Bereiter. Proof development and computational checks with OpenAI Codex. December 2, 2026. Research note awaiting external mathematical review.

Take a vertex $v$ of a convex three-polyhedron $P$ and form the convex hull $K$ of all the other vertices. The volume of $P\setminus K$ can be calculated using just $v$ and its cyclic list of edge neighbors. Project the neighbor rays onto a plane crossing the tangent cone to form a convex polygon. For each triangulation $\tau$ of this polygon, lift the triangle vertices back to their physical neighbors. Form a tetrahedron from each lifted triangle and $v$. Then

$$ |P|-|K| = \min_\tau \sum_{abc\in\tau} |\operatorname{conv}(v,a,b,c)|. $$

At degree three there is a single term. At degree four either diagonal may give the smaller sum. Coplanar neighbors can give ties. The polygon that is triangulated is the planar vertex figure. The physical neighbors themselves can be noncoplanar. This result uses the usual visible-facet description of inserting a point into a convex hull. The argument below makes the volume formula and its use with uncertain diagonals explicit. [Barber, Dobkin and Huhdanpaa, *The Quickhull Algorithm for Convex Hulls*](https://www.cs.princeton.edu/research/techreps/264)

## Why the minimum gives the removed volume

Translate $v$ to the origin. Choose a linear functional $h$ strictly positive on all other vertices. Intersect the tangent cone with the plane $h=1$. The extreme points $u_i$ of this planar polygon are precisely the normalized edge neighbors $u_i=a_i/h(a_i)$. Every point $x\ne v$ has a direction $u=x/h(x)$ in the polygon, and a positive height $h(x)$ along that ray.

The map $x\mapsto (u,1/h(x))$ preserves convex combinations as sets. In fact, if $x=\sum_i\lambda_i x_i$, its image uses the convex combination with weights $\lambda_i h(x_i)/h(x)$. Conversely these weights determine $\lambda_i$ by normalizing their quotients by $h(x_i)$. Along a fixed direction the highest reciprocal height is the nearest point to the deleted vertex.

Every other, nonneighboring vertex $b$ lies strictly beyond $\operatorname{conv}(v,a_1,\ldots,a_d)$ along its ray. A point of that hull distinct from its listed vertices could not itself be an extreme point of $P$. Therefore the lifted $b$ lies below even the *lowest* reciprocal height over its direction in the convex hull of the lifted neighbors. Adding the lifted nonneighbors leaves the upper boundary unchanged. This upper boundary is a concave piecewise-affine function on the projected neighbor polygon. Triangulating each of its planar faces uses only neighbor vertices and yields a triangulation $\tau_*$ of that polygon. Coplanar faces on the upper boundary can be triangulated either way.

On each ray the far end of $P$ lies in $K$ since $P=\operatorname{conv}(v,K)$. The portion lost is the initial segment ending at the first point of $K$, up to boundary conventions. Over a triangle of $\tau_*$ these initial segments fill the tetrahedron from $v$ to its three lifted neighbors. Different triangle interiors are disjoint in direction. For any other triangulation, each lifted triangle still belongs to $K$. The initial segment of each ray reaches $K$ by the time it meets that triangle. Its tetrahedral union therefore contains the removed region, proving the minimum formula.

## Simultaneous deletions and equilibrium estimates

If the corners in a set $I$ are pairwise nonadjacent, removing one leaves every other corner in $I$ with the same neighbors. To see this at $w\in I$, all its original neighboring vertices remain. Their edge directions generate the original tangent cone at $w$. The new cone contains those directions and is contained in the original one, so the cones coincide. The old supporting edges persist and no new extreme ray arises. Thus the sequential deletions have disjoint interiors and each removes its original corner region. Their volumes add. In particular a lower bound on the total omitted volume gives an inequality for **every** simultaneous choice of local triangulations, including when the correct diagonals are unknown.

There is also a first-moment inequality for a homogeneous solid. Normalize $|P|=1$ and take a linear projection $L$ with mean zero on $P$. Suppose the retained hull has mean projection at least $t>0$. If its volume is zero, the same argument below uses its zero integral. Then

$$ t\le \int_{P\setminus K}(t-L)_+\le \sum_{v\in I}\sum_{T\in\tau_v}|T|\,\mathbb E_T[(t-L)_+]. $$

The left inequality follows by integrating $t-L$ over the omitted region and using $\int_KL\ge t|K|$. The right follows because the chosen tetrahedra cover that region and the integrand is nonnegative. A known lower bound for each vertex projection bounds the tetrahedral expectation above, by monotonicity in the four vertex levels. This supplies linear inequalities in actual tetrahedron volumes for the search. [Computing each tetrahedron's hinge expectation exactly](shallow-hull-tetrahedra.md)

For layout 502, corner 6 is incident to all three triangular faces and has link $0,7,8,9$. Its two candidate cones split along $0$–$8$ and $7$–$9$. Both sums are available in every realization. The accompanying verifier independently reconstructs convex hulls from supporting planes with exact determinants. It checks 369 local triangulations over 41 vertices on five integer fixtures and 117 independent multiple deletions. The examples include noncoplanar links giving different sums and coplanar ties. Run `python -B -S e17dual_vertex_cap_check.py` from the extracted archive. [Exact geometric fixtures and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-vertex-deletion-volumes.zip)
