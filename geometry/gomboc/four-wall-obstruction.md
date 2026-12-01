# Four supporting walls force two unstable equilibria

Research directed by Taylor Bereiter with OpenAI Codex. December 2026. External mathematical review is pending. The rational example derives from Tancredi Schettini Gherardini’s homogeneous polyhedron. His MIT license accompanies the coordinates. [Original construction](https://arxiv.org/abs/2609.07827)

A particular 274-edge polyhedron has two stable faces, two saddle edges and two unstable corners at its uniform volume centroid. Four of its 127 supporting walls already force two unstable equilibria on a much larger family. The other walls can be replaced, and the replacement polyhedron can have any number of faces or edges. Two specified points must remain in the replacement solid, and its reference point must lie in the stated ball. The result leaves the minimum edge count of a homogeneous mono-monostatic polyhedron open.

## The four walls

Use the integer halfspaces from the archive, indexed from zero. In these fixed coordinates let $A$ be the intersection of walls 54, 70 and 76, and $B$ the intersection of walls 0, 21 and 66. The complete incident wall sets in the original polyhedron are $\{54,70,76,95\}$ and $\{0,21,66,71,90,91\}$. Write $c_0$ for its uniform volume centroid.

**Theorem.** Let $P$ be any compact full-dimensional convex polyhedron containing $A$ and $B$ and contained in the four original closed halfspaces 12, 46, 70 and 122. At every interior reference point $c$ with $\|c-c_0\|\le 0.03284126$, $P$ has at least two strictly unstable vertices. The conclusion applies to a homogeneous replacement whenever its own volume centroid satisfies the distance bound. The marked points can become ordinary boundary points or interior points where the halfspaces permit it.

The four halfspaces cut the plane $93712x+98826y+5028z=100000$ in a bounded quadrilateral. Its four corners are determined by the wall pairs $(12,46),(46,70),(70,122),(122,12)$. The points $A,B$ lie strictly on opposite sides of the plane. For every corner $z$ of the quadrilateral, every $p\in\{A,B\}$ and every pole in the stated ball, the checker verifies

$$\|z-c\|^2<\|p-c\|^2.$$

**Proof.** The squared distance from $c$ is convex, so throughout the quadrilateral it is at most its largest value at a corner. Intersect $P$ with each of the two closed halfspaces of the separating plane. On each half, a maximum of squared distance exists. Its value is at least the value at the marked point on that side. The strict corner inequalities force this maximum to lie strictly away from the cut. Each maximizing point is therefore a local maximum of squared distance in the original $P$.

Strict convexity of squared distance puts such a maximum at a vertex. Along any incident edge $v+td$ at that vertex the squared distance equals $\|v-c\|^2+2t(v-c)\cdot d+t^2\|d\|^2$. Local maximality gives $(v-c)\cdot d<0$, since equality would give an immediate increase. Thus the vertex is strictly unstable. The two maxima lie on opposite sides. This proves the theorem.

Adding halfspace 39 gives a second certificate with a larger pole ball of radius $0.03782519$. Its pentagonal section uses the plane $290694x+89051y+47002z=100000$. Both radii are in the coordinate units of the supplied halfspaces.

## Exact checks and scope

The checker eliminates $z$ from the plane equation and clips each pair of its projected wall lines using rational arithmetic. A positively spanning triple of projected outward normals certifies boundedness. For a marked point $p$ and a section corner $z$, the squared-distance difference equals $\|p\|^2-\|z\|^2-2c\cdot(p-z)$. Its minimum $m$ on a rational box containing $c_0$ occurs at a box corner. Every center within distance less than $m/(2\|p-z\|)$ of $c_0$ therefore has a strictly positive difference. The checker verifies a strict lower bound on this quotient for every pair.

In one attempted repair, all 49 original vertices incident to at least four faces were held fixed. The remaining supporting planes varied in 149 independent scalar coordinates before the centroid and equilibrium conditions were imposed. Each of the four walls named in the theorem contains three noncollinear fixed vertices and therefore stays in its original plane wherever its original incidences are retained. The two marked points also stay fixed. The result explains why repairing other walls while keeping the centroid in this ball cannot produce a single unstable equilibrium in this family.

The solid has canonical plane-data SHA-256 `1189a7e782ca94b2ebebd1a9078d55bb4446caddd01882d68d0b1de52f5de02d`. The archive contains the original integer halfspaces, two independent equilibrium and centroid checkers, the projected-section checker, and a replay command. From its extracted directory run `python replay_all.py` with NumPy and SciPy installed. The section checker alone uses the Python standard library and the supplied centroid enclosure. [Download the reproduction archive](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-four-wall-obstruction.zip)

Archive SHA-256 is `bcf07a3df8cf14f56d9dda8cf67e6066555f848ffd44bc73d610addaa68ef12a`. [Section checker](check_four_wall_section.py)
