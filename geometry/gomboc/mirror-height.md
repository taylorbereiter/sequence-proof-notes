# What changing the height can do for the 56-edge mirror solid

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

The solid has 56 edges, three stable faces, and one unstable corner at its uniform volume centroid. Its mirror section already has one stable side and one unstable corner. The extra stable faces are reflections of each other. **No positive scaling perpendicular to the mirror turns this specimen into a prize-class solid.** This covers arbitrarily large and small changes of height. Local changes to the faces and changes in the shape of the mirror section remain possible.

Let the mirror be the plane of the first two coordinates. Stretch the third coordinate by $k>0$ and put $t=k^2$. Write the defining inequalities as $n_i\cdot x\le h_i$, let $c$ be the exact volume centroid, and set $s_i=h_i-n_i\cdot c>0$. The transformed centroid is the same stretch of $c$, by change of variables. A prime denotes the first two components of a vector.

The perpendicular projection of the new centroid onto face $i$ lies strictly inside that face precisely when, for every other face $j$,

$$
t\big(s_j\lVert n'_i\rVert^2-s_i n'_i\cdot n'_j\big)
+s_j n_{iz}^2-s_i n_{iz}n_{jz}>0 .
$$

Indeed, in transformed coordinates the normal is $(n'_i,n_{iz}/k)$. Substituting the foot into the other supporting inequalities and multiplying by the positive quantity $t$ gives this formula. If $v,w$ are vertices measured from the original centroid, vertex $v$ gives a strict unstable balance precisely when, for every other $w$,

$$
v'\cdot(v'-w')+t v_z(v_z-w_z)>0 .
$$

Thus each face or vertex has one open interval of positive squared heights on which it gives a strict equilibrium, possibly empty or unbounded. All endpoints come from rational inequalities. The exact data give 34 distinct positive endpoints, dividing the ray into 35 open intervals. At each listed endpoint a face or corner which was strict on one side has a contact on the boundary of its face or normal cone. Such a parameter is degenerate. An isolated degenerate contact elsewhere in an open interval cannot create a qualifying solid there, since the two strict counts already exclude it.

The only region with a single stable face starts at a height multiplier between 311.75 and 311.76. Throughout this region the solid has three unstable corners. The region with a single unstable corner ends at a height multiplier between 3.75 and 3.76. Face 16 is stable at every positive height. The inequalities and finite count apply to this one shape, whose original height corresponds to $k=1$.

[Exact planes, two three-dimensional checkers and mirror-section check](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-56-edge-mirror-near-miss.zip) · [All-height checker and independent sample cross-checks](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-56-mirror-stretch-exclusion.zip)
