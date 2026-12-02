# Eighteen optimal tetrahedral templates for the remaining seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

Among the 555 layouts still eligible in our seventeen-edge Gömböcedron census after the exclusion of layout 502, exactly 469 can be cut into seven tetrahedra whose vertices are original corners. The other 86 require eight tetrahedra. These minima hold for **every** convex realization with the specified physical faces. Exactly eighteen abstract arrangements suffice to give each of the 555 layouts a minimum-size partition. An arrangement records which four of the ten corners form each solid tetrahedron, up to relabeling. Each layout keeps its own physical faces and its continuous range of shapes. [Input atlas](ten-vertex-templates.md) · [Exclusion of layout 502](layout-502-complete.md)

| Minimum number of tetrahedra | Layouts | Minimum templates for that group |
|---:|---:|---:|
| 7 | 469 | 14 |
| 8 | 86 | 4 |

**December 2 census update.** Complete exclusions of layouts [429](layout-429-complete.md) and [605](layout-605-complete.md) leave 553 layouts. Both deleted layouts belonged to the seven-tetrahedron group, leaving 467 layouts in that group and 86 in the eight-tetrahedron group. Eighteen templates still suffice and are necessary. The eighteen witnesses still cover the subset, and neither deleted layout has positive weight in the rational lower-bound certificate below. The archived 555-layout computation records the original census.

The subsequent exclusions of layouts 553 and 555 left 551 layouts. At that stage the minimum was fourteen seven-cell templates plus three eight-cell templates. The further exclusions of layouts 512 and 589 reduce the eight-cell group to 83 layouts. Two templates cover them all, bringing the total minimum to sixteen. [551-layout proof and thirteen covering triples](551-volume-portfolio.md) · [549-layout proof and minimum covering pair](axial-fan-exceptions.md)

## Why the enumeration covers all minimum partitions

Consider a face-to-face tetrahedralization of a full-dimensional convex polyhedron using only its original vertices and nonflat tetrahedra. The boundary is a triangulated sphere with \(3V-6\) edges and \(2V-4\) triangles, where \(V\) is the number of vertices. If \(I\) edges run through the interior, counting face incidences and applying Euler's formula for the solid ball gives \(t=V-3+I\) tetrahedra and \(t-1+I\) internal triangular faces. For ten vertices, seven and eight tetrahedra correspond to zero and one interior edge.

Join tetrahedra in a graph whenever they share a triangular face. This graph is connected. When \(I=0\) it is a tree. A leaf shares only one triangular face with another tetrahedron. Its opposite corner occurs nowhere else, because the tetrahedra incident to that corner are connected across faces containing it (the link of a boundary vertex is a triangulated disk). That corner therefore has three edges in the triangulation. Since the triangulation retains every physical edge and a polyhedron has degree at least three at each corner, these are its three true neighbors. Their plane cuts off precisely this leaf. Deleting the corner yields the convex hull of the remaining corners, with the neighbor triangle as a new face. Recursing ends with a tetrahedron. Each permitted deletion also works in reverse for every convex realization. [Geometric proof of the corner cut](simple-corner-centroid.md)

When \(I=1\), the graph has exactly one cycle, formed by the tetrahedra around the unique interior edge \(ab\). The link around an interior edge is a circle. Remove leaf tetrahedra as before. In the remaining core every tetrahedron contains both \(a\) and \(b\), so every boundary triangle contains one of these two poles. A physical face cannot contain both, since the open segment between them lies in the interior. Thus each physical face contains exactly one pole. Conversely, for any such pair, triangulate each face incident to \(b\) by drawing the fan from \(b\). Coning these triangles to \(a\) fills the polyhedron with positive-volume tetrahedra, as is seen by following rays from \(a\) to the opposite faces. Each such face must use this fan if every core tetrahedron is to contain \(ab\). A core can admit such a pair while still possessing a corner of degree three. The enumeration tries both the two-pole construction and every valid corner deletion at every step. Together these give every partition with at most one interior edge, in every realization.

## Why eighteen is the minimum

The checker generates the partitions for all 555 maps, retains the minimum cell count on each map, and identifies equal arrangements under bijections of the ten vertices. It finds 267 arrangements. The supplied eighteen arrangements and 555 explicit corner bijections give coverage. A separate polygon check verifies that each proposed partition tiles the original physical faces.

For the lower bound, the archive assigns nonnegative rational weights to layouts. Every one of the 267 admissible arrangements covers layouts of total weight at most one. The seven-cell layouts have total weight \(215/16>13\), and the eight-cell layouts have total weight \(10/3>3\). At least fourteen and four arrangements, respectively, are necessary. No arrangement can belong to both size classes. The conclusion concerns portfolios that attain the minimum cell count on every layout.

## A shared constraint on volume and center of mass

Let \(abc\) be an internal triangular interface whose three edges lie on the boundary of the solid. The entire section of the solid by the plane of \(abc\) equals that triangle. Indeed, a supporting plane through each of its edges gives an inward supporting halfplane of the section. Their intersection is the triangle. The section plane cuts the interior, so each of those three supporting lines is genuine. Consequently any connected group of cells in a seven-cell tree forms a convex solid. It is the intersection of the original solid with the retained halfspaces of the interfaces cut around the group. The same conclusion holds in an eight-cell partition whenever the group is connected and every interface cut around it is a bridge of the dual graph. Such a bridge cannot contain the interior edge, whose incident tetrahedra lie on the cycle.

Let \(x,y\) be the opposite corners of adjacent tetrahedra at such an interface, and let \(m_x,m_y\) be their volumes. Because they share a base, their distances from the section are proportional to their volumes. The line segment \(xy\) meets the triangle in the specific point

\[
z=\frac{m_y x+m_x y}{m_x+m_y}.
\]

If \(x,y\) share a physical face, \(z\) lies in the open edge of \(abc\) contained in that face. Otherwise \(z\) lies in the relative interior of the triangle. To see this, any supporting plane containing the interior point \(z\) of segment \(xy\) must contain both endpoints. The point \(z\) cannot be an original corner, since original corners are extreme points. This also proves uniqueness of the common physical face in the edge case.

Root a seven-cell tree at any tetrahedron. At each step the child introduces one new corner, and its position obeys

\[
y=(1+r)z-rx,\qquad r=m_y/m_x.
\]

Once the masses and the four root coordinates are fixed, the remaining six choices of \(z\) lie in specified triangles or edges, expressed by barycentric weights. Every affine measurement of a generated corner, or of the volume centroid, is affine in each step's weights separately. This follows by induction along the tree. To bound any fixed linear combination of projected corners, it therefore suffices to evaluate the choices where each barycentric vector picks a single allowed endpoint. Repeated convex interpolation proves the bound, even though the endpoint choices can represent degenerate or invalid physical shapes. The bounds enclose every genuine realization with the given data. Further physical-face conditions can tighten them.

For the chosen witnesses, the 469 seven-cell layouts use 96 to 729 endpoint choices each. The archive implements this reduction with rational arithmetic. As a reproducible example, fix the actual masses and four root projections from the supplied realization of layout 0. Its horizontal vertex coordinates range from 0 to 1 after rescaling. The endpoint calculation alone places its horizontal center of mass between 0.34303 and 0.36347 (rounded outward). Independent volume integration gives 0.35338 to five decimal places. The example conditions on measured masses and root data. To exclude a whole layout one must also cover its possible masses, root geometries and equilibrium conditions.

## Reproduction

Download the [standalone exact checker, templates and labeled witnesses](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/optimal-volume-templates.zip). From the extracted directory run the following with Python's standard library and assertions enabled.

~~~sh
python -B -S check_volume_template_portfolio.py
python -B -S check_volume_template_sections.py
python -B -S volume_template_extrema.py
~~~

The first command rebuilds the census and verifies the rational lower bound. The second reconstructs an integer-coordinate representative of each layout, cross-checks its mass and centroid using two integrations, and verifies all separating interfaces reported for the chosen partitions. The third reproduces the projected-centroid example. In the witnesses file each template lists its tetrahedra by their four abstract vertices, and each layout's vertices array maps those abstract vertices to the numbered physical corners of its input map.
