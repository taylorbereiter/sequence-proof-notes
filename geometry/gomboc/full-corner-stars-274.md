# Moving the apex beyond all faces at one old corner

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex. The source core descends from Tancredi Schettini Gherardini's construction. External mathematical review is pending.

**Result.** On the specified homogeneous 274-edge core, consider all generic single-point expansions in which the faces strictly visible from the apex are precisely the faces incident to one old vertex. Exactly nine choices of vertex can produce 277 edges or fewer. Throughout each of the nine corresponding apex regions, including their feasible boundaries, the actual volume centroid gives at least two strictly stable resting faces. There is one generic 274-edge region, one 275-edge region and seven 277-edge regions.

### Counting before testing equilibrium

For a generic exterior apex V, let S be the strictly visible faces, and let I count the old vertices all of whose incident faces are visible. The hull gains V and loses these I vertices. Each visible face disappears and each new face is a triangle over a boundary edge of S. The old faces on the horizon survive. Euler's formula and counting both ends of every face edge give

$$E_{\rm new}-E_{\rm old}=3-3I+\sum_{f\in S}(|f|-3).$$

This count assumes V lies off all the old supporting planes. In a full vertex star I=1. Indeed the incident faces at any other old vertex include another face, since three independent incident planes intersect in at most one point. Every listed star is attainable by extending its vertex a sufficiently small distance along the ray from the origin inside the core. Enumerating all 150 old vertices, the excess sum is 0 once, 1 once, 2 never, and 3 seven times. The remaining vertices have excess at least 4.

### The uniform center over the entire allowed region

Reverse the inequalities of the star and retain all other inequalities. Their intersection, P, contains all admissible apex locations. Prove P is bounded by four positively spanning oriented normals, then enumerate its rational vertices. Reinstating any violated unused inequality and repeating until every vertex satisfies every inequality gives exactly P. The added mass consists of pyramids from V to each visible face. Each individual pyramid mass is affine in V across P, and its uniform centroid is (3c+V)/4 for the fixed area centroid c of its base.

Write V as a convex combination of the vertices of P. The total first moment is quadratic in these barycentric weights, and the mass is positive and affine. Homogenize both expressions to degree two using the sum of the weights. The true centroid is a convex combination of the ratios of the first-moment controls to the corresponding positive mass controls. The checker encloses these ratios by directed integer rounding. It verifies every original polygon-edge inequality that places the orthogonal foot of the centroid strictly inside each of two distinct retained support faces. Zero-height pyramids cause no division by zero. A retained wall remains supporting even if its polygon grows.

All nine regions pass. In the 274-edge region the certificate uses faces 0 and 125. The checker also constructs nine rational apex positions, clips the full new hull for each one, recomputes its uniform center and verifies the stated edge count and two actual feet directly. A degenerate apex on the boundary of any of the other 141 star regions may have fewer edges than the generic count. The full-region stability claim here applies only to the nine stated regions.

Extract and run `python -B -S single-corner-stars/verify.py`. [Exact proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-full-corner-stars-274.zip)
