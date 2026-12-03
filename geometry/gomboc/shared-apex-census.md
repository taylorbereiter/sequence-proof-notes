# Exact census after the shared-layout and highest-corner exclusions

Research directed by Taylor Bereiter. Mathematical development and exact computation by OpenAI Codex, December 3, 2026. These are internally checked research results awaiting external mathematical review.

**60,005 marked possibilities on 510 layouts remain at 17 edges.** The previous census contained 61,390 on 512. These counts describe combinatorially specified arrangements. An arrangement records the layout, a rooted tree of ascending physical edges, and the resting face. Geometry and equilibrium conditions may rule out more.

| Set of new exclusions | Distinct marks removed | Layouts still present after this step |
|---|---:|---:|
| Signed-volume proofs shared across layouts | 1,027 | 512 |
| Shared proofs targeting layouts 217 and 393 | 349 | 510 |
| A restriction on the highest corner in a seven-step face tree | 9 | 510 |

The three sets are disjoint. Their union removes 1,385 assignments on 311 layouts. Every assignment on layouts 217 and 393 is excluded. Of the 633 original layouts, 123 have now been ruled out entirely. There are 39,105 distinct remaining combinations of layout, ascending tree and unstable corner before assigning a resting face. The sorted surviving four-tuples have SHA-256 `8072b555b1f7905147cea6126ea3a02a0aa35937b7b4ad0f2e0705710c415916`. [Starting census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-sixteen-layout-sample.zip)

The proof with the broadest scope excludes one particular rooted ascent pattern across 291 distinct layouts. On the starting ledger this single proof accounts for 344 marks on 142 layouts. The 67 proof certificates aimed at 217 and 393 each apply across three to six layouts. Thus an exact computation can transfer between shapes even when their physical graphs differ. The total union above reconciles overlaps within every packet and across the three releases. [Shared signed volumes](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-layout-signed-volumes.zip) · [Layouts 217 and 393](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-shared-layouts-217-393.zip) · [Seven-step highest-corner proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-seven-arm-apex-return.zip)

Extract the census archive and run `python -I -B -S replay.py` to reconstruct the union. To compare the inputs byte for byte with the three proof archives, place those archives together and add `--archives DIRECTORY`. Reproduce the individual geometric and matrix certificates using the checker in each source archive. The minimum edge count remains between 17 and 278. [Merged census and checker](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-shared-apex-census.zip)
