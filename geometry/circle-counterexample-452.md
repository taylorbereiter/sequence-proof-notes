# A counterexample to the circular construction for every cardinality

Conjecture 5.1 of Kurz, Munn and van der Sanden asserts that for every integer $n$ there is a maximizing $n$-point arrangement consisting of all integer points strictly inside a circle together with some subset of the integer points on its circumference. For $n=452$, every such arrangement spans at most **18,453** squares. An explicit set spans **18,454**. This disproves Conjecture 5.1. Munn's separate Conjecture 5.2 allows exceptional cardinalities of density zero. This result supplies one exceptional cardinality and leaves its density open. [Original paper, §5](https://oeis.org/A051602/a051602_2.pdf)

## The arrangement

Take the full lattice disk

$$
D=\{(x,y)\in\mathbb Z^2:(16x-5)^2+(16y-6)^2\le36637\}.
$$

It contains 452 points and spans 18,453 squares. Remove $(-5,11)$, which destroys 83 squares. Insert $(12,3)$, which creates 84 squares in the remaining arrangement. The resulting set has 452 points and spans 18,454 squares. All counts here can be checked by directed edges. If $p,q$ are the starting vertices and $J(x,y)=(-y,x)$, test membership of $p+J(q-p)$ and $q+J(q-p)$ for all distinct ordered $p,q$. Every square has four starting edges.

![Lattice disk with the removed and added points marked](circle-swap-452.png)

## Why only finitely many circles need testing

Call a configuration admissible if it contains all lattice sites strictly inside a circle and an arbitrary selection of its boundary sites. For every admissible $n$-point set $A$, some circle through **at least three** lattice sites realizes $A$ in this sense. Here is a proof covering also configurations originally realized with no or few boundary sites.

Consider all centers $u$ satisfying $|u-p|\le |u-q|$ for every $p\in A$, $q\in\mathbb Z^2\setminus A$. This is a nonempty intersection of closed half-planes. It is bounded: taking any $p_0\in A$ and four outside points $p_0\pm(M,0)$ and $p_0\pm(0,M)$ for $M$ sufficiently large bounds both coordinates. On this box only finitely many outside points can constrain the center, by the triangle inequality. Thus the center set is a compact polygon, possibly a segment or a point. At a vertex, at least two independent constraints are equalities. Each equality compares a farthest member of $A$ with a nearest outsider, so all of the tied points in these two comparisons have the same distance to the vertex. There are at least three distinct, and any three distinct points on that circle are noncollinear. Taking this distance as radius proves the claim.

By translations, reflections and quarter turns of the square lattice, put the circumcenter $u$ in $0\le u_y\le u_x\le1/2$. The 452nd ordered lattice distance from the origin, with multiplicities, is $\sqrt{145}$ by direct enumeration. Moving the center by $u$ changes each individual distance, and hence also its 452nd order statistic, by at most $|u|\le1/\sqrt2$. The radius just found is that order statistic. It follows that all perimeter sites $p$ satisfy

$$
\sqrt{145}-\sqrt2\ \le |p|\le\sqrt{145}+\sqrt2.
$$

For simplicity the checker enumerates the larger annulus $10\le |p|\le15$ and tests all sites with $|p|\le15$ for the interior and boundary. These ranges contain every necessary lattice site.

## Exhaustive check

The checker enumerates every noncollinear triple in that annulus whose circumcenter lies in the fundamental triangle. It uses integer equations for the two perpendicular bisectors, reduces their solution to a common denominator, and deduplicates the centers. For speed it discards an equation $2d_x u_x+2d_y u_y=h$ if $h$ is outside the range of the affine left side on the triangle, as read off from its three vertices. This filter is exact.

At each center the 452nd squared distance, after multiplying by the squared denominator, is an integer. Keep the centers with at least three sites tied at that distance. Fix all sites strictly inside and try **every** subset of the tied sites giving size 452. To evaluate each choice, enumerate all squares in the corresponding closed disk once and group them by the set of boundary vertices they require. The checker uses opposite diagonals; a pair $a,b$ has other corners $(a+b\pm J(b-a))/2$. Require both corners to be integer points in the closed disk and retain only the lexicographically earlier diagonal. This counts each square once.

| Enumeration | Count |
| --- | ---: |
| Sites in the enlarged annulus | 404 |
| Distinct triple circumcenters in the fundamental triangle | 27,048 |
| Centers with at least three sites tied at the 452nd distance | 281 |
| Boundary subsets tested, including repetitions of configurations | 5,584 |
| Largest square count over all tested subsets | 18,453 |

The explicit full disk $D$ attains that upper bound. A second implementation follows perpendicular bisectors across the fundamental triangle, finds ties at the endpoints or when a third site crosses the boundary, and counts squares by their counterclockwise sides. It independently returned 281 relevant circles, 5,584 subsets and the same upper bound of 18,453. The global optimum $S(452)$ may exceed the witness count. [Triple enumeration and explicit witness](certify_452.py) · [Bisector sweep](edge_audit_452.py) · [Earlier circular constructions](https://oeis.org/A348469)

A third standard-library check enumerates a tighter 228-site annulus and uses bit operations on rows to count squares. It found 5,021 distinct selections after identifying duplicates, with the same maximum. [Bitboard checker](independent_452.py)
