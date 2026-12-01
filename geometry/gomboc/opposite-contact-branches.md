# A shallow opposite contact requires two different branches

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. Computational preprint awaiting external review.

Let a rooted tree carry vectors in Euclidean space. Write $x_0\ne0$ for the root, and require every child $y$ of $x$ to obey $y\cdot x\ge |y|^2$. Depth counts edges to the root. An arm is the set of descendants of one child of the root, including that child. Consider a convex combination of tree vectors equal to $-\lambda x_0$ with $\lambda\ge1/3$. If every vertex given positive weight has depth at most four, then **vertices at depth four in at least two distinct arms must have positive weight**. In fact, for every specified arm, the total weight on depth-four vertices outside that arm exceeds $4/27$. The statement holds for every number of vertices and every Euclidean dimension.

## Three small rational certificates

Fix one arm, let $x_1$ denote its first vertex, and put $v=x_0+x_1/2$. Then $v\cdot x_0>0$. The following three bounds use the same direction. The checker subtracts each listed nonnegative combination of child-parent quantities $y\cdot x-|y|^2$ from $v\cdot(z+c x_0)$ and verifies that the remainder is a positive definite quadratic form. The multipliers follow the edge order in the middle column. A shorter path may repeat its last vertex, producing a zero child-parent quantity. [Exact rational checker](check_opposite_branches.py)

| Endpoint $z$ | Edges in order, from parent to child | $c$ | Multipliers |
|---|---|---:|---|
| Up to four steps in the chosen arm | $0\to1,1\to2,2\to3,3\to4$ | $8/25$ | $(1,2,3,5)/2$ |
| Up to three steps in another arm | $0\to1,0\to2,2\to3,3\to4$ | $8/25$ | $(2,6,11,20)/9$ |
| Four steps in another arm | $0\to1,0\to2,2\to3,3\to4,4\to5$ | $41/100$ | $(4,16,22,33,47)/22$ |

Each row proves $v\cdot z>-c\,v\cdot x_0$, because $x_0$ is nonzero. The root itself satisfies the first bound. If $w$ is the mass at depth four outside the chosen arm, taking the scalar product of the convex combination with $v$ gives

$$
\frac13\le\lambda<\frac8{25}(1-w)+\frac{41}{100}w,
\qquad w>\frac4{27}.
$$

Choose any arm carrying depth-four mass to see that a second arm must also carry some. A distribution with no depth-four mass already violates the displayed inequality.

## Which opposite facets remain possible

In a polyhedron centered at its uniform volume centroid, the ray opposite any corner $x_0$ meets its boundary at $-\lambda x_0$ with $\lambda\ge1/3$. A face containing this point expresses it as a convex combination of the face vertices. The same holds for each triangle containing it in a triangulation of the face. Thus every such face or triangle either contains a depth-five-or-deeper corner or contains depth-four corners from at least two different arms. These statements also apply in the polar about the original centroid, since its convex hull has the same factor-three inclusion. [Centroid inclusion](centered-radius-affine-variation.md) · [Earlier single-arm bound](opposite-depth-five.md)

Of the 46 possible rooted ten-corner shapes after the unrestricted centroid test, **44** have at most one arm reaching four steps. In those 44, every opposite-contact facet and every triangle containing the contact must contain a corner at depth five or greater. The two exceptional shapes have maximum depths $(5,4)$ and $(4,4)$ on their two root arms. The latter is already excluded in every complementary tree pair on a seventeen-edge prize candidate. [Unrestricted ten-corner classification](primal-coupled-673.md) · [Complementary five-edge theorem](five-corner-shadow-steps.md)

The sole remaining exception for a seventeen-edge complementary tree is a simple ten-corner path, rooted five steps from one end and four from the other. It has exactly two depth-four corners. If a polygonal facet containing the opposite-ray contact has only shallow corners, those two corners must be **joined by a true edge of the facet**. If they were nonconsecutive, triangulating the facet from any third corner would produce no triangle containing both. Some triangle of that triangulation contains the contact, contradicting the two-arm result. The joining edge and the eight intervening tree edges form a simple cycle through nine distinct corners. Realizability of this exception remains open.

Run `python -B -S check_opposite_branches.py` in the extracted packet to check all three quadratic forms and the 44-of-46 count. The checker also accepts the original ten-corner proof ZIP as a command-line argument and verifies its pinned digest. [Proof packet, rational checker and retained signatures](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/opposite-contact-two-branches.zip)
