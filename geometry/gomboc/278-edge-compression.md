# A physical edge can shorten by 22% in a qualifying 278-edge geometry

Research directed by Taylor Bereiter. Construction, computation and proof preparation with OpenAI Codex. The original construction descends from Tancredi Schettini Gherardini’s MIT-licensed 56,946-facet example. December 2026. Computational preprint awaiting external mathematical review. [Construction history](construction-history.md)

**Theorem.** There are two homogeneous convex polyhedra with the same labeled 152 corners, 278 edges and 128 facets, each with exactly one stable face, one unstable corner and zero saddle edges at its own volume centroid. In the second polyhedron the edge shared by facets 56 and 73 is **22.33559695% shorter relative to the mean edge-length change**. Its two endpoint stars remain the triples `(42,56,73)` and `(56,73,75)`. Facet labels start at zero. [Coordinates and two independent replays](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-compression.zip)

For each labeled edge $e$, set $\lambda_e=\ell_e(P')/\ell_e(P)$ and let $m$ be the arithmetic mean of the 278 values. For the designated edge, the exact check gives

$$
\frac{215830579787676}{277901549889641}
\;\le\;\frac{\lambda_e}{m}\;\le\;
\frac{215830579787954}{277901549889363}.
$$

The ratio is between 0.776644030497 and 0.776644030500. The earlier fixed-normal theorem puts the corresponding ratio strictly above 0.996 throughout the component accessible from the original solid with those facet directions and a single unstable corner. Here we varied the facet directions and used a deformation of the adjacent facets 42 and 56 before targeting the physical edge again. The certificate compares the two endpoints. Whether the edge can vanish while preserving the equilibrium counts remains open. Both endpoints have 278 edges. [Fixed-normal result](fixed-normal-component.md)

**Proof and replay.** The coordinate files give exact integer halfspaces. One method clips each pair of boundary planes against the entire polyhedron. Another reconstructs the boundary from proposed triples of planes and certifies their intersections. Both methods check the complete equilibrium counts at the uniform centroid. For the length comparison, each matches the two incident facets and the full facet signatures of both endpoints of every edge between the two solids. Squared lengths are rational. The first calculation encloses all 278 square roots with integer square roots at precision $10^{-12}$. The second reconstructs the same edge stars independently and uses bisection at precision $2^{-40}$. Both bounds on the mean follow by summing lower and upper endpoints. Dividing the designated length change by the corresponding opposite endpoint for the mean yields the stated enclosure.

Extract the release and run `python -B replay.py` with Python, NumPy and SciPy. The archive has 41,789 bytes and SHA-256 `e7cd46ae78a409ba0a9eccbfb23352b7a18f8c750817117298a3756aa5ed7551`. [Download the certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-compression.zip)
