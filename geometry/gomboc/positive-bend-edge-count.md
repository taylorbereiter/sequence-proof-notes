# What a positive bend can change

Research directed by Taylor Bereiter, with mathematical development and computation by OpenAI Codex. December 3, 2026. Research note awaiting external review.

Let \(P\) be a bounded, full-dimensional convex polyhedron containing the origin in its interior. Cut across its interior with the plane \(n\cdot x=h\). Take \(\lambda>0\) with \(1-\lambda h>0\). On the old boundary send each point to

\[
T(x)=\frac{x}{1+\lambda\max(0,n\cdot x-h)}.
\]

The transformed boundary is that of a convex polyhedron. If \(j\) old edges have endpoints strictly on opposite sides of the plane, and \(k\) old facets have points strictly on both sides, then

\[
(V',F',E')=(V+j,F+k,E+j+k).
\]

Write \(P=\{x:q_i\cdot x\le1\}\). The new polar is the convex hull of the two sets of normals \(q_i\) and \((1-\lambda h)q_i+\lambda n\). Its support function on an old boundary point equals \(1+\lambda\max(0,n\cdot x-h)\). This proves convexity and identifies each piece as the projective image of its part of an original facet. The map on each half is nonsingular. A positive-area piece on one old face cannot coincide with a piece from another. For a piece in the positive half assigned to wall \(i\), its transformed covector on an old relative interior point evaluates to \(1+\lambda(n\cdot x-h)>1\), whereas each old covector evaluates to at most one. Within either half, distinct original facets stay distinct by nonsingularity. On a split wall, the two formulas give different covectors since the wall does not equal the cutting plane. This yields the stated face count, including when some old edges or vertices lie on the cutting plane.

An old vertex outside the plane stays a vertex by the local projectivity. At an old vertex in the plane all of its original supporting constraints still hold with equality and include three independently oriented supporting planes. At an interior crossing of an old edge the two old facet planes remain supporting. A transformed incident facet supplies a third independent normal because \(n\) varies along that edge and the original two normals are constant along it. There are no further vertices: each transformed facet piece is a projective image of a polygon clipped by a half-plane. Euler's formula now gives the edge count. An additional nonsingular global projectivity finite on the entire solid and a subsequent invertible physical affine map preserve this count.

On a generic transverse crossing, the section is a polygon with \(j=k\). Every positive bend then costs exactly twice the section's side count. Direct application to a 278-edge solution therefore cannot improve its edge count. When \(h>0\) and \(\lambda h=1\), all positive-side transformed wall vectors coincide at \(n/h\), and the result is the hard truncation \(P\cap\{n\cdot x\le h\}\). This distinct singular endpoint can reduce the edge count.

Run `python -B check_positive_bend.py` in this folder with NumPy installed. The checker reconstructs all true ridges from supporting halfspaces for a generic cube section, sections through cube vertices or edges, an octahedral equatorial edge cycle, and the homogeneous 278-edge model. In the last case the normal (1,2,3) at offset zero strictly crosses 42 edges and 42 faces, giving exactly 362 edges. [Checker](check_positive_bend.py) · [278-edge model](E278.json)

The numerical search tested 1,643 central bends on three seeds, 1,468 off-center bends aimed at unwanted equilibria on three further seeds, and 1,028 hard truncations. None yielded a uniform one-rest, one-peak solid below 278 edges. Two independent programs checked the frozen rational outputs. Truncating the 242-edge seed gave 246 edges, one stable face, one saddle and two unstable corners. Bending the 265-edge seed gave 277 edges, two stable faces, one saddle and one unstable corner. [246-edge coordinates](E246-bend-near-miss.json) · [277-edge coordinates](E277-bend-near-miss.json) · [Facet verifier](general_verify.py) · [All-pairs verifier](all_pairs_verify.py)
