# How many new wall directions do the small examples need?

Research directed by Taylor Bereiter with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Start with the outward wall directions of one of six fixed polyhedra. Keep any subset and choose its wall offsets freely. Introduce additional walls with completely free directions and offsets. For the resulting solid to have a unique nondegenerate stable face with no degenerate equilibria at its homogeneous centroid, the following minimum numbers of new directions are necessary.

| Starting solid, by edges | Necessary new directions | Upper bound on the cosine product with one fewer direction |
|---:|---:|---:|
| 27 | 4 | 0.317 |
| 28 | 4 | 0.325 |
| 36 | 3 | 0.210 |
| 37 | 1 | 0.094 |
| 38 | 2 | 0.208 |
| 48 | 2 | 0.303 |

Each bound is strictly below the required 1/3. The counts are lower bounds on how many changes a construction needs. They give no existence claim at the next number. Reorienting an old wall amounts to discarding its old direction and supplying its new one. The displayed edge counts identify the starting examples and do not constrain the final solid.

## Eliminating the unknown directions

In the polar of a homogeneous polyhedron with a unique stable face, there must be a path from the opposite ray to the unique unstable vertex. All its turns have positive cosine, the cosines have product at least 1/3, and radius increases strictly at every nonzero step. These properties follow from the tangent cones and the centered inclusion −P ⊆ 3P. The direction of each polar vertex is the outward normal to an actual wall. [Derivation of the route condition](bounded-wall-rotations.md)

If two fixed unit directions are separated by angle θ and a path connects them through s additional rays, the product of the s+1 cosines is at most cos(θ/(s+1)) to the power s+1. Indeed the angular distances sum to at least θ, and log(cos t) decreases and is concave on [0,π/2). For a direct step we set the bound to zero when the dot product is nonpositive. The estimates permit all intermediate directions, including directions with no possible realization by actual edges.

For fixed original directions a,b, compute the route bound Dⱼ(a,b) allowing up to j new interior directions. First obtain D₀ by allowing each original direction as an intermediate vertex in turn. For j ≥ 1, the route up to its first new direction is an old route, followed by a string of s ≥ 1 new directions, followed by a route with at most j−s new directions. Maximize the products over all choices of the two old ends of the string, including coincident ends. Allowing repeated old directions enlarges the bound.

For an old root r, start at −r and allow any string of s new vertices before reaching the first old direction i, then use Dⱼ₋ₛ(i,r). If the root direction z itself is new and the path contains old vertices, call the first and last old directions a and b. Combine the route from b to z with the sign reversal of the initial route from −z to a. This is a connected route from b to −a through s new directions, including z. Its end factors have the preceding angular bound. Multiply by Dⱼ₋ₛ(a,b) and maximize. The strictly increasing radii ensure each new polar vertex is visited at most once. If every visited vertex is new, there are at most j turns from the antipode to the root. For j ≤ 3 the cosine product is at most 1/8, or the traversal is impossible.

The checker works on an integer grid and rounds every upper bound upward. In particular, if c bounds cos θ, the two-turn bound is (1+c)/2. For three turns, solve 4x³−3x=c on [1/2,1] by integer bisection and cube the upper endpoint. For four, apply the half-angle formula twice. These bounds cover every real choice of the extra directions, including an extra wall becoming the stable face. [Proof, inputs and Python verifier](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-adding-wall-directions.zip)
