# Bounds on mono-monostatic polyhedra

Every homogeneous convex three-dimensional polyhedron in the nondegenerate class with one unstable equilibrium has at least nine vertices. An explicit homogeneous polyhedron with 4,474 faces, 13,416 edges and 8,944 vertices has exactly one stable and one unstable equilibrium. The least edge count in the prize class consequently satisfies **14 ≤ e ≤ 13,416**.

Research directed and released by [@taylorbereiter](https://github.com/taylorbereiter) with OpenAI Codex. The arguments, programs, and internal checks were AI-assisted. External mathematical review is pending. The exact prize minimum remains open. [Read the preprint](bounds.pdf).

## Lower bound

The seven- and eight-vertex certificates contain integer multipliers and recursive covers of a weight polytope. Each can be verified with Python's standard library. Run these commands in this directory with Python 3.10 or later.

~~~sh
python verify.py cover7_16.json 7 16
python verify.py hybrid8_16.json 8 16
python replay_alternate.py cover7_16.json 7
python replay_alternate.py hybrid8_16.json 8
~~~

The checkers independently generate all realizable tree shapes at the enumeration step (indeed they include every abstract rooted tree). Both test 1,944 matrices on 48 trees for seven vertices and 74,496 matrices on 115 trees for eight. The paper explains why positivity excludes the corresponding geometric realizations. The earlier exclusion through six vertices and the vertex-shadow approach are due to Bozóki, Domokos, Papp and Regős. [Earlier paper](https://arxiv.org/abs/2401.17906).

## Construction

The array file contains the complete half-space description of one rational solid. Interpret each binary64 entry as an exact dyadic rational. The SHA-256 over the contiguous little-endian bytes of the normals followed by the offsets is

~~~text
4f4aa19b11d52f36c21ec3197e74b3f30c1bacb4418c97bc89816d02836e18d8
~~~

Run the independent integer checker with NumPy and SciPy installed.

~~~sh
python integer_verify.py F4474.npz --json my-integer-certificate.json
~~~

The expected counts, in face, edge, vertex order, are 4,474, 13,416 and 8,944. In stable, saddle, unstable order they are 1, 0 and 1. The checker verifies incidence, integrates to enclose the homogeneous volume centroid, and checks all local equilibrium comparisons on that enclosure. Qhull proposes the initial triangle list. Integer inequalities verify that list. Different valid orderings may change index order in intermediate files.

Tancredi Schettini Gherardini published the 56,946-face starting example and the original verifier. His MIT license accompanies the derived half-space data. We removed supporting planes, adjusted the offsets to control the centroid, and checked the smaller polyhedron from its defining data. [Source article](https://arxiv.org/abs/2609.07827) · [Pinned source and original verifier](https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tree/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce).

To replay the original verifier independently, install NumPy, SciPy and gmpy2, clone the linked upstream project at the pinned commit, and run the following helper. It uses a new local directory for all checkpoints and binds the final report to the expected hash and signature.

~~~sh
python replay_upstream.py /path/to/certified_gomboc
~~~

The two reports shipped with the paper are [the integer checker result](integer-certificate.json) and [the upstream checker result](upstream-certificate.json). The prize is described in section 4.4 of the original problem paper. [Domokos and coauthors](https://arxiv.org/abs/1810.05382).
