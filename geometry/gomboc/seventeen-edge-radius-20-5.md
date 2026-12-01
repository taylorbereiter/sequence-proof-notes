# The centered radius ratio of a seventeen-edge homogeneous mono-monostatic polyhedron is less than 41/2

Research directed by Taylor Bereiter. Proof developed with OpenAI Codex.

Let P be a full-dimensional convex three-polyhedron of uniform density in the nondegenerate mono-monostatic prize class, with one strictly unstable vertex and one strictly stable facet, and suppose it has seventeen edges. Let Q be its polar about its volume centroid. The project's previously proved nine-vertex and nine-face minimum counts, together with Euler's formula V+F=19, imply that the vertex counts of P and Q are 9 and 10 in some order. The two minimum-count results are used as prior theorems. [Vertex-count paper](bounds.pdf) · [Face-count paper](face-nine.pdf)

Use the antipodal crossing x,y of the outward radial paths described in the [seventeen-edge radius argument](seventeen-edge-radius.md). Let R and r be the centered circumradius and inradius of P, κ=R/r, and suppose κ≥41/2. The ratios of radial lengths at the crossing to their starting values are u=3|x|/R and v=3r|y|. Write H=uv and θ,φ for the angles of the crossing points from the respective path starts. The previous argument gives H≤27/κ≤54/41, θ,φ≥acos(6/41)>1.423, and the sharper coupled inequalities cosθ≤3/(κv) and cosφ≤3/(κu).

The two prefixes have at most 19 segments in total. Jensen's inequality for log(sec) gives θ+φ<3.228. A crossing on a closed final segment would have angle at least acos(−1/3)>1.90 and the sum would exceed 3.323. Both prefixes therefore end before the final segment. Each uses at most nine segments. The separate prefix inequalities give u,v≥sec(1.423/9)^9>1.119, so the coupled bounds imply θ,φ>θ₀=1.439.

Consider either path with T vertices, where T equals 9 or 10. Denote its crossing angle by θ, its radial growth by u, and the number of its nonzero prefix segments by n≤T−1. We produce a factor B≥1 satisfying HB≤27/κ. In every case the adjusted growth u√B will exceed 1.160 if T=9 and 1.138 if T=10.

If n≤T−2, take B=1. Jensen gives u≥sec(θ₀/(T−2))^(T−2), which exceeds the claimed respective constants. If θ≥1.545, again take B=1 and use u≥sec(1.545/(T−1))^(T−1). Hence it remains to treat n=T−1 and θ<1.545.

The crossing is in the interior of the penultimate segment. At a vertex, count only completed segments in the prefix. A crossing at the start of that segment or earlier would have n≤T−2, and its end belongs to the excluded closed final segment. Let δ,ε be the portions of the penultimate segment's angular turn before and after the crossing. The bound u>1.119 implies that the final segment turns at most acos(1.119/3)<1.19. Consequently ε≥π−θ−1.19>.405 and tanε>2tan(θ₀/7).

Use B=1/(1−tanδ tanε). The denominator is positive because the straight penultimate segment turns less than π/2. The projection onto its starting direction is nondecreasing. As shown in the preceding proof, applying the inclusion −P/3⊆P to the segment end, or −Q/3⊆Q on the polar path, gives HB≤27/κ.

Set j=T−2, the number of complete segments in this prefix preceding the crossing segment. They cover an angle of at least max(0,θ₀−δ). Define g(t)=j log sec(max(0,t)/j) for t<jπ/2. This function is convex on its domain. Jensen and the tangent line to g at θ₀ give

    log u ≥ g(θ₀−δ) ≥ g(θ₀)−δ tan(θ₀/j).

In the first inequality we may discard the additional radial growth during the partial segment itself. Also −log(1−s)≥s for 0≤s<1 and tanδ≥δ. Since j≥7, we get

    (log B)/2 ≥ (tanδ tanε)/2 ≥ δ tan(θ₀/j).

Hence u√B≥sec(θ₀/j)^j and the claimed constants follow.

Apply this argument on both paths, producing B₁ and B₂. The geometric mean of HB₁≤27/κ and HB₂≤27/κ gives

    54/41 ≥ H√(B₁B₂) = (u√B₁)(v√B₂) > 1.160 × 1.138 > 54/41.

This contradiction proves R/r<41/2. All decimal constants appearing in the inequalities are exact rationals. The numerical estimates can be replayed with [check_angle_41_over_2.py](check_angle_41_over_2.py), which imports the rational cosine bounds from [check_angle_21.py](check_angle_21.py).
