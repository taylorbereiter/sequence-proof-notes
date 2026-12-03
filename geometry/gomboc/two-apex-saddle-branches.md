# A 276-edge merger and two different 277-edge continuations

Research directed by Taylor Bereiter. Mathematical development, construction and exact internal verification by OpenAI Codex, December 2026. The coordinates descend from Tancredi Schettini Gherardini's construction. The proof archive includes its source attribution and MIT license. External mathematical review is pending.

**Result.** A specified 277-edge uniform polyhedron can be changed into a 276-edge example and then split in either of two ways to obtain two new 277-edge examples. Each of the three repaired endpoints has two stable resting faces, one saddle and one unstable corner at its own uniform center of mass. The original has those counts as well. The three 277-edge graphs are pairwise nonisomorphic. The smallest qualifying example verified by this project still has 278 edges. [Original two-apex example](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-apex-277-control.zip)

### An individual face and its neighbors

On the original shape, the extra rest lies on triangle 122. Together with triangles 121 and 123 it forms a cap with three boundary edges. A deformation of the corner positions around the saddle decreased the angular clearance of the foot inside triangle 122 by approximately 36%. Yet the guarantee that *some* face in the cap remains a strict rest became more than twice as large.

| Fixed uniform shape | Triangle 122 angular clearance, approximately | Guaranteed displacement retaining two stable faces, rounded down |
|---|---:|---:|
| Original | 0.001181707753 | 2.560129% of radius |
| Deformation targeting triangle 122 | 0.000758289041 | 5.775885% of radius |
| Deformation targeting the cap boundary | 0.001193574887 | 2.237452% of radius |

Here the radius is the farthest-vertex distance from that solid's uniform centroid. The last column applies to every interior reference center within the stated distance of the centroid, in any direction. These are sufficient distances. The best possible distances may be larger.

For a consistently oriented edge from \(x\) to \(y\), put \(e=y-x\), let \(n\) be the outward face normal, and let \(g\) denote the reference center. The foot lies strictly inside this edge when \(w=(e\times n)\cdot(x-g)>0\). Its distance from the plane where this test changes sign is \(w/|e\times n|\). The angular clearance in the table is the minimum of \(w/(|n|\,|(x-g)\times e|)\) over triangle 122's edges.

The checker bounds the signed distance for all 23 edges of the separate resting face 0 and all three outer edges of the cap. In the cap, choose the face with the nearest supporting plane to the tested center. Its foot also satisfies every *internal* edge strictly. Indeed, if this plane has distance \(d>0\) and an adjacent cap plane has distance \(d'\ge d\), the projection of that foot on the neighbor's unit normal is \(d\cos\theta<d'\) in centered coordinates. The faces are genuinely distinct, so \(\theta\ne0\). This proves there are at least two strict rests throughout each stated ball.

### Merger and alternative openings

Starting at the cap-boundary deformation, projecting tip 82 onto the plane of face 119 merges its neighbor triangle into a decagon, giving an eleven-sided face and 276 edges. The direct projection has eight rests, ten saddles and four unstable corners. A compensating movement of other corners recovers two rests, one saddle and one unstable corner. Its uniform centroid is within \(10^{-14}\) times the original radius of the original centroid.

Vertices 102 and 145 flank tip 82 on the new eleven-sided face. In one branch move vertex 102 slightly inward, separating a triangle from that face. In the other branch do the same at vertex 145. The checker reconstructs each first movement by multiplying that vertex's coordinates by \(1-2^{-31}\) and checks that every stated plane supports the resulting hull. Each corrected endpoint retains the new faces and has 277 edges. These are exact results for the recorded solids and openings. Continuous preservation of the equilibrium counts between the recorded solids is unresolved.

The original graph has 102 degree-three corners, while each alternative has 101. Of the edges joining a degree-three corner to a degree-13 corner, the vertex-102 alternative has three and the vertex-145 alternative has four. These counts distinguish all three abstract graphs.

Extract the archive and run `python -B replay.py` with Python 3.10 or later, NumPy and SciPy. Each of the seven rational solids is verified by two exact equilibrium checks. [Rational solids, proof and replay](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-apex-saddle-branches.zip)
