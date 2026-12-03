# The full five-diagonal search at seventeen edges

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

**1,645 additional assignments across 347 layouts are impossible** in the unrestricted 17-edge search. The updated census has **51,649 assignments on 504 layouts**. Every affected layout retains at least one assignment. The minimum remains between 17 and 278 edges. [Preceding pilot](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/five-diagonal-pilot.md)

Starting with ten certified four-diagonal surfaces, we enumerated the 61 distinct refinements by one more diagonal. Of these, 58 matched surviving assignments, covering 1,800 different marks in the 53,449-assignment input census. The pilot certified 155. This run tested every remaining family. Direct contradictions were found for 46 of the 58 surfaces. For unresolved families we also tried descriptions obtained by removing a diagonal that was absent from at least one matching physical layout, then recomputing the common genuine edges. Each successful test applies to all assignments matched by that certificate. Counting unions across all certificates gives 1,800 of the original 1,800 marks.

Each certificate uses only signed tetrahedral volumes, necessary uphill comparisons, supporting facets, and volume centroid identities that hold on the claimed physical layouts. The verifier reconstructs the faces, valid mergers and common genuine edges, checks the integer identities and tests 8,642 matrices in each of two pivot orders. An independent graph-isomorphism enumerator must recover the same excluded assignments and survivors. Unsuccessful searches certify no exclusion. [Geometric derivation and original verifier](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-203-and-528.md)

Extract the archive and run `python -I -B -S next_families.py` to reproduce the initial family selection and `python -I -B -S five_check.py` to check the arithmetic and the two graph enumerations. Both run with standard Python. The archive contains 70 certificates, the authenticated input packet, both output lists and the census totals. [Download the proof and census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-diagonal-census.zip)

The archive has 35,168,475 bytes and SHA-256 `f62c4ddf9af4234e0e87656da1197a2ec44663813b9a1528004154c980ba25a0`.
