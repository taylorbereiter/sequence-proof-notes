# Three freely moving tip families at 17 edges

Research directed by Taylor Bereiter. Mathematical development and exact computational checks by OpenAI Codex. December 3, 2026. This computational result awaits external mathematical review.

Fix nine corners from one of the reference polyhedra below. Allow the tenth corner to move anywhere in three dimensions that preserves the specified convex face layout. Then allow any invertible affine transformation of the entire solid. **No member of any of these three families has exactly one stable face and one unstable corner at its uniform volume centroid.** The nine fixed corners matter. Other placements of those nine corners in the same layout remain possible. [Proof and two exact replay methods](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-spatial-descendant-tip-families.zip)

| Reference layout | Moving corner | Assignments tested | After cubic tests | After degree-six tests |
|---|---:|---:|---:|---:|
| 286 | 5 | 134 | 33 | 0 |
| 313 | 0 | 183 | 13 | 0 |
| 318 | 0 | 130 | 11 | 0 |

An assignment specifies a rooted tree on corners and its complementary rooted tree on faces. The tree arrows point toward greater distance from the center in the physical or polar solid, respectively. We use every surviving assignment from the 74,526-assignment census, including its relabelings on the marked reference. All three tips have degree three and meet three triangular faces. Removing a tip leaves nine fixed corners with a triangular exposed base. The strict supporting halfspaces specify exactly where the tip can be restored. The checker takes a section of the homogenized cone of those positions and covers it by tetrahedra. It uses strict signs on any subdivision face containing a genuine tip position. [Census and atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-hexagon-width-joint-census.zip)

### The opposite ray of a tree vertex

Take a vertex on either rooted tree and three descendants. Suppose their four vectors, measured from the origin, have a common-sign barycentric relation with positive coefficients. Write the coefficient of the tree vertex as $w_0$ and the others as $w_1,w_2,w_3$. Then the ray opposite the tree vertex meets the descendant triangle at the multiple $k=w_0/(w_1+w_2+w_3)$. The subtree branch lengths give an upper bound on this multiple from the angular contraction along each uphill path. The checker tests whether $k$ exceeds the permitted bound, including the cases where the branch depths forbid any positive multiple. The barycentric coefficients survive every invertible linear change of coordinates. In the polar solid the corresponding change is the inverse transpose. Thus the same contradiction covers every affine image. [Two-branch bound and rational checks](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/double-width-at-seventeen.md)

### Polynomial certificate

The oriented volume and first moment of the tip tetrahedron give the moving body's exact uniform centroid. In four homogeneous tip parameters, the ten resulting common-scaled centered vertex vectors $X_i$ are quadratic. The nine outward face normals $N_f$ are linear. For a corner $a$ on face $f$, write $H_f=N_f\cdot X_a$. The polar vectors are $N_f/H_f$ up to one common positive scale, and every $H_f$ is positive at a genuine position.

For four physical vectors the signed three-by-three determinants omitting each vector give the four barycentric coefficients. They have degree six. For four polar vectors, clearing the positive product of the supports gives $H_i$ times the signed determinant of the other three normals, again of degree six. Coefficient signs in the barycentric coordinates of each covering tetrahedron prove the required signs throughout the cell. When a coefficient vanishes, the checker requires a positive monomial on every cell stratum that contains admissible positions. Strict inequalities defining the original pocket determine those strata.

The two implementations share the chart, rooted-tree bound and subdivision. One recovers each sextic coefficient using finite differences. The other multiplies the coordinate polynomials directly and expands the determinants. Each separately exhausts all 447 assignments, of which 57 required the additional degree-six test after the initial cubic pass. Source archive hashes, commands and the integer coordinate provenance appear in the downloadable proof.
