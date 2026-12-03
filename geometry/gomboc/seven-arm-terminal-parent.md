# One uphill edge from an exceptional highest corner to wall 6

Research directed by Taylor Bereiter. Mathematical development, computation and internal verification by OpenAI Codex. Research preprint awaiting external mathematical review.

Stand a hypothetical nondegenerate, uniformly filled 17-edge Gömböcedron on its unique stable face. Consider the canonical face tree with arms 0–1–2–3–4–5–6–7 and 0–8, with the stable face labeled 0. **Any highest corner outside walls 6 and 7 has its canonical physical uphill parent on wall 6.** The parent touches precisely walls 2, 5 and 6, possibly also wall 7. The preceding physical child is trihedral and touches precisely walls 3, 4 and 5. Thus the forced path of two physical uphill edges lies entirely in wall 5.

The two local inequalities used below apply across every realization with the indicated features and height. The conclusion identifying the shared terminal wall additionally uses the exhaustive 17-edge atlas, the earlier exclusions in its census, and four individual infeasibility certificates. The conclusion permits a highest corner outside the terminal walls.

## Local geometry

The earlier seven-arm theorem shows that an exceptional highest corner meets precisely walls 2, 3 and 5. Write it as $p$ and its physical parent as $y$. Their common edge lies on walls 2 and 5. The only outstanding roof has upward-facing walls 3 through 7, with standing height ratio $2.9<A\leq 3$. The former theorem and its exact arithmetic come in the embedded precursor.

Let $x$ be the other endpoint of the physical edge through $p$ along walls 3 and 5, and let $a$ be the corresponding endpoint along walls 2 and 3. The dual edge 3/5 lies outside the canonical face tree. Hence its corresponding physical edge belongs to the complementary corner tree. Since the parent of $p$ is $y$, the two physical arrows are $x\to p\to y$. Their dot-product inequalities hold also at a weak derivative. With centroid at zero they read $x\cdot p\geq |x|^2$ and $p\cdot y\geq |p|^2$.

In the normalization where the stable face is one unit from the origin, write each physical supporting plane as $q_j\cdot z=1$. Take a Gram matrix of seven wall normals and the four physical points $p,y,a,x$, with each physical vector scaled by $2/41$ as in the precursor. Its submatrix on the common normals, top and parent agrees with the earlier Gram matrix. Every actual corner obeys $-3\leq q_j\cdot z\leq1$, with equality on its incident walls. Every corner lies at or below the height of $p$. No normal on the edge omitted by one tree is assumed to have a particular derivative sign. The two exact tests impose incidence of $y$ with wall 0 and wall 1 respectively, in addition to 2 and 5. Each test contradicts the other necessary conditions throughout the entire closed height interval. These tests allow any number of sides on wall 3.

## Binding the result

The prior atlas has 1,421 possible locations for such a highest corner. The two tests remove 664 locations. Of the 757 left, four have parents that miss wall 6. Each of these four complete assignments has an exact contradiction using the physical fan, nearest-point and centroid conditions from the earlier assigned-face method.

| Layout | Physical tree | Unstable corner | Stable face |
| ---: | ---: | ---: | ---: |
| 286 | 23164 | 8 | 7 |
| 286 | 71388 | 9 | 6 |
| 314 | 28017 | 8 | 2 |
| 314 | 30132 | 8 | 1 |

The checker reconstructs the physical tree, its orientation, and both endpoints of the 3/5 edge. For every one of the other 753 positions, it reads the complete lists of faces at $x,p,y$ directly from the atlas. These tests also allow an endpoint of a highest edge to serve as the chosen highest corner.

On the later 60,005-assignment checkpoint, 1,400 of the 1,421 locations were still live. The two local tests remove 654, and the four full-assignment contradictions remove four more. This leaves 742 off-terminal locations across 225 layouts. Excluding a possible location still allows a different highest corner. The decrease in complete assignments is four, to 60,001 on the same 510 layouts. These counts precede combination with concurrent proofs.

## Exact replay

Extract the ZIP, then run `python -B -S replay.py`. The checker authenticates and replays the earlier seven-arm package, checks both new shared-matrix certificates in two pivot orders, checks the four physical fan certificates in two pivot orders, and rebuilds the atlas counts. The two global certificates have 310 positive definite matrices each and zero padding charge. The files `excluded.json.gz` and `remaining-sites.json.gz` distinguish the four complete assignments from the surviving possible highest locations. [Exact proof archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-arm-terminal-parent.zip)
