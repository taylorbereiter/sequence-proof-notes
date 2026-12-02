# Moving a corner and stretching the whole solid on three seventeen-edge layouts

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2, 2026. Computational preprint awaiting external mathematical review.

**Result.** On three seventeen-edge reference solids, vary the last cell-volume ratio \(t\) of the seven-tetrahedron chain and independently stretch the whole body by any positive factor along its physical \(z\) axis. Every resulting solid with the original layout has at least two strictly unstable corners or at least two strictly stable faces about its uniform volume centroid. On layout 13, **every pair of positive parameter values** is admissible and excluded. [Standalone exact proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain19-stretch.zip)

| Layout | Admissible last volume ratio | Admissible vertical stretch | Rectangles in the proof |
| --- | --- | --- | ---: |
| 0 | \(0<t<1/3\) | Any positive factor | 5 |
| 13 | \(0<t<\infty\) | Any positive factor | 3 |
| 2 | \(3731/6275<t<35321/25100\) | Any positive factor | 12 |

The starting coordinates, common chain labeling and definitions of the fixed coordinates are those of the earlier one-parameter study. Before the vertical stretch, nine corners are fixed and the remaining corner moves affinely with \(t\). The stretch changes the physical metric and preserves the incidences and volume ratios. A zero stretch collapses the solid. A finite endpoint in the \(t\)-column loses a required cell or strict face condition. The statement concerns full-dimensional bodies with genuine listed faces. Other geometric parameters of these layouts remain open. [One-parameter study](chain19-fibers.md) · [Coordinate construction](chain19-coordinates.md)

## Equilibrium signs in two variables

If the physical stretch is \(s>0\), computations in the original coordinates use \(M=\operatorname{diag}(1,1,\theta)\), where \(\theta=s^2\). The uniform centroid of an affine image is the image of the original uniform centroid. Thus it is enough to recompute the true centroid \(g(t)\) on the corner-motion family and use this metric.

For a vertex \(x_i\), strict instability is equivalent to \((g-x_i)^\mathsf T M(x_j-x_i)>0\) for every neighbor. One may also check every other vertex. For a supporting plane \(n\cdot x=b\), the foot in these coordinates is

\[
 y=g+\frac{b-n\cdot g}{n^\mathsf T A n}An,\qquad
 A=\operatorname{adj}(M)=\operatorname{diag}(\theta,\theta,1).
\]

The denominator is positive for every \(\theta>0\). The face is strictly stable precisely when \(y\) is strictly inside all its other boundaries. After clearing positive denominators, each required corner or face sign is polynomial in \(t\) and affine in \(\theta\).

Compactify by \(u=\theta/(1+\theta)\). After multiplication by \(1-u>0\), the primal and dual metric coefficients are respectively \((1-u,1-u,u)\) and \((u,u,1-u)\). Each sign is affine in \(u\). The last-ratio interval is rescaled to \(0<x<1\), with \(t=x/(1-x)\) on the unbounded interval for layout 13.

The first proof expands the signs in a tensor Bernstein basis on each rectangle. It certifies a pair of strict features on the interior, on each included dividing line, and at each included corner. It computes the true volume centroid by coning the physical boundary from a fixed vertex. It tests every other vertex for an unstable corner and every other support plane for a stable face.

The second proof reconstructs the motion using the cell coordinates and computes its centroid from the seven original tetrahedra. It rebuilds the corner signs using incident edges, and builds the face signs by testing the tilted foot against each polygon side. On each rectangle it reconstructs those polynomials at both stretch-coordinate endpoints and uses rational Sturm sequences to prove the required signs over the full \(t\)-interval. A polynomial that vanishes identically at the omitted limit \(u=0\) or \(u=1\) is allowed when the other endpoint is strictly positive. Affinity in \(u\) then supplies strict positivity throughout the strip. Every internal rectangle edge and corner is checked. The second proof verified 337 nonzero edge polynomials over open intervals.

After extraction, run the independent verifier with assertions enabled.

~~~console
python -B -S chain19_stretch_recheck.py gomboc-chain19-geometry.zip chain19_stretch_pilot.json
~~~

To regenerate the first proof, run:

~~~console
python -B -S chain19_stretch.py gomboc-chain19-geometry.zip 0 13 2 --budget 251 --depth 15 --out regenerated.json
~~~

This excludes three continuous two-parameter families. It leaves the minimum edge count unchanged.
