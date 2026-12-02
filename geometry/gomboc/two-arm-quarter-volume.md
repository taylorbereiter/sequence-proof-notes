# Three terminal corners account for more than a quarter of the solid

Research directed by Taylor Bereiter. Mathematical development and exact checks by OpenAI Codex. December 3, 2026. Research note awaiting external review.

Let \(P\) be a convex, uniformly dense three-dimensional polyhedron with ten corners. Work at its volume centroid. Suppose the corners can be arranged on two chains of seven and two steps leading away from a common corner \(p\). On every step from parent \(v\) to child \(x\), assume \(x\cdot(v-x)\ge0\). Delete the last three corners of the seven-step chain, and let \(K\) be the convex hull of the seven remaining corners. Then
\[
                         |K|<\tfrac34|P|.
\]

This gives a volume test for any proposed realization of this tree. It also holds if some of the nine comparisons connect nonadjacent corners. Neither the face list nor the number of stable equilibria enters the proof. The fraction \(1/4\) is a certified lower bound for the omitted volume. Its optimal value remains open. [Sharp opposite-ray bound for the two prefixes](sharp-two-arm-ray.md) · [Earlier volume bounds by tree depth](shallow-hull-tetrahedra.md) · [Exact checker](check_two_arm_volume.py)

The same bound holds if those last three corners **branch in any way below the fourth long-arm corner**. This covers three direct children, a child with two children of its own, a one-step and a two-step branch, and the original three-step continuation. Order the omitted vertices so that parents come first, giving them labels \(5,6,7\). Their paths after the fourth long-arm corner have lengths at most one, two and three respectively. A shorter path can be padded with copies of its endpoint, each giving a zero turn, so all the individual bounds and all counts of distinct corners used below still hold.

## Bounding all nine heights in one direction

Scale lengths so that \(|p|=1\). Every step turning by angle \(\theta\) reduces the norm by a factor at most \(\cos\theta\), with \(0\le\theta\le\pi/2\). No corner equals the interior centroid. Write \(x_1,\dots,x_7\) for the long chain and \(y_1,y_2\) for the short one. Denote the first four turns on the long chain by \(d,e,f,g\). Put \(B=15\pi/128,\ b=\min(d,B)\), and take the unit direction \(u\) obtained by rotating \(p\) toward \(x_1\) through \(b\). If \(d=0\), take \(u=p\). The height \(L(x)=u\cdot x/\cos b\) satisfies \(L(p)=1\) and \(\int_P L=0\).

We bound the negative heights of individual corners. For the first long corner, \(-L(x_1)\le0\). For short corner \(y_j\) an upper bound is
\[
 S_j=\frac{\cos^{j+1}((\pi-B)/(j+1))}{\cos B}.
\]
Indeed, multiply the cosines of its \(j\) turns and the angle of its endpoint to \(-u\) whenever the endpoint projection on \(-u\) is positive. Spherical triangle inequality and concavity of \(\log\cos\) give the claimed formula with \(b\) in place of \(B\). Increasing \(b\) to \(B\) only increases the bound.

For \(k=2,3,4\), choose an amplitude \(A_k\ge |x_k|/\cos b\) and a lower bound \(G_k\) on the angle from \(x_k\) to \(-u\). When \(d\le B\), start with \(A_2=\cos e,\ G_2=\pi-e\). Here \(u\) points directly at \(x_1\), and \(|x_1|\le\cos d\) cancels the denominator. When \(d\ge B\), put \(s=d+e\) and start with
\[
 A_2=\frac{\cos^2(s/2)}{\cos B},\qquad G_2=\pi-s+B .
\]
The product \(\cos d\,\cos e\) is at most \(\cos^2(s/2)\). The angle from \(u\) to \(x_2\) is at most \(d-B+e\) even if the chain is nonplanar. Each next turn \(a=f,g\) replaces \((A,G)\) by \((A\cos a,G-a)\).

For every \(j\ge k\), set \(n=j-k+1\). The resulting bound is
\[
             -L(x_j)\le A_k\big[\max(0,\cos(\max(0,G_k)/n))\big]^n.
\]
For \(j=k\) this bounds the point's projection directly. For \(j>k\) use the same angular argument as for the short chain, now starting at \(x_k\). Use the smallest available bound at each depth. All inequalities use the same direction \(u\). The angle variables needing interval bounds are just \((e,f,g)\) in the first case and \((s,f,g)\) in the second.

## From corner heights to volume

Normalize volume measure on \(P\) to one. Let \(r\) be the sum of the three largest negative-height bounds on the six retained corners other than \(p\). By triangulating \(K\) into tetrahedra with apex \(p\), the mean of \(L\) on \(K\) is at least \(t=(1-r)/4\). Each tetrahedron uses three distinct nonroot corners and its mean height is the average of its four corner heights. If \(K\) has zero volume, the claimed bound follows immediately.

Take the largest three negative-height bounds among **all nine** nonroot corners, in descending order \(c_1,c_2,c_3\). If their sum is less than one, the same tetrahedral calculation on \(P\) contradicts its zero mean height. Otherwise choose \(H>0\) and write \(a_i=\max(H,c_i)\). In each tetrahedron of a triangulation from \(p\), sort its three nonroot heights in ascending order. Their componentwise lower bounds are \(-a_1,-a_2,-a_3\). A uniformly chosen point in any tetrahedron has the same distribution of barycentric coefficients. Using the same coefficients on the four levels \(1,-a_1,-a_2,-a_3\) gives a random variable \(Z\) no greater than the physical height. Consequently
\[
 \mathbb E_P[(-H-L)_+]\le \mathbb E[(-H-Z)_+]
   =-H-\frac{1-\sum_i a_i}{4}
      +\frac{(1+H)^4}{4(1+a_1)(1+a_2)(1+a_3)}
   =J .
\]
For the equality, \((Z+H)_+\) is supported on the tetrahedron cut off at the corner of level 1. Its three edge fractions are \((1+H)/(1+a_i)\). Within that tetrahedron the mean excess above the cutting plane is \((1+H)/4\). Subtracting the full mean of \(Z+H\) gives the displayed formula, including when a vertex is on the cutting plane.

Let \(M=1-|K|/|P|\). Over \(P\setminus K\), the integrand \((-H-L)_+\) is at least \(-H-L\). The zero integral of \(L\) over \(P\) then gives
\[
                           J\ge (1-M)t-MH .
\]
For each feasible angular interval the checker finds \(t>0\) and \(H\) for which \(J<3t/4-H/4\). This proves \(M>1/4\).

## Exact verification

Run <code>python -B -S check_two_arm_volume.py</code> with standard Python. The initial closed intervals are \(0\le e,f,g\le\pi/2\) in the aligned case, and \(B\le s\le\pi,\ 0\le f,g\le\pi/2\) in the saturated case. On each box, the checker takes upper amplitude bounds from the lower turn endpoints and lower angular gaps from the upper turn endpoints. It rounds every projection bound upwards to a multiple of \(10^{-6}\). The cosine evaluation uses alternating rational Taylor bounds, with a rational enclosure for \(\pi\) derived from Machin's identity.

If the three full caps cannot contradict centering on their own, the checker tests \(H\in\{0.22,0.20,0.24,0.26\}\). Clearing positive denominators, the required integer test is the scaled form of
\[
 \big[3(1-r+4H)+4(1-\textstyle\sum_i a_i)\big]
       \prod_i(1+a_i)>4(1+H)^4 .
\]
Unresolved boxes split along their longest side, covering both children including the common endpoint. The full replay terminates after **408 terminal boxes in the aligned case and 33,215 in the saturated case**. [Executable proof](check_two_arm_volume.py)
