# The farthest side of a nine-faced solid requires a fifth shadow step

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Let a homogeneous convex polyhedron have nine faces and exactly one stable face in the nondegenerate equilibrium class. Choose any corner farthest from the **plane** of that face. At least one face incident to that corner has depth at least five in every specified polar shadow tree, where depths and the incident face are evaluated for the chosen tree. The tree may be chosen along actual face adjacencies. Depth counts parent steps to the stable face. Other routes in the face graph can be shorter. The conclusion applies for every centered radius ratio and every number of unstable corners. [Six-tree theorem](polar-coupled-280.md)

## The fixed separating direction

Let x₀ be the root vector and measure lengths in units of |x₀|. A child y of x obeys x·y ≥ |y|². In all six possible nine-face rooted trees there is a single child x₁ through which all vertices of depth at least three descend. Put v=x₀+x₁. Then v·x₀>0. Every vertex xᵢ of depth at most four satisfies

$$v\cdot x_i > -\tfrac{3}{10}\,v\cdot x_0.$$

Here is a short certificate valid in every Euclidean dimension. For a path x₀,x₁,x₂,x₃,x₄, expand v·(x₄+3x₀/10). Subtract the nonnegative expressions xᵢ·xₚ−|xᵢ|² for its four child-parent edges with multipliers (6,11,19,33)/9 in order. The remaining quadratic form in the five vectors is positive definite, as exact elimination verifies. For a path of two steps in any other arm, use vectors (x₀,x₁,y₁,y₂) with parents (0,0,2) for labels 1,2,3. Expand v·(y₂+3x₀/10) and subtract the same edge expressions with multipliers (1/2,1,2). Again the remainder is positive definite. Shorter paths can repeat the final vector. [Two matrices and rational elimination](check_opposite_depth.py)

Take the polar Q about the original volume centroid. The volume-centroid inclusion and polarity give −x₀/3 ∈ Q. Let −λx₀ be the boundary point of Q on this ray, with λ ≥ 1/3. For any face of Q containing this point, at least one of its vertices must satisfy 3v·xᵢ ≤ −v·x₀ by convexity. The fixed direction above forces its depth to be at least five. The polar facet corresponding to any original corner farthest from the plane of the stable face contains −λx₀, which proves the claim. The statement also holds for every triangle containing the contact point in a triangulation of that polar facet. The checker supplies three other fixed directions x₀+t x₁, with t equal to 1/2, 3/2 and 2. The incident vertex can differ between directions. [Centroid inclusion](centered-radius-affine-variation.md)

The same proof applies directly to a ten-corner homogeneous solid with a unique unstable corner when its chosen primal shadow tree has this branching property. Exactly 42 of the 46 remaining ten-corner tree shapes do. In those cases each facet containing the boundary contact opposite the unstable corner contains a vertex of depth at least five. [Ten-corner tree classification](primal-coupled-673.md)

## An angular bound and a constraint on the centroid weights

There is also a selectable unit direction u for which every vertex of depth at most four satisfies u·xᵢ ≥ −(27/100)u·x₀. Let α be the angle from x₀ to x₁ and tilt the direction of x₀ toward x₁ by min(α,π/7). Write δ=π/7. Each shadow step of angle θ reduces the maximum possible length by a factor cos θ. To bound a positive projection onto −u, include the last angle to −u as one additional cosine factor. For angles between zero and π/2, concavity of log cos bounds the product by the cosine of their average raised to the number of factors. A nonpositive projection onto −u already meets the claimed upper bounds.

On the other arms the chain has at most two steps, so the ratio −u·xᵢ/(u·x₀) is at most cos³((π−δ)/3)/cos δ. On the main arm extend a shorter chain by repeating its final vector up to depth d. When α ≤ δ, u points along x₁ and |x₁| ≤ cos α. The remaining d−1 steps and the angle to −u turn through at least π altogether. The ratio is therefore at most cosᵈ(π/d). When α ≥ δ, the first turn is α and the remaining turns total at least π−α+δ. The ratio is at most cosᵈ⁺¹((π+δ)/(d+1))/cos δ. The exact checker bounds both expressions at d=4 and the other-arm expression strictly below 27/100. At maximum depths 5, 6, 7 and 8 it obtains strict upper bounds 0.354, 0.424, 0.483 and 0.533 respectively.

For example, if the tree has maximum depth six, the total weight W on depth-five and depth-six vertices in **any** nonnegative centroid representation −x₀ = Σ wᵢxᵢ with Σ wᵢ=3 satisfies W > 95/77. Indeed taking the chosen projection gives 1 < 0.270(3−W)+0.424W. For the geometric representation the individual weight bound is below 1.110, so even one weight at its maximum cannot supply all the required deep contribution. [Centroid coefficient bound](sharp-polar-coefficients.pdf)

Depth five can reach the opposite ray under the abstract shadow inequalities alone. In the plane use directions turning by π/5 on each of five steps and radii qⁱ with q=cos(π/5). Then x₅=−q⁵x₀ and q⁵=(11+5√5)/64>1/3. A slightly smaller positive q keeps q⁵>1/3 and makes every shadow step strict. This example tests the path inequalities only.

Run `python -B -S check_opposite_depth.py`. Providing the two original tree archives as additional arguments also checks the six and 42 branching counts against the pinned data. [Nine-face archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-280-polar-shadow-trees.zip) · [Ten-corner archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/ten-vertex-673-shadow-trees.zip)
