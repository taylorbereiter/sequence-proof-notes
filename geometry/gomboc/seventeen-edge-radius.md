# A seventeen-edge homogeneous mono-monostatic polyhedron has R/r < 21

Research directed by Taylor Bereiter. Proof developed with OpenAI Codex. This note builds on the centered polarity and projective path argument in the project's fan-volume preprint.

Let the volume centroid of a full-dimensional convex polyhedron P of uniform density be 0. Let R and r denote its centered circumradius and inradius, and put κ=R/r. Write Q=P° for the polar body. Assume P has exactly one strictly unstable vertex and one strictly stable facet. The farthest vertices of P and Q are respectively a and q, with lengths R and 1/r. The fan-volume argument proves −P/3⊆P and −Q/3⊆Q. It constructs polygonal paths from −a/3 to a and from −q/3 to q along which radius is nondecreasing. Each segment goes to a new vertex, so these paths have in total at most V+F=E+2 segments. The section on centered radii in the accompanying [fan-volume source](fan-volume.tex) gives the projective intersection argument and proves these polarity and path facts.

The paths of unit directions join antipodes, so their projections in the real projective plane intersect. At the corresponding x∈P and y∈Q the directions must be opposite if κ>9. Indeed, their radii are at least R/3 and 1/(3r), while x·y≤1. Define θ as the angle from −a to x and φ as the angle from −q to y. Put A=θ+φ and H=(3|x|/R)(3r|y|). The dual inequalities a·y≤1 and x·q≤1 imply θ,φ≥acos(3/κ). Also (−x/3)·y≤1 gives H≤27/κ.

On a straight segment from b to d with nondecreasing radius, b·d≥|b|². Thus its angular length t is less than π/2 and |d|/|b|≥sec(t), including on either subsegment cut by a crossing. If the two path prefixes to x and y use n nonzero segments in total, their angular lengths sum to at least A. Convexity of log(sec) gives H≥sec(A/n)^n. For fixed A this lower bound decreases as n increases, by the same convexity and log(sec(0))=0.

Assume E=17 and κ≥21. Then H≤9/7, and θ,φ≥acos(1/7)>1.4274. Initially n≤19 forces A<3.084. If x lay on its path's closed final segment, x·a≥|x|² would give θ≥acos(−1/3)>1.90. This contradicts the bound on A, since φ>1.4274. The same applies to y. Hence each prefix omits at least one segment, so n≤17. If n≤16 the bound would yield A<2.829, contradicting A>2(1.4274). Therefore n=17 and A<2.916. Each prefix uses its individual maximum, respectively V−1 and F−1 segments. At a path vertex the prefix includes only completed segments. A crossing at or before the start of its penultimate segment would then give at most V−2 or F−2, and its endpoint belongs to the excluded closed final segment. Thus both crossings are in the interiors of their penultimate segments. In particular θ,φ<1.489.

For the primal path let b and z be the start and end of its penultimate segment. Write δ=angle(b,x) and ε=angle(x,z). Directions on the segment follow one short great-circle arc, and δ+ε<π/2. The final segment z to a turns at most acos(1/3), since z·a≥|z|² and |z|≥R/3. The spherical triangle inequality gives ε≥π−θ−acos(1/3)>.420. The projection onto b's radial direction is nondecreasing on the straight segment bz. Therefore |z|cos(δ+ε)≥|x|cosδ, and

    |z| cosε / |x| ≥ 1 / (1−tanδ tanε).

Since y points opposite x and −z/3∈P, the left-hand side multiplied by |x||y| is at most 3. Thus H≤(27/κ)(1−tanδ tanε). From n≤17 and A>2(1.4274), the prefix lower bound gives H>1.2723. Using tan(t)≥t for 0≤t<π/2 gives δ<.025. The same argument exchanges P and Q, using −Q/3⊆Q, and bounds the angular portion of the other penultimate segment before y by .025.

Discard these last two partial segments from the prefixes. The fifteen remaining segments have total angular length at least A−.050, and their radial growth product is at most H. Hence

    H ≥ sec((2(1.4274)−.050)/15)^15 > 1.3 > 9/7,

a contradiction. The exact rational estimates in [check_angle_21.py](check_angle_21.py) use alternating Taylor bounds for cosine and the classical 223/71 < π. This condition still permits the existence of seventeen-edge examples with smaller radius ratios.
