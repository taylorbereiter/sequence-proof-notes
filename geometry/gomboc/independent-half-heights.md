# Independent height changes in solids with a common outline

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. External mathematical review is pending.

Sixteen explicit solids with a reflection plane were tested. One may stretch the upper and lower halves of each solid by any two positive factors, independently. **None of the resulting homogeneous convex solids has exactly one nondegenerate stable and one nondegenerate unstable equilibrium with all equilibria nondegenerate.** The same conclusion holds when joining two different roofs over each of three matching polygonal outlines, with 15, 16 and 17 sides. The joined solids have 70, 71 and 76 edges respectively. The result concerns these specific profiles. Changing heights at individual vertices alters the profile.

The 48-edge specimen shows why both counts matter. Multiplying the upper heights by $1/8$ and the lower depths by $1/16$ leaves two stable faces, one saddle and one unstable corner. Multiplying them by 3,500 and 3,465 respectively gives one stable face, one saddle and two unstable corners. The figures refer to the original coordinates in the archive.

## Geometry of the two parameters

Place the common outline in $z=0$. Let $k>0$ multiply heights on the upper side and $rk>0$ multiply depths on the lower side. It suffices to consider $0<r\le1$ in both orders of the two profiles, since reflection exchanges their roles. The upper surface is the graph of a nonnegative concave piecewise affine function on the convex outline. The lower surface is the negative of another such function. Their intersection describes a convex solid at every permitted height. In the supplied examples the true face incidences are preserved during scaling. Upper and lower edges retain their incidences on their respective graphs. The only edges that cross the plane in the relative interior of a vertical side are the vertical edges at outline corners. Their endpoints and incidences persist.

At $k=1$, let the upper half have volume $M$, projected centroid $a$ and centroid height $d>0$. For the reflected lower half before rescaling, let the corresponding quantities be $N,b,e$. The full solid has centroid

$$
C_{xy}=\frac{Ma+rNb}{M+rN},\qquad C_z=\frac{Md-r^2Ne}{M+rN}.
$$

The verifier computes the two half-centroids by coning boundary triangles to the origin. It independently recomputes the exact centroid of each joined solid at unit scale and checks agreement. Applying the final vertical factor $k$ also multiplies the centroid height by $k$.

## Exact certificate

Write $t=k^2$. For a vertex, take the dot product of its centered position with the vector from each adjacent vertex to it. All these products must be positive for a strict unstable equilibrium. For a face, project the centroid orthogonally onto its supporting plane and test that the result lies strictly inside every adjacent side of the face. These tests characterize a strict stable equilibrium. For either feature, clearing positive denominators gives one inequality $A(r)t+B(r)>0$ per neighbor.

For example, the normal of a lower face with original normal $(n_x,n_y,n_z)$ is proportional to $(r n_x,r n_y,n_z/k)$ after scaling. Its offset scales by $r$. Upper faces use the corresponding formula with that normal multiplier set to one. Substituting the centroid above gives degree at most four in $r$ in each polynomial. For a specimen whose upper and lower profiles coincide, cancellation lowers the degree to three. If either $A$ or $B$ vanishes identically, the other polynomial determines the sign for all $t>0$. Common powers of $r$ can also be removed.

On a dyadic interval of relative heights, express $A$ and $B$ in the Bernstein basis. If every nonzero coefficient pair $(a_i,b_i)$ satisfies $a_i t+b_i>0$, then $A(r)t+B(r)>0$ throughout the interval interior, since all Bernstein weights are positive there. A zero pair contributes nothing. An identically zero inequality cannot certify a strict contact. Intersecting these linear conditions for all neighbors gives an open interval of $t$ where a particular face or vertex is guaranteed to be a strict equilibrium. Sweeping all rational interval endpoints verifies that every open gap already has at least two strict stable faces or at least two strict unstable vertices. Where necessary, the checker bisects the relative-height interval and repeats. All sign decisions use integers or exact fractions.

It suffices to cover the resulting open cells. For any qualifying nondegenerate configuration, its strict equilibria persist under sufficiently small changes in both positive heights. Every other feature has a strictly failed supporting or incidence condition that persists as well. Thus a qualifying nondegenerate example on a subdivision boundary would also appear in a neighboring open cell. The replay also compares twelve rationally rescaled joins against the independent three-dimensional support checker and verifies both 48-edge examples above.

[All input shapes, proof and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-independent-half-heights.zip) · [The two 15-sided roofs](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-15-sided-mirror-roof-pair.zip)
