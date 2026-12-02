# A density change under 0.536% gives a 276-edge solid exactly two equilibria

Research directed by Taylor Bereiter. Construction, computation and proof preparation with OpenAI Codex. This work builds on Tancredi Schettini Gherardini’s MIT-licensed starting polyhedron. December 2026. Computational preprint awaiting external mathematical review. [Construction history](construction-history.md)

**Theorem.** A convex polyhedron with 151 vertices, 276 edges and 127 faces has one stable face, no saddle edges and one unstable corner under an explicitly specified positive affine density. The density differs from its mean by strictly less than **0.536%** everywhere in the solid. The displacement of its center of mass from the uniform center is less than **0.0513%** of the greatest distance from the uniform center to a vertex. At uniform density, this same geometry has **50 stable faces, 114 saddle edges and 66 unstable corners**. [Exact coordinates and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-affine-density.zip)

Let $g$ denote the uniform volume centroid in the supplied coordinates. With mean density normalized to one, the mass distribution is

$$\rho(x)=1+b\cdot(x-g),\qquad b=\frac{(91214550785,\;611634962,\;516967545)}{17592186044416}.$$

An affine function reaches its maximum and minimum over a convex polyhedron at vertices. The verified minimum and maximum densities are approximately 0.9946484 and 1.0053101. The common scale of the density does not affect the equilibria.

**Proof.** For a tetrahedron with four vertices $v_j$ and $S=\sum_jv_j$, its uniform first moment per unit volume is $S/4$. Its integral of $x(b\cdot x)$ per unit volume is $[S(b\cdot S)+\sum_jv_j(b\cdot v_j)]/20$ by the degree-two barycentric moment formula. Consequently the center for $\rho$ is $g+\Sigma b$, where $\Sigma$ is the uniform volume covariance matrix. Two independent decompositions into tetrahedra, using different interior apices and polygon triangulations, integrate these formulas in rational arithmetic. They agree exactly on the total volume and both centers. The supplied checker bounds the density at every vertex and compares the squared center displacement to the squared distance from $g$ to an actual far vertex.

One equilibrium verifier reconstructs every ridge by clipping the line of intersection of each pair of planes. Another certifies the boundary from proposed triple intersections and uses the adjacent comparisons at every edge. Both verify all three counts at both centers. The search started from the preceding 277-edge family and merged the edge carrying the extra equilibrium’s saddle. A trial using an incorrectly oriented tetrahedron gave an apparent uniform solution. Recomputing the true volume centroid exposed the error and led to the density tested here. [277-edge construction](277-edge-prescribed-surplus.md)

The prize requires uniform density. The verified construction upper bound remains **278 edges**. Extract the archive and run `python -B replay.py` with Python, NumPy and SciPy. The 30,619-byte archive has SHA-256 `caf5718ede3f7eea3f3094e59094af5a2987805ccaf5670001227374f1cda494`. [Download the certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-276-affine-density.zip)
