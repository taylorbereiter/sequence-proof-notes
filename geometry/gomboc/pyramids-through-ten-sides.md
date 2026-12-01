# A uniform pyramid with one unstable vertex needs at least eleven base corners

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 2026. Research preprint awaiting external mathematical review.

**Every homogeneous convex pyramid with at most ten corners on its base can balance unstably on at least two different vertices.** The tip can be above any point of the plane, including far outside the base. The conclusion holds at every positive height and allows degenerate equilibria elsewhere. Therefore a pyramid with exactly one strictly unstable vertex requires at least 11 base corners, 12 total vertices and 22 edges. The project's rational 14-sided base example places the minimum number of base corners between 11 and 14, inclusive. That example has two stable resting faces. The Gömböc prize requires exactly one.

The proof gives a planar geometric result in its own right. When a single point is added outside a convex region, the motion of its area centroid is controlled by the triangle between that point and its two tangencies. Applied to an overhanging pyramid, this lets the enlarged outline supply the same planar reference point as a pyramid with its tip projected inside that outline.

## Moving the projected tip into the enlarged outline

![A square base and a pentagonal outline give the same projected center of mass.](pyramid-centroid-transfer.png)

For example, the square $[0,2]^2$ and projected tip $(1,-2)$ have projected mass center $(1,1/4)$. The enlarged pentagon has area centroid $(1,4/9)$. Moving the tip to $(1,-1/3)$ in that pentagon gives exactly the same projected mass center.

Let $K$ be a compact convex region of positive area in the plane, let $p$ be any point, and put $Q=\operatorname{conv}(K\cup\{p\})$. Write $g_K$ and $g_Q$ for the two uniform area centroids. Define

$$p'=p+3(g_K-g_Q).$$

**Then $p'\in Q$.** More precisely, if $p$ lies outside $K$, take tangent contacts $a,b$ on the two supporting rays from $p$. The triangle $T=\operatorname{conv}\{p,a,b\}$ contains $p'$. If a support ray touches along a whole segment, its far endpoint can be chosen. When $p\in K$, we simply have $Q=K$ and $p'=p$.

For an external point use affine coordinates $p=(0,0),a=(1,0),b=(0,1)$. Area centroids respect affine changes of coordinates. The enlarged outline lies in the first quadrant, contains $T$, and agrees with $K$ outside $T$. Indeed every ray from $p$ into the quadrant of tangencies first crosses the segment $ab$ at height $t=x+y=1$ before reaching any point of $Q$ with $t>1$. Both that crossing and the ray's last point belong to $K$.

**Lower coordinate bounds.** For $0\le y\le1$, the right endpoint of the horizontal slice of $Q$ is in $K$, since the slice contains $(1-y,y)$ and the region to its right is in $K$. The left endpoint of the slice of $Q$ is $(0,y)$. Thus the added width $D(y)$ is the left endpoint coordinate of $K$, a nonnegative convex function with $D(1)=0$. It vanishes above one. The width $W(y)$ of $K$ is nonnegative and concave on its height interval. For $0<s<t<1$, comparison with the chord from $s$ to one gives

$$D(t)\le\frac{1-t}{1-s}D(s),\qquad W(t)\ge\frac{1-t}{1-s}W(s).$$

Consequently $D(t)W(s)\le D(s)W(t)$ for $s<t$, also when $t>1$. Integrating this inequality with factor $t-s$ shows that the mean height in the added region is at most the mean height in $K$. Thus $(g_Q)_y\le(g_K)_y$. The coordinate $x$ gives the same reasoning after exchanging the tangencies. We have proved $p'_x,p'_y\ge0$.

**The third side of the triangle.** Let $S=Q\cap\{t\ge1\}$ and let $A$ denote its area in these coordinates. It is part of $K$. Write $\mu_U$ for the mean $t$ on any region $U$ of positive area. If $A>0$, then $\mu_K\le\mu_S$, since all of $K$ outside $S$ has $t\le1$. The front triangle has area $1/2$ and $\mu_T=2/3$, so

$$\mu_S-\mu_Q=\frac{\mu_S-2/3}{2A+1}.$$

In coordinates $(x,t)$ the Jacobian has absolute value one. The slice width $w(s)$ of $S$ at $s=t-1$ is concave, with $w(0)=1$. If $H$ is the maximum of $s$, the triangle over the unit base going to a point at height $H$ has area $H/2$, hence $H\le2A$. Compare $w$ with the equal-area triangle profile $l(s)=1-s/(2A)$ for $0\le s\le2A$, extending $w$ by zero above $H$. On $[0,H]$ the difference $w-l$ is concave and vanishes at zero, so a positive part can only precede a negative part. Above $H$ the difference is nonpositive. Since their integrals agree, the first moment of $w$ is at most that of $l$. Thus $\mu_S\le1+2A/3$, giving $3(\mu_K-\mu_Q)\le1$. If $A=0$, then $Q=T$, $\mu_Q=2/3$ and $\mu_K\le1$, which gives the same inequality. We have shown $p'_x+p'_y\le1$. This proves the triangle assertion.

## Transferring the unstable-corner theorem

The volume centroid of a uniform pyramid over $K$ projects to $c=(3g_K+p)/4$, where $p$ is the tip projection. The front-triangle result gives

$$c=(3g_Q+p')/4,\qquad p'\in Q.$$

The earlier ten-sided planar theorem now says that whenever $Q$ has at most ten true corners, at least two distinct corners of $Q$ are strictly unstable about $c$. Both lift to strictly unstable physical vertices. Indeed, for a projected corner $u$, the horizontal change of squared distance is strictly negative toward any other projected site. The additional vertical dot product is nonpositive because each original vertex lies in one of the two extreme height planes. At distinct physical vertices with identical projections the vertical comparison is strictly negative. Thus **the perpendicular outline of any homogeneous pyramid with one unstable corner must itself have at least eleven true corners**, whatever the number of base vertices or stable faces.

For a ten-sided convex base and an external $p$, the strictly visible edges form a single arc of $k\ge1$ edges. Adjoining $p$ removes at least its $k-1$ internal corners and adds one vertex, so $Q$ has at most $12-k$ corners. If $k\ge2$ the planar result already concludes the proof. If $p$ lies on the extension of a tangent edge, the extra collinear outline labels can only decrease the true corner count. The only further case is a single strictly visible edge with a true eleven-corner outline.

## The last eleven-corner outline

Label the decagonal base counterclockwise as $x_0,\ldots,x_9$ and its single visible edge as $x_0x_1$. The projected outline is $x_0,p,x_1,\ldots,x_9$ in that order. Because $c$ is interior to $Q$, a corner other than a unique strictly unstable corner would have a neighbor with nonnegative radial derivative. Both derivatives cannot be nonnegative, since the direction from that corner toward $c$ is inside its tangent cone. Choosing these increasing edges produces a path along the outline toward its root. The omitted edge has its minimum radius at its interior foot. There are 11 choices of the omitted edge and 11 choices of root. Reversal across the visible edge gives 61 classes of these 121 assignments.

The final arithmetic uses the actual ten-sided base $K$. For each cyclic triple of its corners, its triangle area as a fraction of the base area lies in $[0,1]$. Products of these fractions with the Gram matrix of the ten base vectors and the apex projection are positive semidefinite. Triangulating $K$ gives both unit total area and the vector identity $\sum A_{ijk}(x_i+x_j+x_k+p)=0$. Four-point signed area identities couple the same triangles across different fans. The path of the projected outline supplies its weak edge and angular inequalities. These statements hold for the actual displaced apex and at every height. All vector positions are within the root radius because all sites lie in $Q$.

At each of the 61 roots and omitted-edge representatives the verifier reconstructs a strict integer contradiction, after normalizing the squared root radius to one. The area-weighted Gram entries have absolute value at most one. Fraction-free elimination verifies the positive matrices and every residual charge stays strictly below this normalized unit. The earlier full theorem for up to nine base corners is also included. A separate exact-coordinate check exercises the front-triangle relation on interior, exterior and tangent positions; the general transfer follows from the geometric argument above.

The 61 certificates contain 4,088 positive definite integer matrices. The largest adjusted error is 992,490,088 out of 10,000,000,000. Extract the 24,407,613-byte archive and run `python -B -S e17dual_pyramid_ten_check.py` with assertions enabled. The replayer uses standard Python. The archive's SHA-256 is `23050178999308d2bc078e1bcbfd76f1cb4e7edad832f9c65f20648615863afc`. [Proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/pyramids-through-ten-base-sides.zip) · [Ten-sided interior-tip theorem](upright-pyramid-ten-sides.md) · [Fourteen-sided lattice construction](mono-unstable-lattice-pyramids.md)
