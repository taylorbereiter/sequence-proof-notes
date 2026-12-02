# A solid with one unstable corner leaves more than one part in 91 outside every tetrahedron

Research directed by Taylor Bereiter, with proof and exact computations by OpenAI Codex. December 2026. External mathematical review is pending.

Let $P$ be a full-dimensional uniform convex polyhedron in three dimensions. If it has exactly one strictly unstable vertex about its volume centroid, every tetrahedron $T\subseteq P$ satisfies

$$
\frac{\mathrm{vol}(T)}{\mathrm{vol}(P)}<\frac{90}{91}.
$$

Thus more than $1/91$ of the volume lies outside any four chosen corners and their convex hull. The tetrahedron may have any shape, and its vertices may be anywhere in the solid. The number of vertices, the number of stable faces, and the ratio of the largest and smallest radii of $P$ are unrestricted.

### Four plane cuts of a tetrahedron

Let $c$ be the centroid of a positive-volume tetrahedron, and number its corners $v_0,\ldots,v_3$ by decreasing distance from $c$, breaking ties arbitrarily. Write $R=|v_0-c|$. Consider the three planes through the midpoints of the four edges joining a pair of vertices to its complementary pair. Consider also the plane parallel to the face opposite $v_0$ on which the barycentric coordinate of $v_0$ equals $1/4$.

**Section lemma.** At least one of these four planes separates two corners, each of which is farther in squared distance from $c$ than every point of the section of $T$ by more than $9R^2/100$.

Here is a finite proof of the lemma. Use the reference vertices $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. Every centered tetrahedron is a linear image of these four points. Its squared norm on a reference vector $x$ is $x^\mathsf T Mx$ for one positive definite symmetric matrix $M$. More generally, the same proof works for positive semidefinite $M$ whenever $R>0$.

For a subset $S$ of the vertices use the plane where the sum of the barycentric coordinates in $S$ is $t$. Its section is the convex hull of $t v_i+(1-t)v_j$ for $i\in S,j\notin S$. This follows by splitting any point's barycentric weights into their two groups and normalizing each group. The maximum of a squared norm on the section is therefore attained at one of the listed points. The farthest corner on each side is its lowest-numbered vertex. The higher-numbered of these two witnesses has the smaller squared radius.

Suppose the chosen cut fails. For some listed section point $z$ and the smaller witness $v$, this means $z^\mathsf T Mz+(9/100)R^2-v^\mathsf T Mv\ge0$. Each such inequality is linear in the six entries of $M$. Starting with the three ordering inequalities and the inequalities $x^\mathsf TMx\ge0$ on primitive integer vectors with entries of absolute value at most two, the certificate branches on a failing section point. Opposite section points at the midplanes give the same row. The tree uses only the four planes above and has five branching nodes and eight leaves. At each leaf a displayed nonnegative rational combination of the required linear inequalities gives $-R^2\ge0$, a contradiction. The checker reconstructs the forms and verifies every coefficient of every combination using rational arithmetic. [Certificate and exact checker](check_tetrahedron_sections.py)

### Enlarging the tetrahedron to the full solid

Write $D=\mathrm{diam}(T)$, $e=\mathrm{vol}(P)/\mathrm{vol}(T)-1$, and $g$ for the centroid of $P$. For any $x\in P$ with tetrahedral barycentric coordinates $\lambda_i$, the tetrahedron plus $x$ has volume $\mathrm{vol}(T)(1+\sum_i[-\lambda_i]_+)$. The extra volume is the sum of the pyramids on the visible faces. Hence $\sum_i[-\lambda_i]_+\le e$.

Fix the cutting plane furnished by the lemma. Each point $x$ of its full section in $P$ is within $eD$ of some point $y$ of its section in $T$. Indeed, the signed weights in each group sum to $t$ or $1-t$, both positive. Within each group discard its negative weights and rescale its positive weights to their old signed total. If the discarded negative mass of a group was $a$, the change of physical position is at most $aD$: an amount $a$ was moved between convex combinations of tetrahedral vertices. The two groups together move by at most $eD$, and their totals are preserved.

The sharp inscribed-simplex centroid inequality gives $(1-e)/4\le\lambda_i(g)\le(1+e)/4$. The four changes from $1/4$ sum to zero, and their total positive part is at most $e/2$. Therefore $|g-c|\le eD/2$. [Inscribed-simplex centroid inequalities and proof](ten-percent-centroid.md)

Translate $c$ to zero and write $x=y+u$. For either witness $v$, the increase in the difference of squared radii between the section point and that witness is

$$
(|x-g|^2-|v-g|^2)-(|y|^2-|v|^2)
=2y\cdot u+|u|^2-2(y-v)\cdot g-2u\cdot g.
$$

Since $|y|\le R$, $|u|\le eD$, $|y-v|\le D$ and $D\le2R$, this is at most $(8e+8e^2)R^2$. At $e=1/90$, the coefficient is $182/2025<9/100$. The section remains strictly below both witnesses whenever $e\le1/90$.

The squared distance from $g$ attains its maximum on each closed half of $P$. Each maximizer lies strictly away from the cutting plane, since the witness on its side exceeds the entire section. It is thus a local maximum on $P$. Strict convexity of squared distance along segments makes each such point a vertex, and any incident edge with nonnegative initial derivative would give a strict increase. The two distinct maximizers are strictly unstable. This proves the theorem.

Run **python -B -S check_tetrahedron_sections.py** with standard Python 3. The cutoff is a proved bound. Its optimal value is open. [Earlier separation theorem for general cones](explicit-cone-distance.md)
