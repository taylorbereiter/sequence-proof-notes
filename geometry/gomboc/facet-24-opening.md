# The facet-24 opening can close only its added edge within its one-unstable component

Research directed by Taylor Bereiter. Proof and computational verification with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review. The construction descends from Tancredi Schettini Gherardini's coordinates. The packet includes the upstream MIT license.

The starting point is a homogeneous 278-edge convex polyhedron with exactly one stable and one unstable equilibrium. Increasing the support of its facet 24 by the relative factor $1+2^{-30}$ gives a 279-edge solid, again with one equilibrium of each kind. Its added edge is the intersection of facets 17 and 93. [Original construction and opening](fixed-normal-component.md)

**Theorem.** Fix the 128 facet directions and the incidence of this particular 279-edge solid. Allow an arbitrary interior reference point. Throughout the connected component of realizations with exactly one strictly unstable corner that contains this solid, each of the 278 old edge length ratios exceeds 0.995 times the mean old edge length ratio. The ratios use their lengths in the 279-edge starting realization. Thus the only edge that can close at the boundary of this component, with overall scale removed, is the added edge. The theorem also applies when the reference point follows the uniform volume centroid. It leaves other 279-edge incidences and disconnected components open.

### Linear inequalities for the component

Translate the reference point to zero, and vary all facet supports. The exact incidence equations leave 31 independent homogeneous coordinates. Each vertex is linear in these coordinates because it is the intersection of three of its supporting planes. Along a directed edge $i\to j$, use its fixed oriented direction $d_{ij}$ from the starting realization. At an interior point of the fan the uphill comparison has the sign of $x_i\cdot d_{ij}$. Oriented lengths along all 279 edges and the 128 supports are also linear. Normalize the mean of the 278 old length ratios to one.

At the starting solid, 151 of the 153 vertices each have exactly one outgoing uphill edge, one more vertex has two, and the last vertex is the unique strictly unstable corner. Impose the 151 selected comparisons weakly alongside nonnegative lengths and supports. Exact dual certificates imply each of the following on this larger closed convex set.

* Every one of the 397 competing comparisons at the 151 selected vertices is strictly negative.
* Both initial uphill comparisons at the one two-exit vertex are strictly positive.
* The smallest of the 278 certified old-edge lower bounds exceeds 0.99529.

The 151 weak tests and the additional guaranteed uphill exit leave just one possible strictly unstable corner. Every farthest corner is strictly unstable, since for different vertices $x,y$ with $|y|\le |x|$ one has $2x\cdot(y-x)\le-|y-x|^2<0$. The remaining corner must therefore be strictly unstable, including at a zero of one of the marked comparisons. Near any point in this set with fixed fan and interior pole, the root and all competitors at the 151 marked vertices retain their strict signs. Making any marked comparison negative would produce a second strictly unstable corner. The set restricted to positive edge lengths and interior pole is consequently both open and closed relative to the one-unstable realizations in this fan. It is connected by convexity and contains the starting solid. The edge-length bounds persist at its closure.

### Checking the arithmetic

The replay reconstructs the edge, arrow and support forms by exact elimination. To bound the contribution of rounding in the dual linear programs, it bounds each independent support in absolute value. Deleting only the added hinge leaves the graph connected, and all 278 old edges are nonnegative with sum of their normalized ratios 278. Thus the diameter is at most 278 times the largest original edge length; the replay uses the larger coordinate-sum norm for that largest length. With the reference point in the closed body, this bounds every support. The checker charges both the residual and all coefficient rounding errors against this bound. It verifies 677 integer multiplier records and reconstructs the exact equilibrium counts of the starting solid with two independent verifiers.

Run `python -B verify.py` in the extracted packet with NumPy and SciPy installed and Python assertions enabled. [Coordinates, proof, certificates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-279-facet-24-component.zip)
