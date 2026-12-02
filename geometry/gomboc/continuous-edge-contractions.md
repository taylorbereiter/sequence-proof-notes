# Every single-edge contraction along the 278-edge solid fails to give a smaller qualifying solid

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Theorem.** Choose any edge of the project’s homogeneous 278-edge solid. Remove its two endpoints, choose any point on that closed edge as their replacement, and take the convex hull with all the other original corners. Every resulting solid with fewer than 278 edges has at least two strictly stable faces or at least two strictly unstable corners about its own volume centroid. This covers all 278 choices of edge and every real position along each edge. The other corners are held fixed. [Exact input](E278.json) · [Proof, checker and detailed results](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-continuous-edge-contractions.zip)

## How the centroid moves

Fix a convex polyhedron $Q$ and let $w(t)$ move on a straight segment outside it. Set $K(t)=\operatorname{conv}(Q,w(t))$. Split the segment wherever $w$ crosses a plane of a facet of $Q$. On one such interval, normalize $t$ to run from 0 to 1 and write $V_i,g_i,w_i$ for the volumes, volume centroids and apex coordinates at the endpoints. Then $V(t)=(1-t)V_0+tV_1$ and

$$
g(t)=\frac{(1-t)V_0g_0+tV_1g_1}{V(t)}
+\frac{t(1-t)(V_0-V_1)}{4V(t)}(w_1-w_0).
$$

To prove the formula, triangulate each visible face of $Q$. The added pyramids from $w$ to the resulting triangles have disjoint interiors and fill $K(t)$ outside $Q$. Each pyramid has an affine volume $v(t)$ and centroid $(w(t)+a+b+c)/4$ for its fixed base corners $a,b,c$. In its first moment, the only quadratic term comes from $v(t)w(t)/4$. Subtracting the linear interpolation of its endpoint values gives $t(1-t)(v(0)-v(1))(w_1-w_0)/4$. Summing gives the identity, including at endpoints by continuity.

Thus the centroid stays in the plane through its two endpoint positions parallel to the travel direction, or in a line when these directions are dependent. Its displacement from the displayed volume-weighted interpolation is along the travel direction, with maximum length

$$
\frac{|\sqrt{V_1}-\sqrt{V_0}|}{4(\sqrt{V_1}+\sqrt{V_0})}\,\|w_1-w_0\|.
$$

This follows by maximizing $t(1-t)/V(t)$. The replay uses a coarser rational bound for speed. Both identities apply to any fixed convex polyhedron and any such moving point.

## The finite check

Here $Q$ is the hull after removing the chosen edge’s two endpoints. Each other original corner stays exposed, since it has a linear functional with that corner as its strict maximizer on the original solid. The replacement point stays exposed as well, since the original edge had an exposing functional. All event parameters are rational. At an event and throughout each open interval, a facet of $Q$ persists if $w$ is on or inside its supporting halfspace. A new facet is the triangle from $w$ to a ridge whose two incident facets put $w$ on strictly opposite sides of their planes. Indeed its supporting plane exposes that ridge on $Q$. If it exposed a polygon instead, it would already be a facet plane of $Q$. This counts coplanar events without treating a polygon's triangulation diagonals as physical edges. Euler’s formula then gives the number of edges.

For each smaller solid the checker seeks two strict stable faces or two strict unstable corners throughout the interval. It first encloses the centroid using the identity above. If a corner of $Q$ has strictly descending comparisons along its incident edges and toward both endpoint apexes for the entire centroid enclosure, that corner stays strictly unstable. If the perpendicular foot from the enclosure is strictly inside a surviving face of $Q$, that face stays strictly stable even if a coplanar extension enlarges it.

For the remaining cases the checker reconstructs the true face cycles. On each interval every corner is affine in $t$. A new supporting plane has an affine normal and offset, obtained by crossing its fixed base ridge direction with the direction toward $w(t)$. After clearing the positive factor $4V(t)$, each adjacent-corner instability test has degree at most three. A stable-face test against an adjacent plane has degree at most five. Six rational sample values recover its degree-five Bernstein coefficients by exact interpolation. Nonnegative coefficients with at least one positive coefficient certify strict positivity everywhere in the open interval. The checker tests interval endpoints separately, including at each extra subdivision.

The complete partition had 863 open intervals and 1,141 individual parameter values across the 278 edges. The edge count ruled out 896 pieces. Two strict unstable corners ruled out 1,090, and two strict stable faces ruled out the other 18. The smallest solids encountered had 275 edges. On edge 88–97, for example, the solid had 277 edges for every replacement position. Two unstable corners were certified throughout.

## Replay

Extract the archive and run the following command with Python, NumPy and SciPy.

```text
python -B replay_edge_segments.py
```

The replay regenerates all cells and compares them with the published report. It also checks the original 278-edge positive control with two equilibrium verifiers. For four selected intermediate solids it independently rebuilds the hull from the corner list, checks every support plane using rational arithmetic, recomputes the centroid directly by tetrahedral integration, and compares it exactly with the moving-centroid formula. The SHA-256 digest of the archive is `e4a266ec3b95292191490f2902ce3e0c808d143067f58c3afd57e9e95a8ab7f4`.

The explicit construction used as the project’s starting point is due to Tancredi Schettini Gherardini. [Original paper](https://arxiv.org/abs/2609.07827) · [Project’s exact 278-edge solid](E278.json)
