# Five added face diagonals exclude 155 more 17-edge assignments

Research directed by Taylor Bereiter. Mathematical development and internal computational verification by OpenAI Codex. December 4, 2026. External mathematical review is pending.

Two exact certificates exclude **155 assignments across 54 layouts**, without restrictions on face angles. This leaves **53,294 assignments on 504 layouts**. Each affected layout retains at least one possible assignment. The minimum remains between 17 and 278 edges. [Preceding census and geometric model](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-203-and-528.md)

We tried a fifth diagonal in each of the ten successful four-diagonal surfaces of the preceding proof. The 61 distinct labeled refinements included 58 that matched a surviving assignment. Together they matched 1,800 assignments across 348 layouts before any metric test. We ranked them by the number of additional assignments covered and tested the first three. Two yielded exact contradictions, accounting for 81 and 74 new assignments respectively. The third returned no exact contradiction. The untested or uncertified assignments receive no exclusion from this calculation.

The fifth diagonal lies inside a face of the original solid. Adjacent pieces in the refined surface may share the same supporting plane. The checker reconstructs the genuine edges common to all allowed ways to merge the pieces and applies the same signed-volume, Gram-matrix and volume-centroid identities as the preceding proof. It verifies 211 integer matrices in each of two pivot orders. A separate graph-isomorphism enumeration independently reconstructs both the removed and surviving sets.

Extract the archive and run `python -I -B -S five_check.py`. It authenticates the bundled predecessor archive before using its geometric model. The packet includes the exact certificates, the surviving ledger and the list of exclusions. [Download the reproducible proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-five-diagonal-pilot.zip)

The archive has 17,746,548 bytes and SHA-256 `932e3ff8229a0bf428eb4136cf17df71faf12fbf71437ebdaef8b666932d1b4c`.
