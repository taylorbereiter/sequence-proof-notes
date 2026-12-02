# Two persistent pairs of balance points on a 17-edge solid

Research directed by Taylor Bereiter, with proof development, construction and independent computational checks by OpenAI Codex. Computational preprint awaiting external mathematical review.

We give rational coordinates for a convex solid of atlas layout 339 with ten vertices, seventeen edges and nine faces. At its uniform volume centroid it has **two strictly stable faces, two saddle edges and two strictly unstable corners**. Let $R$ be its greatest corner distance from that centroid. Every **interior** reference point within $0.5556R$ of the centroid still has at least two strictly unstable corners. Every interior reference point within $0.2279R$ of the centroid still has at least two strictly stable faces. The Euclidean balls used to state these bounds are intersected with the interior of the fixed solid. Its centered outer-to-inner radius ratio lies strictly between $20.44308$ and $20.44309$. [Rational solid, exact proofs, and standard Python replayers](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-layout-339-balance-basins.zip)

In the atlas numbering, the stable faces are 3 and 4, the unstable corners are 4 and 8, and the saddle edges are $\{2,9\}$ and $\{5,7\}$. One extra corner has a neighbor toward which the outward directional cosine is within $0.00667$ of zero. The corresponding figure for an extra face in the polar is $0.00285$. These small individual derivatives coexist with much larger distances before an entire group can lose its last equilibrium.

### Why nearby reference points keep both peaks

Write the vertices as $x_i$, centered at the true volume centroid. Suppose every edge taking a nonempty vertex group to its complement has strictly negative initial radial derivative. A farthest vertex in the group has strictly negative derivative toward every neighbor inside the group too. This follows by expanding the squared distance to that neighbor and retaining the positive squared edge length. Consequently the group contains a strictly unstable corner. Two disjoint such groups give two distinct corners. Applying this observation in the polar gives the corresponding claim about stable faces.

For a directed edge $i\to j$ put $d=x_j-x_i$ and $G=-x_i\cdot d$. At a translated reference point $c$ the positive downhill gap is $G+c\cdot d$. Thus $G/|d|$ is an exact lower bound on the displacement required before the direction can stop being strictly downhill. The two groups $\{8\}$ and $\{4,6\}$ have all outgoing gaps positive for $|c|/R<0.5556887934365$. The checker compares squares of rational numbers.

For the face test take the physical walls $q_i\cdot x\le1$. Shifting the origin to an interior point $c$ rescales each wall to $q_i/(1-q_i\cdot c)$. The downhill gap on a polar edge has the sign of

$$|q_i|^2-q_i\cdot q_j+c\cdot\big((q_i\cdot q_j)q_i-|q_i|^2q_j\big).$$

All cleared denominators are positive throughout the interior. Applying the same displacement comparison to the face groups $\{1,4,7,8\}$ and $\{3,5,6\}$ gives protection against losing the second stable face for $|c|/R<0.2279765768041$. The two reported group thresholds are optimal among pairs of disjoint groups using these individual edge bounds on this solid. Beyond either threshold the corresponding lower bound makes no prediction.

### Construction and checks

The two pentagons on faces 2 and 3 meet only at vertex 6. Put their planes at $x=0$ and $y=0$ and their common vertex at the origin. Choose the axis intercept of face 1 as the third affine anchor, and fix corner 0 at $(0,1,0)$ and corner 1 at $(1,0,0)$. The two rim lines in face 4 share another axis intercept. This gives eleven rational shape coordinates. The coordinates of corner 5 are affine combinations of corners 4, 7 and 8 to enforce the other quadrilateral. The included reconstruction applies the final rational affine matrix, tests the nine supporting polygons, and reconstructs the same convex hull by examining all 120 corner triples.

The construction search examined independent changes of the pentagon coordinates, a freely moving projective denominator and metric changes. The displacement bounds apply to this supplied rational solid. A separate proof now rules out the prize equilibrium conditions for every convex realization of layout 339. The global minimum edge count remains open. [Whole-layout proof](layout-339-transfer-round.md)

Extract the archive and run `python -B -S replay.py`. One verifier computes the mass center in the chart's tetrahedral subdivision and locates all face, edge and vertex equilibria. A second verifier uses a different positive tetrahedral subdivision around the vertex average and tests the edge directions and face interiors independently. Two exact programs verify the disjoint-group bounds, one by enumerating group pairs and one by translating the normals and checking reachability at the stated thresholds.
