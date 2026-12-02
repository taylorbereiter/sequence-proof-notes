# Two ear volumes determine both missing corners in 518 seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

**In 518 of the 549 layouts at the published cutoff, the eight corners left after two specified deletions and the volumes of the two removed tetrahedra determine the entire solid, including its uniform center of mass.** This holds for every physical realization of each layout. In 27 more layouts just one new corner can move along an open line segment once the two volumes are prescribed. In the remaining four, one new corner can move inside an open triangle. In all 549 layouts, specifying the eight core corners, the two volumes **and the center of mass** uniquely recovers both missing corners whenever those data are feasible. [Previous theorem on independent attachments](disjoint-ear-products.md) · [Exact data and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ear-mass-coordinates.zip)

The eight core corners may vary. The formulas below give the full set of attainable centers for each such core and each admissible mass pair. They leave open which geometries have just one stable face and one unstable corner.

## Only three walls restrict a tip

Let $S$ be a triangular facet with corners $v_1,v_2,v_3$ on a full-dimensional convex polytope $K$. Across each of the three edges is one neighboring facet of $K$. An exterior tip $a$ beyond $S$ that satisfies the three neighboring closed halfspaces **strictly satisfies every other core facet inequality** except the violated base inequality.

In fact, for every $x\in K$, the crossing of $[a,x]$ with the plane of $S$ satisfies the three neighboring halfspaces and hence is in the base triangle. The part of the segment from $x$ to this crossing is inside $K$. If $a$ strictly violated a different facet inequality, take $x$ in the relative interior of that facet. The segment near $x$ would already violate it before reaching the base plane. If $a$ were in the other facet's plane, consider all such $x$ in its two-dimensional relative interior. Projection from $a$ onto the base plane gives a nontrivial interval on the intersection line of the two planes: an open polygon in a plane cannot lie in one ray through $a$. This yields an entire segment in $S$ and the other facet. Distinct true facets sharing a segment share an edge, contrary to the choice of a nonneighbor.

It follows that the single-tip admissible set consists of the exterior of $S$ in its normal direction, cut only by the three side planes. For a prescribed genuine layout, specify which of those planes contain the tip, and impose strict inward inequalities on the others. Those equalities identify merged facets. The earlier face-gluing theorem explains how their incidence pattern preserves the old corners. With two disjoint triangular bases the two tip positions can be chosen independently. [Gluing theorem, including explicit incidence conditions](disjoint-ear-products.md)

## Exact sections at fixed volume

Write $V_K$ for the volume of the core. Use the exterior signed height $h(x)$ scaled to equal $\operatorname{vol}(\operatorname{conv}(S,x))/V_K$ on exterior points. This is affine, vanishes on the base plane, and is positive outside. The dimensionless number $h=h(a)$ is the ear-to-core volume ratio. On each adjacent core wall choose its affine inward slack $\ell_i$, vanishing on the edge opposite $v_i$ and normalized by $\ell_i(v_i)=1$. On the plane of $S$ these are its three barycentric coordinates. Thus for some scalar $c$ fixed by the physical core,

$$\sum_{i=1}^3\ell_i(x)=1-c\,h(x).$$

Choose any displacement $d$ with $h(x+d)-h(x)=1$. Write $b_i=\ell_i(x+d)-\ell_i(x)$ and $D=d-\sum_i b_i v_i$. At prescribed exterior height $h$ the allowed corners are exactly

$$
a=hD+(1-ch)\sum_{i\in I}\theta_i v_i,\qquad
\theta_i>0,\quad \sum_{i\in I}\theta_i=1.
$$

Here $I$ consists of indices whose walls have *strict* tip slack. Subtracting $hd$ from $a$ gives a point in the base plane with barycentric coordinates $\ell_i(a)-h b_i$, yielding the displayed formula. Conversely that formula has precisely the required height and slacks $\ell_i(a)=(1-ch)\theta_i$ for $i\in I$ and zero for the remaining indices. This argument uses signed barycentric coordinates for the intermediate point $a-hd$.

If $I$ is nonempty the exact height range is $h>0,\ 1-ch>0$. It is $(0,1/c)$ for $c>0$ and $(0,\infty)$ for $c\le0$. At fixed height the positions form the relative interior of a translated, scaled copy of the face of $S$ spanned by $I$; its dimension is $|I|-1$. If $I$ is empty all three walls must contain the tip. This is possible precisely at $c>0,\ h=1/c$, and the position is $hD$. Wall patterns are chosen from the given layout as above. With $k$ merged lateral planes, the remaining position dimension at prescribed height is therefore $\max(0,2-k)$. Equivalently, it is one less than the number of triangular physical facets incident to the tip if that count is positive, and zero otherwise. An earlier triangular-face estimate used the analogous homothetic sections on the *inside* to bound how a solid's volume can be distributed. [Triangular-face mass theorem](triangular-face-mass-slacks.md)

## The full set of possible centers

Use two disjoint bases $S,T$ with tips $a,b$ and ear-to-core volume ratios $h,u$. These ratios describe independent amounts of added volume at fixed core. If the data are instead the fractions $\alpha,\beta$ of the finished solid's volume, then $h=\alpha/(1-\alpha-\beta)$ and $u=\beta/(1-\alpha-\beta)$. Let $B_S$ and $B_T$ be the vector sums of the respective three base corners. For the uniform core centroid $g_K$ and finished centroid $g$,

$$
4(1+h+u)g=4g_K+h(B_S+a)+u(B_T+b).
$$

At admissible fixed ratios, insert the two fixed-height tip sets in this formula. The resulting vector sum describes the exact set of possible centers. Every allowed point is attained, since the choices for the two attachments are independent. For example, the supremum of the projection in a direction $n$, multiplied by $4(1+h+u)$, is

$$
4n\cdot g_K+h\,n\cdot B_S+u\,n\cdot B_T+
h\,H_S(n,h)+u\,H_T(n,u),
$$

where for nonempty $I$,

$$H_S(n,h)=h\,n\cdot D_S+(1-c_S h)\max_{i\in I} n\cdot v_i.$$

Use $H_S(n,h)=h\,n\cdot D_S$ for a tip pinned at the three-plane intersection; use the corresponding formula on $T$. The infimum uses minima in place of maxima. For a fixed direction and prescribed merging pattern the numerators are exact quadratic expressions in the individual ratios, with no $hu$ term. A directional endpoint belongs to the relatively open attainable set if the linear projection is constant there.

When the first tip is fixed by its mass, the other is recovered from a prescribed center by

$$
b=\frac{4(1+h+u)g-4g_K-h(B_S+a)}{u}-B_T .
$$

Checking that this point lies in its prescribed section decides centroid feasibility exactly. For the selected pair in each of the 549 layouts, at least one tip is fixed by its own mass.

## Counting the remaining coordinates

For each of the 2,269 labeled pairs in the published census, take the sum of the two fixed-mass position dimensions. Within each layout choose a pair minimizing that sum, then minimizing the larger of the two dimensions.

| Remaining independent tip coordinates at fixed core and masses | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| All labeled ear pairs | 1,279 | 882 | 106 | 2 |
| Layouts whose selected pair has this dimension | 518 | 27 | 4 | 0 |

In each selected pair with positive dimension all of the freedom belongs to a single tip. Since its mass is positive, the centroid is an affine image of this point with a nonzero scale. This proves the point, segment and triangle descriptions in the headline. It also proves that two attachments with the same core, masses and centroid in the same selected layout coincide as physical solids with these labels.

The 27 segment layouts are 3, 6, 31, 44, 49, 57, 61, 66, 107, 111, 130, 131, 144, 154, 167, 173, 201, 301, 331, 332, 343, 362, 368, 373, 393, 397 and 489. The four triangle layouts are **311, 313, 314 and 486**. The archive names a pair in every layout and records its two base triangles in the original vertex labels. The counts use the 549-layout cutoff of the input atlas. [Coordinate atlas and cutoff](chain-chart-atlas.md)

Extract the archive and run **python -B -S replay.py**. For all 2,269 pairs the checker reconstructs the three normalized wall slacks on each base, the reference tip sections and the true centroid from the core and ear masses. It also independently changes each admissible unpinned mass, selects a point of each new section, tests all nonadjacent core facet planes, and compares the new centroid with direct boundary integration. It verifies the recovery formula and all 549 selected bindings. **python -B -S replay.py --full** also checks the earlier geometric census and chart dependencies. [Download the proof and standard-library replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ear-mass-coordinates.zip)
