# Why the last nine-face path fails at a radius ratio of 4.8

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

**Theorem.** A uniform-density convex three-dimensional polyhedron with nine faces and a unique strictly stable face in the nondegenerate class has R/r > 24/5 about its volume centroid. Here R is the distance to the farthest corner and r is the distance to the nearest face plane. In particular every seventeen-edge Gömböcedron candidate satisfies **4.8 < R/r < 20.5**. Its count of edges is still undetermined. [Previous nine-face theorem and independently reproducible inputs](cap-centroid-path.md) · [New four-fit certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-plane-width.zip)

## A width inequality

Let x₀,…,xₙ₋₁ be the vertices of a three-dimensional convex polyhedron that contains a ball of radius r. Take points y₀,…,yₙ₋₁ in any one affine plane. Then

    Σᵢ |xᵢ−yᵢ|² ≥ 2r².

Take a unit normal to the plane. All the yᵢ have the same coordinate along that normal. Among the xᵢ, the greatest and the least such coordinate differ by at least 2r because the convex hull contains the ball. The two corresponding signed residuals therefore differ by at least 2r. Their squares sum to at least half the square of their difference. This proves the inequality, including when all the fitted points lie on one line or coincide.

## How a plane constraint enters the proof

Take the polar of the solid about the volume centroid. It has nine vertices and the same R/r. Call its farthest vertex x₀. Suppose R/r≤24/5. The earlier sphere-coverage and centroid calculation leaves one possible tree of shadow relations, shaped like a path with arms of lengths two and six from the root. It also bounds each squared vertex radius relative to |x₀|². Those facts hold for all possible choices of shadow parents. In particular if changing a parent would produce a different tree shape, that alternative vertex cannot shadow the child. [Earlier certificate](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-cap-coverage-and-centroid.zip)

For any fixed 9-by-2 integer table W, define bₖ=ΣⱼWⱼₖxⱼ/32 for k=1,2. Let m be the arithmetic mean of the nine polar vertex vectors and put

    yᵢ = m + Wᵢ₁ b₁/32 + Wᵢ₂ b₂/32.

These nine points always lie in one affine plane. The choice of W may come from an approximate calculation because the width inequality holds for *every* table W and *every* realization of the solid. Consequently Σᵢ|xᵢ−yᵢ|² ≥ (25/288)|x₀|². Expand this inequality in the inner products Gᵢⱼ=xᵢ·xⱼ. It is now a linear constraint on G with rational coefficients. Four such tables appear in the certificate.

The polar vertex vectors must also satisfy the volume-centroid opposition equation described in the earlier paper. There are 168 extreme choices of the coefficients in this equation. A single separating direction in the certificate gives a strictly positive projection for all 168 choices under the tree, radius and width constraints. By linearity it gives a positive projection for every permitted combination, contradicting the required zero vector. The independent checker expands the four sums of residual squares by symbolic rational arithmetic and verifies all 168 positive-definiteness certificates with integers.

The approximate matrices that suggested the four fits allowed the corners to sit close to a common plane. The proof covers every solid satisfying the hypotheses. It does not assign any probability to the remaining possibilities above the radius threshold.

Extract the archive and run `python -B -S check_width_path.py` with Python 3.10 or later and assertions enabled. To regenerate the preceding classification and the radius bins independently, also run the previous archive's `check_cap_moments.py`. The current archive includes the copy of its conditional index and the inverse-radius bins used in this extension.
