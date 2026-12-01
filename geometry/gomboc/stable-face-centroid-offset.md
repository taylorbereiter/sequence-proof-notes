# Three nine-face patterns force the stable face's center away from its resting point

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

Consider a convex polyhedron of uniform density with nine faces and a unique stable face. Use the nondegeneracy and radius-order conventions of the nine-face census. Label the faces $0,\ldots,8$ in order of decreasing polar radius, with stable face $F_0$ first. Three of the six remaining ten-arrow patterns force the area centroid $c_0$ of $F_0$ to lie more than $10/(9\sqrt3)$ inradii from the point where the solid rests on that face. Their diagrams are 20, 26 and 35 in the census. These results apply at any edge count. [Nine-face arrow definitions and first census](nine-face-weighted-arrow-census.md) · [Stable-face contact inequality](stable-foot-weight-census.md)

### What the certificates prove

Write $q_h\cdot x\le1$ for face $h$ with the uniform **volume** centroid as origin. Let $u_j$ be four times the fraction of volume in the pyramid from the origin to $F_j$. The area centroid $c_j$ enters the geometric weights through $W_{hj}=\tfrac34u_j(1-q_h\cdot c_j)$. Thus $W_{h0}>u_0$ is equivalent to $q_h\cdot c_0<-1/3$. The computer certificates prove these strict inequalities for the following pairs of diagram and label. [Geometric weight identities](coupled-opposition-weights.md)

| Diagram | Labels $h$ forced to satisfy $q_h\cdot c_0<-1/3$ by these certificates | Forbidden third neighbors of a triangular stable face |
|---|---|---|
| 20 | 2, 4 | 2, 4 |
| 26 | 2, 3 | 2, 3 |
| 35 | 2, 3 | 2, 3, 4 |

Each of the first six certificates assumes the single additional inequality $W_{h0}\le u_0$. It contradicts the nine-face Gram and centroid constraints with the stable contact and common geometric weight bounds. Specifically, $(u_0-W_{h0})G$ must be a nonnegative multiple of the common Gram matrix $G$ under that assumption. The replay reconstructs every inequality, including the bounds that follow from any face's sole possible uphill parent being a true polar neighbor. Each certificate checks 235 integer matrix blocks with zero rounding charge.

### Distance on the stable face

Rescale the solid so its inradius about the volume centroid equals one. Its physical resting point on $F_0$ is then $b=q_0$, with $|b|=1$. The area centroid lies in the same plane, so $c_0=b+t$ for $t\perp b$. Write $T=|t|$.

All three diagrams force $q_2\cdot q_1\ge |q_2|^2$ and $q_1\cdot q_0\ge |q_1|^2$. Along the three spherical turns from $q_0$ to $q_1$, $q_2$ and $-c_0$, the first two inequalities bound each new length by the previous length times the cosine of that turn. The last turn contributes the cosine in $-q_2\cdot c_0$. All three cosines are positive because $-q_2\cdot c_0>1/3$ and the first two vectors are nonzero. The turns sum to at least $\pi-\arctan T$, the angle between the endpoints. Concavity of $\log\cos$ on $[0,\pi/2)$ gives

$$\frac13<-q_2\cdot c_0\le\sqrt{1+T^2}\cos^3\!\left(\frac{\pi-\arctan T}{3}\right).$$

Put $\theta=(\pi-\arctan T)/3$. Since $\cos(3\theta)=-1/\sqrt{1+T^2}$, the strict inequality gives $-\cos(3\theta)<3\cos^3\theta$. The triple-angle identity reduces this to $\cos^2\theta>3/7$. At the threshold $\cos(3\theta)=-9\sqrt3/(7\sqrt7)$ and $T^2=100/243$. Since $T$ increases as $\theta$ decreases, this proves the claimed bound. In the original scale $|c_0-b|>10r/(9\sqrt3)$, where $r$ is the inradius about the volume centroid. The polygon centroid inclusion also puts $b+\tfrac32(c_0-b)$ on or inside the stable face. Consequently some corner of the stable face is more than $5r/(3\sqrt3)$ from the resting point.

### Which triangular stable faces are excluded

For any triangular physical face $F_j$ and neighboring physical face $F_h$, two of the three vertices of $F_j$ satisfy $q_h\cdot v=1$. For the remaining vertex $w$, the volume-centroid inclusion $-P/3\subseteq P$ gives $q_h\cdot w\ge-3$. The triangle's area centroid is the average of its three corners. Therefore

$$\frac{4 W_{hj}}{u_j}=1-q_h\cdot w\le4.$$

Hence a triangular stable face cannot be adjacent to any label in the table's middle column. Each diagram already requires two specific neighbors of the stable face through compulsory uphill edges. These are labels 1 and 3 for diagram 20, 1 and 4 for diagram 26, and 1 and 5 for diagram 35. A seventh certificate in diagram 35 contradicts the simultaneous bounds $W_{10},W_{40},W_{50}\le u_0$. This excludes label 4 as the triangular stable face's third neighbor in that diagram. The six diagrams themselves remain open to these tests.

Run `python -B -S verify.py` with assertions enabled in the extracted packet to replay all seven certificates. The program uses only the Python standard library. [Exact proof data and standalone checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-stable-centroid-offset.zip)
