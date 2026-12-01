# Sharp area increment from one radial ascent

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Take the unit sphere with its ordinary area measure. For a vector x of length X ≥ 1 let C(x) contain the unit directions u with u·x ≥ 1. Suppose x·y ≥ |x|² and |y| ≤ K, where K > 1. Write c = 1/K and t = 1/X.

The maximum of area(C(x) ∖ C(y)) for this fixed X is

    D(c,t) = 2cγ + 2η − πt
    γ = acos(√(t²−c²)/√(1−c²))
    η = acos(c√(1−t²)/(t√(1−c²))).

Choose x = Xe_z. Relative to its axis, the longitudinal component of y is at least X and its transverse component is at most B = √(K²−X²). A direction with u_z ≥ 1/X and nonnegative transverse projection toward y belongs to C(y). On the opposite half of C(x), decreasing the longitudinal component to X and increasing the transverse one to B can only decrease u·y. Thus y = Xe_z + Be_x attains the maximum.

Let C and P be the cap centers for x and y, and let T be one of their two circle intersections. On the child circle u_z=t, equality u·y=1 gives u_x=0. The geodesic triangle CPT therefore has a right angle at C. Its three sides CT, PT and CP have respective cosines t, c and c/t. The spherical sine and cosine rules give the displayed values of the angles γ at P and η at T. Degenerate endpoint cases follow by continuity.

The two spherical sectors enclosing the intersection have angles π at C and 2γ at P. Their total area is π(1−t)+2γ(1−c). Subtracting the areas of both right triangles gives the intersection area, since each triangle has spherical excess γ+η−π/2. Subtract the result from the child cap area 2π(1−t) to obtain D.

For fixed c, differentiation gives

    ∂D/∂t = 2c√(1−t²)/(t√(t²−c²)) − π.

The positive factor on the right strictly decreases from infinity to zero as t runs from c to 1. Consequently D has a unique maximizer and its squared coordinate q is the positive root of

    π²q² + c²(4−π²)q − 4c² = 0.

For K=3 the maximizing child length is approximately 2.00884633, and the maximal increment divided by 2π is approximately 0.163771554.

For a rooted shadow tree whose vertex caps cover the sphere, attach parents before children. The total covered area is at most the root cap plus the sum of the individual increments. Each increment can use its own c=1/|parent| or the common c=1/K bound.

## Nearly spherical limit

Let h=1−c and set t=1−ah, with 0≤a≤1. For fixed a in (0,1),

    ∂D/∂t → 2√(a/(1−a)) − π  as h→0.

The positive part of this expression before taking the limit is bounded by a constant times (1−a)^(−1/2) for c≥1/2, since (1−t²)/(t²−c²) = a(1+t)/((1−a)(t+c)). The maximum of D, divided by h, is the integral of the positive part of its t-derivative over the rescaled interval [0,1]. Dominated convergence gives

    lim max D(c,t)/h = ∫[a*,1] (2√(a/(1−a))−π) da = 2 atan(2/π),
    a* = π²/(π²+4).

For the last equality substitute a=sin²u. The antiderivative of the first term is 2u−sin(2u).

Suppose the caps of V vertices cover the sphere and a radial ascent from every nonroot vertex reaches a unique root. Then 4π ≤ 2πh+(V−1)max D. Since h/(K−1)→1, the preceding limit implies

    liminf (K−1)V ≥ 2π/atan(2/π) ≈ 11.08318539

along any such family with K↓1. If a convex polyhedron has one stable face and one unstable vertex with nondegenerate equilibria, one can apply the same bound to its polar with the same chosen reference. Then V+F=E+2 gives liminf (K−1)E ≥ 4π/atan(2/π).
