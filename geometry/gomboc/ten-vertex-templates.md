# Two triangulations cover every ten-vertex, seventeen-edge polyhedron

Research directed by Taylor Bereiter. Proof development and computation with OpenAI Codex. December 1, 2026. This finite combinatorial result awaits external mathematical review.

**The smallest number of triangular surface patterns sufficient to represent all 633 ten-vertex, seventeen-edge convex polyhedron types is exactly two**, when subdivision only draws diagonals on the original faces. Each input can keep all ten original vertices, all seventeen original edges and its entire physical shape. The seven extra lines divide its nine faces into sixteen triangles.

![A verified 17-edge boundary, before and after drawing its seven face diagonals](seventeen-edge-templates.png)

## Two suffice

Generate all triangular sphere maps on nine vertices by diagonal flips, using the classical connectivity theorem for the flip graph. There are 50. Delete edges whenever three-connectivity survives. At 20, 19, 18 and 17 edges the successive layers have 219, 558, 768 and 633 types. This includes every polyhedral map of the specified size, since one can first triangulate all faces and then undo the added edges. Every intermediate graph remains three-connected because it contains the original spanning three-connected graph. Taking planar duals gives the full ten-vertex, seventeen-edge layer. The checker regenerates the atlas and compares its canonical embeddings to the supplied list. [Earlier atlas and exact proof package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-17-edge-nine-vertex-347.zip)

For each of the 633 dual maps we give a permutation of the ten vertices for at least one of two fixed triangular surfaces. The checker matches triangles against the sides of each original polygon. Each step removes a triangle supported by three consecutive vertices of the polygon still to be tiled. At the end all sixteen triangles have been used exactly once. Drawing the resulting diagonals on each physical face gives the asserted subdivision on every realization, regardless of coordinates. Template 16 has witnesses on 465 maps, template 196 on 606, and 438 have witnesses for both. Their union contains all 633.

## One cannot suffice

Take maps 522 and 562 in the supplied dual ordering. Each has two triangular and seven quadrilateral faces. Every quadrilateral has two choices of diagonal, so there are exactly 128 choices per map. For each completed graph, record at each vertex its degree and the sorted degrees of its neighbors. Sort the ten resulting entries into one signature. Any graph isomorphism preserves the signature.

The first map gives 26 distinct signatures, the second gives 29, and the sets are disjoint. Consequently no triangular surface using the original vertices can serve both maps. Together with the explicit two-template cover, this proves minimality.

## Reproduction and scope

Download and extract [the standalone proof package](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-ten-vertex-two-templates.zip). Run the following command with Python 3.10 or later and assertions enabled. The checker uses only the standard library.

```sh
python -B -S check_two_templates.py maps17.json ten-vertex-two-templates.json
```

The `--find` option reruns a spanning-graph search and verifies its newly constructed correspondences. The default command checks the stored witnesses directly. The JSON stores the two templates as actual lists of triangles, independent of the identification numbers.

The result settles the template count. A geometric balance proof for these subdivided surfaces must allow neighboring triangles to lie on the same physical face and evaluate equilibria on the original solid about its volume centroid. Whether any seventeen-edge polyhedron realizes the prize conditions remains open.
