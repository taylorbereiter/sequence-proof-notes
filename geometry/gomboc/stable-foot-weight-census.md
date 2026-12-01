# The stable face supplies two bounds on its entire column of centroid weights

Research directed by Taylor Bereiter. Proof and computation with OpenAI Codex. December 2, 2026. Computational preprint awaiting external review.

The preceding nine-face census left seven ordered diagrams at the maximum of ten uphill arrows. This supplement rules out diagram 32 as well. Its eight possible-parent sets, listed in order of decreasing polar radius after the stable root 0, are `{0}`, `{1}`, `{2}`, `{3}`, `{0}`, `{4}`, `{4,6}`, and `{6,7}`. Thus at most six of the original 52 ten-arrow diagrams remain after these certificates. [Previous census and definitions](nine-face-weighted-arrow-census.md)

Let $P=\{x:q_h\cdot x\le1\}$ be measured from its uniform volume centroid. Write $c_j$ for the area centroid of facet $F_j$, and $u_j$ for four times the fraction of volume in the pyramid from the origin to $F_j$. The actual polar opposition weights are $W_{hj}=\tfrac34u_j(1-q_h\cdot c_j)$. Normalize the largest polar radius to one, and label its vertex $q_0$. Its supporting plane is tangent to the centered unit ball at $b=q_0$, so $b\in F_0$. Write $G_{ij}=q_i\cdot q_j$.

**Stable-face weight inequality.** For every label $h$,

$$u_0(1-G_{h0})\ \le\ 4W_{h0}\ \le\ u_0(9-G_{h0}).$$

The three-dimensional centroid inclusion $-P/3\subseteq P$ puts $f_h(x)=1-q_h\cdot x$ between zero and four everywhere on $P$. The two-dimensional centroid inclusion on the polygon $F_0$ gives $p=(3c_0-b)/2\in F_0$. Affineness yields $3f_h(c_0)=f_h(b)+2f_h(p)$. The bounds follow. For any $b\in F_j$ the same proof gives $u_j f_h(b)\le4W_{hj}\le u_j(8+f_h(b))$. [Earlier centroid-weight identities and actual adjacency bound](coupled-opposition-weights.md)

### Exact application to diagram 32

The checker uses all nine opposition identities and the common pyramid-weight row. Each coefficient is multiplied by the same Gram matrix $G$, as in the first proof. The two displayed inequalities are linear in this lifted system because $u_0G$ is one of its blocks. Adding these inequalities gives a contradiction on **163 matrix blocks**, without marking any actual edge of the polyhedron.

The packet also includes a separately computed 235-block certificate. It adds $W_{hj}\le3u_j$ for all faces and $W_{hj}\le2u_j$ on compulsory adjacencies. For the latter inequality take $b$ on the common edge, so $f_h(b)=0$. Whenever a face has a single possible uphill parent, that parent is a true polar neighbor because the incident edges generate its tangent cone. For each permitted bound $W_{hj}\le L u_j$, the matrix $(u_j-W_{hj}/L)G$ is a further nonnegative scalar multiple of $G$ with coefficient at most one. Both sets of multipliers need zero rounding allowance at the stored integer scale $10^{23}$. The exclusion applies irrespective of the number of edges of the original body.

Run `python -B -S verify.py` in the extracted packet with assertions enabled. It uses only Python's standard library and independently reconstructs the diagram, geometry inequalities and exact dual certificate. [Case 32 proof and standalone replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-nine-face-stable-foot-weights.zip)
