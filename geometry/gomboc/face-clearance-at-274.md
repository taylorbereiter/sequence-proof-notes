# How far the second resting face is from disappearing at 274 edges

Research directed by Taylor Bereiter. Construction, mathematical analysis and exact computational verification by OpenAI Codex. December 3, 2026. The 278-edge input descends from Tancredi Schettini Gherardini’s MIT-licensed construction. The package includes the upstream license. This computational result awaits external mathematical review. [Upstream construction](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce) · [278-edge certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-278-edge-certificate.zip)

The supplied homogeneous polyhedron has **150 vertices, 274 edges, 126 faces, two stable faces, one saddle edge and one unstable corner**. On this fixed hull, **both resting faces persist for every interior reference point within 2.58% of the outer radius of the true volume centroid**. The second rest therefore persists under a measurable change in where the body's weight acts. The prize upper bound remains 278 edges.

| Resting face, zero-based | Sides | Certified clearance as a fraction of the outer radius |
|---|---:|---:|
| Face 1, the extra rest | 3 | Greater than 0.0258003072 |
| Face 68 | 23 | Greater than 0.2091615116 |

## Construction and equilibrium counts

Starting from the 278-edge input, take the rim chain with sorted all-pairs vertex labels $(117,121,41,36,35,30)$. Replace its four intermediate corners with three rational points in the same plane and apply the recorded invertible rational map to all points. The 151 proposed points have 150 extreme corners. The checker reproduces the proposals, checks every proposal against every target halfspace, and finds every extreme corner of the target among those proposals. These two containments identify the resulting convex hull exactly.

One verifier clips every pair of supporting planes to find the true edges and integrates the volume centroid with exact rational tetrahedron sums. The other verifies an entire supporting boundary from candidate plane intersections and encloses the centroid by outward-rounded integer volume and first-moment sums. Both verify the two resting faces, the saddle shared by faces 1 and 123, and the unstable corner incident to faces 55, 68, 92, 109, 119 and 124.

## A displacement bound for the fixed hull

Let $g$ be the uniform volume centroid and $R=\max_{v}\|v-g\|$ over the genuine vertices. A stable face contains the orthogonal projection of $g$ in its relative interior. For an edge $a b$ of that face, choose a nonzero face normal $n$ and set $t=n\times(b-a)$. The distance from that projection to the line of the edge is

$$d_{ab}=\frac{|t\cdot(g-a)|}{\|t\|}.$$

The minimum of these distances over the polygon bounds a disk around the projection contained in the polygon. Orthogonal projection can move by at most the displacement of the reference point. Thus every interior reference point within that minimum distance of $g$ still gives a stable face. Applying the argument to the three and the 23 genuine boundary edges gives the two stated strict bounds.

A second checker works from the neighboring supporting planes. If a neighbor's inequality is $n_j\cdot x\le h_j$, its slack at the projected foot divided by the length of the in-face component of $n_j$ gives the same edge-line distance. It independently bounds each slack over a 180-bit centroid enclosure and divides by an upper bound on $R$. The first checker also establishes that the strongest of the three normalized outward polar comparisons at face 1 is below $-0.0602896951$. These statements concern the fixed polyhedron and interior reference points. Moving its actual faces changes the test.

## Reproduction

Extract the archive and run `python -B replay.py` with NumPy and SciPy installed. Files include the rational construction parameters, both source and target plane lists, both equilibrium reports and independent clearance calculations. The all-pairs boundary and clearance computations use exact arithmetic. The second boundary verifier uses floating point only to suggest candidate plane intersections and checks them exactly.

| SHA-256 input identity | Hash |
|---|---|
| Raw 278-edge input file | 3817f46e497b424963db652aec2b7f21fd04c96520a8a9417a5ae73e5942c4b7 |
| Canonical 278-edge halfspace table | 45a447aae02c70ffc4eec0ca192e8496d75e6e30e6e45b4655aed892d6ddba1d |
| Raw 274-edge input file | 5517a794e4dea1472277c85b88867325893962fd7e115e3dfb769fb5f96d4e14 |
| Canonical 274-edge halfspace table | 326dcd6a28b7d55a4ea2a52e1b304df3556b33070ae3255590bbfd29604abe86 |

[Download the exact proof and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-274-resting-face-clearance.zip)
