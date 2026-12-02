# Two independent corner attachments in every remaining seventeen-edge layout

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**Every one of the 549 layouts at the published cutoff can be built from an eight-vertex convex core by attaching tetrahedra to two disjoint triangular faces.** Once the physical core and the desired face incidences are fixed, the allowed positions of the two new corners form exactly a Cartesian product of two relatively open polyhedral sets. Either position can be chosen independently of the other. Their volumes and first moments add to those of the core. [Cutoff and exact input solids](chain-chart-atlas.md) · [Standalone proof, exact coordinates and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-disjoint-ear-products.zip)

For one **fixed physical core**, twelve still-open layouts are achieved by changing only the two new corners. Twelve is also the largest coverage of any one marked core *type* in this census. The uniform center of mass changes with the two corners. On all thirteen displayed completions, one common edge can be ruled out as the pair of farthest corners under every invertible affine change.

## Independent attachments to a fixed core

Let $K$ be any full-dimensional convex three-dimensional polytope. Let $S$ and $T$ be two triangular facets with no common vertex. Choose affine functions $s,t$ that vanish on their respective facet planes and are negative inside the polytope. Let $Q$ be the intersection of the closed supporting halfspaces of every other facet of $K$.

There is no point $x\in Q$ with both $s(x)\ge0$ and $t(x)\ge0$. Indeed, choose $y\in S$, so $s(y)=0$ and $t(y)<0$. Along $[x,y]$ there is a point with $t=0$ and $s\ge0$. Join it to any $z\in T$, for which $t(z)=0$ and $s(z)<0$. This gives a point of $Q$ with $s=t=0$. Such a point belongs to both disjoint facets, a contradiction.

Let $a$ violate the halfspace of $S$ and satisfy all other core halfspaces. Let $b$ independently violate that of $T$ and satisfy all the others. The preceding argument gives $t(a)<0$ and $s(b)<0$. On the segment from $a$ to $b$, the zero of $s$ comes strictly before the zero of $t$. The intervening segment belongs to $K$ and satisfies $s,t<0$. It may be in another supporting plane if the two tips are cofacial.

The hull of $K$ and $a$ is $K\cup\operatorname{conv}(a,S)$. To see this, intersect each segment from $a$ to $K$ with the plane of $S$. Its crossing point satisfies every other core halfspace, hence lies in $S$. The same conclusion holds for $b$ and $T$. Since the connector $[a,b]$ passes through $K$, it lies in the union of the two single-tip hulls. Every point of $\operatorname{conv}(K,a,b)$ lies on a segment from $K$ to a point of that connector, within the corresponding convex single-tip hull. Consequently

$$
\operatorname{conv}(K,a,b)=K\ \cup\ \operatorname{conv}(a,S)\ \cup\ \operatorname{conv}(b,T).
$$

The two closed tetrahedra are disjoint. A common point would belong to $Q$ and satisfy $s,t\ge0$. Each meets $K$ only in its own triangular base. If $V_K,V_a,V_b$ denote the three volumes and $g_K$ the core centroid, the new centroid is given by

$$
(V_K+V_a+V_b)g=V_Kg_K
 +\frac{V_a}{4}\left(a+\sum_{v\in S}v\right)
 +\frac{V_b}{4}\left(b+\sum_{v\in T}v\right).
$$

Here the two sums range over the three vertices of each base. For a fixed core each new volume is proportional to the height of its tip above its base.

### Specifying the faces and preserving every corner

For an attachment to $S$, choose which of the other core facet planes contain $a$. Require equality on those planes, strict inward inequalities on all remaining ones, and $s(a)>0$. The allowed set is relatively open and polyhedral in its affine span. The analogous prescription applies independently to $b$. A prescription with an empty set supplies no realization on that physical core.

For a single tip all facets of the reconstructed body can be read directly from these signs. Each core facet $G$ other than the base stays a facet, with $a$ added precisely when its plane contains $a$. If the core facet on the other side of a base edge lies strictly above the tip in its inward halfspace convention (the tip satisfies its inequality strictly), the triangular side over that edge is a new facet. If its plane contains the tip, that triangular side merges with the old facet. This follows from the union with a single tetrahedron: the side and its neighboring old facet meet along the base edge, and are coplanar exactly at equality. Only a core facet meeting the base in an edge can contain the tip. Otherwise its section in the attached tetrahedron would have dimension at most one, whereas adjoining an external point in the plane of its old polygon adds positive planar area.

An arbitrary boundary placement can make an old marked point cease to be a vertex. To impose a particular genuine marked layout, require the single-tip facet incidences to be those of its single-tip hull and require all its old corners to stay extreme. The latter can be checked from incidence alone: the intersection of all facet vertex-label sets containing an old label must be the singleton consisting of that label. If the prescribed signs come from a genuine marked realization, they give the same single-tip facet label sets throughout their nonempty admissible set. Thus the check is made once per prescribed pattern.

For the two-tip hull, an old facet other than the bases acquires precisely the tips in its plane. A new slope facet from $a$ meets the core only on a base edge of $S$. It cannot contain $b$, since the segment $[a,b]$ has a subsegment in $K$ with $s,t<0$. In fact it stays supporting: a plane strictly violated by $b$ would also be violated on the connector immediately after $a$, which coincides there with the single-tip hull. The analogous argument applies to slopes at $b$. These are all facets by the union formula. Equivalently, the two compact added tetrahedra are disjoint, so near any old vertex the union agrees with the core or with just one single-tip assembly. Thus a vertex preserved individually stays extreme in the combined hull. The two tips cannot become adjacent: if their connector were an edge, the first entry into the core would be an old vertex on its open segment, by the single-tip edge structure. They can belong to the same enlarged old face.

If $k$ of the three side planes of the tetrahedron must merge with old facet planes, the admissible tip set has dimension $3-k$ whenever nonempty. These $k$ planes are independent because they are a subset of the three side planes through the apex of a nonflat tetrahedron. In the resulting ten-vertex layout this dimension equals the number of triangular physical facets incident to that tip. A merged side makes a polygon with at least four corners, and each unmerged side gives a triangle.

## Finding removable pairs in the atlas

A simple vertex $a$ has exactly three edge neighbors $u,v,w$. Use their three incident edge rays as affine coordinate axes, with the vertex at the origin and the neighbors at the three unit vectors. The whole solid lies in the nonnegative orthant. Every other extreme vertex satisfies $x_1+x_2+x_3>1$, since the tetrahedron at or below that plane already lies inside the body. The convex hull after deletion has $uvw$ as a true triangular facet. Every segment from $a$ to the retained core crosses the plane within $uvw$, so the removed volume is exactly the ear tetrahedron.

Take two simple vertices with disjoint closed vertex neighborhoods (graph distance at least three). Their six neighbors are distinct and neither tip neighbors the other. Deleting the first ear preserves the second vertex and its three edges: the deleted tetrahedron is separated from the second corner and all its incident edges retain their endpoints. The two resulting base triangles on the eight-vertex core are disjoint. Reversing the deletions recovers individually admissible tips. In particular, doing this to the two ends of volume template 19, with bases labeled $248$ and $359$, proves the product statement for every one of its 172 layouts. [Template 19 and its geometric partition](chain19-coordinates.md)

All 633 types in the original atlas have such a pair, with 2,695 unordered labeled pairs in total. The 549 types at the stated cutoff have **2,269** pairs. On the archived integer realization for each layout the checker independently reconstructs the hull of the eight retained vertices, both single-tip hulls and the whole hull from facet supports. The two tips share an enlarged face in 298 cases. In the other 1,971 cases they share no face.

| Admissible pairs in one layout | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Layouts | 5 | 44 | 133 | 165 | 115 | 68 | 18 | 1 |

| Total free tip coordinates at fixed core | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Layouts whose least-dimensional pair has this value | 23 | 215 | 287 | 21 | 3 | 0 |
| Layouts whose largest-dimensional pair has this value | 0 | 14 | 166 | 289 | 78 | 2 |

Thus 238 layouts permit a pair using at most one scalar at fixed core. In 23 of these both tips are intersections of three core facet planes. The two five-dimensional examples are layout 286, tips 1 and 5 over bases $026$ and $789$, and layout 314, tips 0 and 5 over bases $678$ and $349$. The shape of the eight-vertex core can itself vary in every family.

## Which marked core reaches the most layouts?

Two marked cores are equivalent when a bijection of their eight vertices carries every facet to a facet and preserves the unordered pair of marked bases. The checker maps the marked triples to $012$ and $345$, testing both orders, every permutation of each triple, and both orders on the two other vertices. These $2\cdot6\cdot6\cdot2=144$ labelings exhaust the possibilities. It encodes each facet by the sum of $2^i$ over its labels $i$ and keeps the lexicographically smallest sorted tuple. This canonical form detects precisely face-preserving graph isomorphism, since the vertex–facet incidences determine all edges and faces of a convex three-polytope.

There are **609** distinct marked-core types at the cutoff. The maximum is **twelve distinct recipient layouts**, attained by three types. Each layout is counted once per type even if it admits several bindings. The data record every original tip pair and the eight-vertex map realizing each equivalence.

| Canonical facet masks, including the two bases | Distinct recipient layout IDs |
|---|---|
| 7, 11, 29, 56, 84, 170, 198, 240 | 57, 62, 166, 173, 382, 391, 393, 418, 422, 426, 455, 460 |
| 7, 11, 29, 56, 106, 180, 198, 224 | 54, 60, 146, 165, 360, 362, 388, 397, 407, 437, 438, 457 |
| 7, 27, 56, 69, 73, 134, 178, 236 | 64, 66, 113, 204, 205, 280, 293, 296, 307, 316, 431, 493 |

The first row is realized on **one physical core**. In canonical order its eight fixed integer vertices are

$$
(0,25,0),\ (175,0,385),\ (32,11,0),\ (87,11,154),\
(60,10,72),\ (93,9,162),\ (68,9,92),\ (112,6,208).
$$

These are the eight retained vertices of the layout-57 coordinate example. The archived rational tips give thirteen labeled completions on this core across the twelve listed layouts. For each recipient the checker steps a rational distance outward from a base interior point, edge midpoint or corner while preserving the specified equalities, or intersects the three prescribed planes for a fully determined apex. It then recomputes the exact convex hull of the ten resulting points and verifies every labeled facet.

Extract the archive and run **python -B -S replay.py**. It regenerates every marked type and checks every recipient binding and coordinate example. **python -B -S replay.py --full** also reruns the published input atlas. It uses only the Python standard library. [Download the archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-disjoint-ear-products.zip)

## A shared restriction on the two farthest corners

Edge 5–7 occurs in all thirteen displayed completions of the layout-57 core. In each one, **some third corner is strictly farther from the uniform volume centroid than at least one of 5 and 7**, for every positive definite metric. Thus neither ordering of this edge can give the two farthest corners. This applies to these coordinates and their affine images. Other choices of the tip coordinates and the twelve layouts themselves remain open.

Write $x_i$ for corner $i$ minus the centroid of its own solid. In ten completions, $x_5$ is a linear combination of $x_1,x_2,x_8$ whose coefficients have absolute values summing to less than 0.855. In the other three completions, on layouts 166 and 173, the corresponding sum for $x_7$ in the basis $x_0,x_3,x_8$ is less than 0.807. The triangle inequality shows that at least one vector of the indicated basis has strictly greater norm than the represented vector in every positive definite metric. The checker integrates each centroid from the physical boundary and verifies the coefficients with rational arithmetic.

With the original archive downloaded, run `python -B -S check_shared_core_edge.py gomboc-disjoint-ear-products.zip`. [Standalone checker](check_shared_core_edge.py)

Allowing a projective change of shape reverses the fixed-coordinate restriction. Explicit integer images of the layout-166 specimen put corners 5 and 7 first and second in either order, with a strictly uphill step to the farthest corner. Each image has a second unstable corner elsewhere. The general criterion characterizes exactly when this can be done on any labeled edge. [Ordered-edge theorem and exact examples](ordered-edge-facet.md)

## How many marked cores cover the search?

A list of **128 marked core types** covers all 549 layouts. **At least 124** are necessary if each group is defined by one eight-corner core type and one marked pair of attachment triangles. For the lower bound, assign nonnegative rational weights to 172 layouts. The sum of the weights is $23789/192$, and none of the 609 possible groups contains more than one unit of weight. Any cover therefore needs at least 124 groups. The checker verifies these inequalities and the union of the 128 groups in the explicit list. This measures the number of groups. The number of equilibrium proofs and their computational cost depend on whether an argument can cover varying shapes within or across those groups.

Download the original archive, the checker and the JSON certificate. Put the checker and certificate in the same directory and run `python -B -S disjoint-ear-cover-check.py gomboc-disjoint-ear-products.zip`. [Checker](disjoint-ear-cover-check.py) · [Cover and rational weights](disjoint-ear-cover-benchmark.json) · [Original archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-disjoint-ear-products.zip)
