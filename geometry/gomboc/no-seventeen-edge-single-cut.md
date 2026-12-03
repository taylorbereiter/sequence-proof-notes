# No single plane cut of the 278-edge example can give a qualifying 17-edge solid

Research directed by Taylor Bereiter. Mathematical development and computational verification by OpenAI Codex. December 3, 2026. External mathematical review is pending. The reference polyhedron descends from Tancredi Schettini Gherardini's MIT-licensed construction.

**Theorem.** For the specified homogeneous 278-edge polyhedron P and every closed halfspace H, a three-dimensional intersection of P with H having exactly 17 edges cannot qualify for the minimum-edge Gömböcedron prize. The statement covers every placement and orientation of the cutting plane. It does not constrain unrelated 17-edge polyhedra or exclude every intermediate edge count. [Reference specimen](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

## What the cutter has to preserve

A qualifying 17-edge body must have ten vertices and nine faces. First use only the earlier bound of seven corners per face. The new cut face has between three and seven corners. The set K of original vertices strictly inside the retained halfspace must consequently have between three and seven vertices. The graph induced by K is connected. From any vertex where the cutting height is below its maximum there is a true neighboring vertex at a greater height, and the vertices maximizing height form a connected exposed face. The old facets that survive are exactly those containing a vertex of K, so K must collectively touch exactly eight original facets. [17-edge face bounds and classification](small-face-seventeen.md)

For every vertex j outside K with a neighbor in K let m(j) be its number of such neighbors. Let Z consist of those j that lie on the cutting plane and have m(j) ≥ 2. Each old edge leaving K intersects the plane once. At a vertex j on the plane the m(j) intersections coincide. Every crossing in the interior of an old edge is a true new corner. Every old vertex on the plane remains extreme, and has an uphill neighbor in K. Thus the exact necessary count is

$$
\sum_j m(j)-\sum_{j\in Z}(m(j)-1)=10-|K|.
$$

Single-neighbor vertices lying exactly on the plane already contribute one corner. Their positions are allowed throughout.

Growing connected sets one vertex at a time, stopping as soon as more than eight facets are present, gives 1,178 sets meeting exactly eight facets at sizes three through seven. There are respectively 42, 186, 385, 409 and 156. The corner-count equation leaves 139 sets, 166 choices of K and Z, and 675 choices including a highest vertex a of K. Tied highest vertices are included.

## Proof by bounding the cutting plane

Let L be the greatest coordinate range of the fixed vertices K ∪ Z and put $z_j=(x_j-x_a)/L$. Every possible remainder with this choice contains two points at distance at least L. In these coordinates write the retained halfspace as $u\cdot z\le1$. For the other vertices of K impose $0\le u\cdot z_j\le1$, for every neighbor outside K impose $u\cdot z_j\ge1$, and impose equality on Z. These closed inequalities contain every admissible cut of this order. The width in the cutting normal direction is $1/|u|$ in the normalized coordinates. The normalized diameter is at least one.

By the 17-edge diameter theorem, a candidate must have every coordinate of u between −7.594 and 7.594. Of the 675 bounded linear systems, 674 have no solution. The checker takes a basis of the required equalities, extends it to triples of linearly independent boundaries, and tests their exact rational intersections against every inequality. This includes lower-dimensional feasible sets, since a nonempty compact polyhedron has a vertex.

In the one remaining system K consists of vertices 9, 29 and 87 with 87 highest. From the full coordinate ranges of u and the diameter lower bound supplied by the retained vertices, the checker obtains $D/w\ge7.7671$ throughout that system. This contradicts $D/w<7.594$. [17-edge diameter theorem and its independent arithmetic check](seventeen-edge-diameter-7594.md)

## A shorter independent exclusion

The stronger published face classification excludes every face with seven or more corners at 17 edges, forcing |K| ≥ 4. The same incidence count now gives 552 choices. The universal bound $D/w<9$ gives a larger coordinate cube. Every one of the 552 systems is already infeasible even in that larger cube.

Each infeasibility certificate names at most four inequalities. The second checker reconstructs the inequalities in the original length units, using the scale L only for the cube. From the named rows it computes strictly positive integer multipliers by determinants. Their weighted left sides cancel in all three coordinates while the weighted right side is strictly negative. Anyone can therefore verify the contradictions without a linear-programming solver. [Face classification](small-face-seventeen.md) · [Universal diameter and width bound](diameter-width-nine.md)

Extract the archive and run `python -B -S compact.py` and `python -B -S linear_conflicts.py` with assertions enabled. Both use only the Python standard library. The optional `--discover` flag on the second script regenerates the short certificates with SciPy. The exact input, source license and all 552 certificates are included. [Download both checks and the rational construction](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-no-seventeen-edge-single-cut.zip)
