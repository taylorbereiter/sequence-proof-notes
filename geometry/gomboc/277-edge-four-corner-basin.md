# A four-corner obstruction on two 277-edge solids

Research directed by Taylor Bereiter, with construction, proof development and independent computational checks by OpenAI Codex. The rational solids descend from Tancredi Schettini Gherardini’s MIT-licensed construction. This computational preprint awaits external review. [Upstream construction](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce)

A previous deformation reduced the downhill slope at a surplus corner of a 277-edge solid by a factor between 346 and 347. Both endpoints have one stable face, one saddle and two unstable corners. We find that a neighboring corner has only one uphill edge, which leads straight back to the surplus corner. Four nearby corners form a group that must retain an unstable corner until a larger geometric change occurs. The certified neighborhoods in which two unstable corners persist are larger at the refined endpoint. [Original construction and slope comparison](cap-collapse-near-misses.md) · [Coordinates and exact replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-277-four-corner-basin.zip)

Let $R$ be the maximum distance of a vertex of the indicated reference solid from its uniform volume centroid. Each entry below is a sufficient radius, expressed as a **percentage of that solid’s own $R$**. At least two strictly unstable corners remain throughout each neighborhood. The first row fixes the solid. In every other row the body may change and its uniform centroid is recomputed.

| Allowed change | Starting solid | Refined solid |
|---|---:|---:|
| Move the reference point inside the same solid | 5.22345522% | 5.45670098% |
| Move all labeled vertices after aligning centroids, keeping the same adjacency | 0.39355577% | 0.41194050% |
| Move all labeled vertices in the original frame, keeping the same adjacency | 0.22767646% | 0.23793270% |
| Change the filled body in Hausdorff distance after aligning centroids, with arbitrary topology | 0.12739903% | 0.13873156% |
| Change the filled body in Hausdorff distance in the original frame, with arbitrary topology | 0.01244430% | 0.01355085% |

The first row uses a strict radius. The displayed values in all rows are rounded down. Labeled vertex distance means the largest Euclidean motion of any one corner. Hausdorff distance at most $d$ means that each point of either filled solid is within $d$ of the other solid. These are sufficient persistence bounds for two particular solids. The verified prize upper bound remains 278 edges.

There is also a global distinction for both fixed hulls. The same interior point $c=(1/3,1,0)$ gives exactly one rest, no saddle and one tip on **both** if treated as the center of mass. Every interior reference point satisfying the necessary homogeneous centroid condition $-(P-c)\subseteq3(P-c)$ has at least two rests or at least two tips. Thus physically relocating the mass to that point would change the uniform-density problem.

For a wall $n\cdot x\le h$, the depth condition gives $4n\cdot c\le3h+\min_{x\in P}n\cdot x$. In each hull 329 boxes suffice to check the resulting domain by recursive subdivision. There are 172 leaves outside the admissible interior, 111 leaves with two disjoint unstable groups, five leaves with two disjoint stable groups, and 41 internal subdivision nodes. An independent checker tests the linear inequalities at all eight corners of every terminal box. This global test applies to the two supplied hulls with their geometry held fixed.

It follows that some open Hausdorff neighborhood of each fixed hull excludes simultaneous uniqueness for **every depth-admissible pole** of every nearby convex polyhedron. The size of this additional neighborhood is unspecified. Indeed, if $K_i\to P$ and the admissible poles $c_i$ converge to $c$ along a subsequence, continuity of support functions passes the depth inclusion to $P-c$. The poles lie in uniformly bounded bodies. Their limit is interior because reflection in a boundary point would send part of the full-dimensional body across a supporting plane. At $c$ the exact cover gives two strict local radial maxima of $P-c$ or of its polar. Isolate each maximum in a small closed ball whose bounding sphere has strictly smaller radial values on the body. Compactness and Hausdorff convergence preserve the strict separation from that sphere, so a maximum remains in each ball for all sufficiently large $i$. For the polar case the centered bodies contain a common positive-radius ball, so their polars converge as well. Two polar maxima give two stable physical faces.

### Why the tiny slope can be misleading

Write $g$ for the centroid, $v$ for the surplus corner, and $w$ for its neighbor in the nearly neutral direction. For any two distinct points,

$$
(v-g)\cdot(w-v)+(w-g)\cdot(v-w)=-\|w-v\|^2.
$$

Only one direction along this edge can be uphill. In the refined solid, $w$ has a positive radial derivative toward $v$ and negative derivatives along both its other edges. Moving the small derivative at $v$ through zero would therefore leave a peak at $w$ if those two other derivatives remained negative.

The larger trapped group comprises the corners with incident wall labels $\{76,123,127,128\}$, $\{124,125,127\}$, $\{125,127,128\}$ and $\{76,125,128\}$. Every one of its five outgoing edges is strictly downhill. The farthest corner within this group also has strictly negative derivatives toward its neighbors inside the group, by the identity above or by expansion of squared norms. It is therefore a strictly unstable vertex. A separate group consists of the original peak $\{55,67,86,108,118,122\}$ with six outgoing edges.

At the refined endpoint, all eleven outward-edge cosines are below $-0.0855797089$. In any deformation with the same adjacency and only one unstable corner, at least one of these eleven edges must lose its downhill sign. The sum of the changes in direction of its source radial ray and its outgoing edge must exceed **4.9 degrees**, by the spherical triangle inequality and $\sin(4.9^\circ)<0.0855797089$. Here each radial ray is taken from that body's own centroid.

### Checking displacements

For one of the eleven outward edges set $x=v-g$, $d=w-v$ and $D=-x\cdot d>0$. Moving the reference point by less than $D/\|d\|$ preserves the downhill sign. For a deformation of the vertices, suppose the source radial displacement has size at most $a$ and the edge vector changes by at most $b$. The new radial derivative increases by at most

$$ a\|d\|+b\|x\|+ab. $$

With centroids aligned, a maximum labeled vertex movement of $eR$ permits $a=eR$ and $b=2eR$. Without prior alignment the same bound on $b$ holds, while $a$ may also include the centroid displacement.

For the latter displacement put $\eta=eR/r$, where $r$ is the radius of the centroid-centered inscribed ball of the reference body $P$. With its centroid at the origin, a body $K$ within Hausdorff distance $eR$ lies between $(1-\eta)P$ and $(1+\eta)P$. Write $L=(1-\eta)^3$, $U=(1+\eta)^3$ and $W=\operatorname{vol}(K)/\operatorname{vol}(P)$. Integrating the position vector of $K$ by comparison with the inner or outer concentric copy gives an upper bound of $(1+\eta)R\min(W-L,U-W)/W$ on centroid motion. The last ratio is at most $(U-L)/(U+L)$. The checker substitutes these bounds into the eleven inequalities with rational upper bounds for the radii.

### Allowing changes in topology

For each solid we supply a plane and a surrounding closed slab. Two vertices lie on opposite outer sides of the slab, both farther from the centroid than all points in the slab by more than twice the certified Hausdorff distance. For any centered perturbation within that distance, the plane still cuts the perturbed body into two portions, each with a point farther out than its entire planar section. A maximum of distance on each portion therefore lies strictly on its own side of the plane. It is a local maximum on the full body and a strictly unstable vertex. The centroid-displacement estimate converts the centered result to the original coordinate frame. [Earlier separating-slab theorem and proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-filled-body-hausdorff-traps.zip)

Extract the archive and run `python -B replay.py` with Python 3, NumPy and SciPy. One reconstruction clips all pairs of supporting planes and checks the extrema of the body in the slab. Another builds the boundary independently, computes a different volume-centroid enclosure and checks the slab in a tetrahedral subdivision. The second route verifies 340 candidate section points on the starting solid and 333 on the refined solid.
