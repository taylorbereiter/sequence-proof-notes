# Which edges can disappear if every facet keeps its direction?

Taylor Bereiter and OpenAI Codex, December 1, 2026. Research note awaiting external mathematical review.

For two specified polyhedra, the following table classifies every original edge. A parallel-facet deformation keeps the facet normals and all original vertex incidences until its endpoint. At the endpoint several corners and facets may merge or disappear. An edge disappears when its original endpoints coincide.

| Starting polyhedron | Edges whose disappearance forces the entire body to a point | Edges that can disappear in a full-dimensional body | Rational bodies demonstrating the latter column |
|---|---:|---:|---:|
| 278-edge homogeneous mono-monostatic body | 187 | 91 | 6 |
| 274-edge reverse 24/67 near miss | 183 | 91 | 7 |

The frozen archive contains the coordinates, certificates and executable replay. Its SHA-256 is `4dda5e66372304de02c0ead8d602e174c836a63df03c5ae214dcdcc6dfeacb17`. [Download the checked certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-fixed-wall-edge-collapse-classification.zip)

The 91 edges are classified individually. Each of the thirteen explicit bodies witnesses several disappearances at once. An arbitrary subset of the 91 need not be simultaneously attainable. The classification concerns realizability of a three-dimensional geometry. Whether such a body has one stable and one unstable equilibrium imposes additional conditions.

## Linear edge lengths

Fix the input inequalities \(n_f\cdot x\le b_f\), \(b_f>0\), and vary their offsets to \(b_f t_f\). Every original vertex is the intersection of three independent incident planes. Its coordinates are linear functions of \(t\). Each additional incidence imposes a homogeneous linear constraint. Rational elimination gives a 30-dimensional support-coordinate space for each of the two inputs.

For each original edge \(e=ij\), its endpoints have the same two incident face normals throughout this space. Their separation vector is therefore parallel to the original edge. Write \(x_j(t)-x_i(t)=L_e(t)(x_j(1)-x_i(1))\), defining the normalized, oriented edge length \(L_e\). Each \(L_e\) is linear and equals one at the original body. In the closure of the given normal fan \(L_e\ge0\). The checker evaluates each form on an entire rational basis and groups exactly equal forms. Both bodies have 144 distinct forms.

On the 278-edge input, the equivalence class sizes are 127 singletons, fourteen triples, one six, one seven and one 96. The 96 edges involve 49 vertices. Triangle adjacency alone connects 94 in this class. On the 274-edge input the largest class has 92 edges and 47 vertices; the counts for the other classes are the same.

## Necessity

Let \(\bar L\) denote the arithmetic mean of the 144 distinct forms. For each protected class \(g\), the checker proves

\[
 L_g=\epsilon_g\bar L+\sum_{j\in S_g}a_j L_j,\qquad
 \epsilon_g>0,\quad a_j>0 .
\]

All coefficients add to one by evaluation on the original support vector. The listed \(\epsilon_g\) are dyadic rationals at least \(1/8192\). If a protected edge disappears, all nonnegative lengths vanish. Connectivity then identifies every vertex with one point. These are 70 classes for each input.

Here are details of the positive-coefficient check. A support variation on which all lengths vanish translates all original vertices by the same vector. The facet supports are then exactly the three-dimensional space of translations. The length map therefore has rank \(30-3=27\). Map the 30-coordinate representations linearly to 27 coordinates using a dyadic matrix. For a listed set of 27 forms, let \(B\) be the square matrix having their projected values as columns. A verified inverse makes this projection injective on the 27-dimensional span of the lengths. It is then sufficient to verify positivity of \(B^{-1}y\) for the projection \(y\) of \(L_g-\epsilon_g\bar L\).

With \(H=2^{112}\), integer arrays \(M,Y\) enclose the exact projected entries by \(|B-M/H|\le1/H\) and \(|y-Y/H|\le3/H\), entrywise. The checker proposes an approximate inverse \(J/H\) and approximate coefficients \(\alpha/H\). It uses integer arithmetic to bound \(\lVert I-(J/H)B\rVert_\infty\le\eta<1\). Hence \(B\) is invertible. The error in any coefficient is at most

\[
 \frac{\|J/H\|_\infty\|y-B\alpha/H\|_\infty}{1-\eta}.
\]

An integer cross multiplication verifies that this bound is strictly smaller than each proposed coefficient. Floating computations propose the dyadic matrices and coefficient values. All final inequalities are integer checks against the exact rational forms.

## Sufficiency

For every supplied rational support vector \(t\), the verifier checks \(t_f>0\). For each original vertex it intersects a defining triple and verifies all prescribed incidences and all the halfspace inequalities by integer arithmetic. The new halfspace intersection is bounded because the original normals positively span three-dimensional space. All support offsets are positive, so the intersection contains an open ball about the origin.

These explicit endpoints are reached by interpolating supports from the original \(t=1\). Every original vertex position interpolates linearly. Every nonincident gap is strictly positive at the starting end, nonnegative at the final end, and therefore strictly positive at all intermediate parameters. The original incidence structure and its strict edge orientations persist up to the endpoint. Exact vertex-coordinate equality there witnesses each disappearance. The union of these edge sets is disjoint from the protected set and their union is the complete edge list.

The original models descend from Tancredi Schettini Gherardini’s construction. The upstream MIT license is included. [Original construction](https://arxiv.org/abs/2609.07827)

Run **python -B replay.py** after extraction with assertions enabled and NumPy and SciPy installed. Seed coordinates, protected-class supports, exact static geometry witnesses, and SHA-256 hashes are supplied in the archive.
