# A twelve-to-one tetrahedron-volume requirement in a seventeen-edge layout

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

If a homogeneous convex polyhedron realizes layout 2 of the ten-corner atlas, with corner 5 the unique unstable equilibrium and mask 59989 an uphill edge tree, then the largest and smallest tetrahedra in the seven-piece partition below have a volume ratio **strictly greater than 12**. At least one of these pieces occupies less than \(1/18\) of the solid. The tree and the partition are additional assumptions about the shape and its labeling. Other trees and unrestricted volume ratios remain possible. The statement holds for every choice of stable face. [Atlas and labeling](ten-vertex-templates.md) · [Geometry of the partitions](optimal-volume-templates.md)

The seven tetrahedra have corner sets \(3456,\ 0789,\ 1579,\ 2356,\ 2358,\ 5789,\ 2589\). The assertion concerns their physical volumes under uniform density. It follows from the position of the center of mass, directions along the edges and agreements between different partitions of the same body. If the smallest piece has volume fraction \(a\), the largest exceeds \(12a\) and the other five are at least \(a\) each.

## Scope of the finite comparison

For each of five layouts we fix one seven-piece partition. The checker verifies sixteen integer certificates. It tests their labeling and depth conditions on 727 rooted placements in the frozen comparison list. These placements passed the rooted-shape, angular fan and 494-source physical-transfer tests and survive the separate 29-source bridge ledger at the five roots being compared. The comparison measures overlap with those tests. A placement means a layout, an unstable root and a rooted spanning tree of true edges. Changing only the stable face leaves the conclusion intact. [Exact certificates, comparison data and standalone Python checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-rooted-tetrahedron-volume-ratios.zip)

| Layout | Unstable corner | Placements covered | Strongest verified volume ratios, grouped by number of placements |
|---:|---:|---:|---|
| 0 | 2 | 3 | 2 exceed 6, 1 exceeds 2 |
| 2 | 5 | 4 | 1 exceeds 12, 1 exceeds 5, 2 exceed 2 |
| 3 | 8 | 2 | Both exceed 2 |
| 4 | 9 | 13 | 5 exceed 3, 8 exceed 2 |
| 5 | 8 | 4 | All 4 exceed 2 |

In total the 26 placements receive strict restrictions on their volume ratios. The edge bounds and the count of possible unmarked layouts stay the same.

## Root projections and tetrahedron volumes

Move the uniform centroid to zero and rescale the unique unstable corner \(x_r\) to length one. A marked uphill edge from \(x_i\) to \(x_j\) satisfies \(x_i\cdot x_j\ge |x_i|^2\). Along a path to the root, radii are nondecreasing. Write \(p_i=x_r\cdot x_i\), so \(|p_i|\le1\) and \(p_r=1\). For depth \(d\ge1\),

\[
p_i\ \ge\ -\cos^{d+1}\!\left(\frac{\pi}{d+1}\right).
\]

Indeed, if the angle to the root is \(\theta\), the product of the cosines of the path turns is at most \(\cos^d(\theta/d)\) by the spherical triangle inequality and concavity of log cosine. This product bounds \(|x_i|\) from above. On \(\pi/2\le\theta\le\min(\pi,d\pi/2)\), the largest value of \(-\cos\theta\,\cos^d(\theta/d)\) is \(\cos^{d+1}(\pi/(d+1))\), by differentiation, with the depth-one case immediate. We use rational lower bounds \(\ell_i\) for \(p_i\). The upper bounds for the negative projection magnitude increase with the permitted depth, so a depth limit can cover several trees. The checker verifies the rational rounding.

For an increasing four-tuple \(t\) let \(\Delta_t\) be its oriented tetrahedron volume divided by the volume of the entire polyhedron. Introduce the products \(Z_{t,i}=\Delta_t p_i\). Volumes and products have absolute value at most one, even if a tuple does not belong to a partition. Four corners on the same physical face give zero throughout. An oriented physical face fixes the signs of all determinants with three corners in that face and one strictly inside its supporting halfspace. The opposite induced orientations on two tetrahedra meeting along an internal triangle propagate the signs through each partition. Reflecting the coordinate system if needed makes the face cycles outward.

The determinants with a fixed corner 0 form a set of 84 coordinates. Each remaining determinant is the alternating sum of four such coordinates, by signed simplex addition. The identical linear relation holds with all terms multiplied by \(p_i\). In addition each five-tuple \(a_0<\cdots<a_4\) satisfies

\[
\sum_{j=0}^{4}(-1)^j Z_{a\setminus a_j,a_j}=0 .
\]

This is the determinant expansion obtained by adjoining the column of \(p_i\) to the four columns of homogeneous vertex coordinates. The new column is a linear combination of the coordinate columns.

For a tetrahedron of known sign \(s_t\), set \(m_t=s_t\Delta_t\). The bounds \(\ell_i m_t\le s_t Z_{t,i}\le m_t\) are linear. Each seven-piece partition supplies two further identities,

\[
\sum_{t}m_t=1,\qquad \sum_t\sum_{i\in t}s_t Z_{t,i}=0 .
\]

The second one computes the centroid projection using the mean of the four corner projections in each tetrahedron. The checker enumerates all sequences of degree-three corner cuts, deduplicating the resulting seven-cell partitions. It finds respectively 56, 48, 14, 39 and 12 such partitions on the five layouts. Every cut is valid for every convex realization of the physical faces.

Consider adjacent cells \(t,u\) with opposite corners \(x,y\) and common triangle \(T\). Each edge of \(T\) is on the boundary, so the entire plane section through \(T\) equals \(T\). The intersection of \(xy\) with \(T\) has projection \((m_u p_x+m_t p_y)/(m_t+m_u)\) by the ratio of heights over the common base. If \(x,y\) share a physical face the intersection also lies in that face, reducing the possible averaging set to the two corners of the relevant side of \(T\). Otherwise all three corners are used. In either case its projection is at least the smallest \(\ell_i\) among the allowed corners. Clearing the denominator gives another linear row.

## Exact contradiction

To test the bound \(B\), impose \(m_t\le B m_u\) for all ordered pairs of distinct cells in the specified partition. The checker forms an integer linear combination of the constraints, using nonnegative weights on inequalities. If the resulting inequality has the form \(\sum c_i X_i\ge b\), every coordinate satisfies \(|X_i|\le1\). In each case the checker finds \(b-\sum|c_i|>0\). This contradicts the assumed ratio. The geometry and the row order are reconstructed from the cyclic face lists and the marked root. The finite arithmetic uses Python integers and rational numbers. Run \(\texttt{python -B -S verify_rooted_mass_ratios.py}\) in the extracted directory.
