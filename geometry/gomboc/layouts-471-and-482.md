# Testing 17-edge layouts 471 and 482

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External review is pending.

Starting from 51,649 marked assignments, **815 are excluded across 188 layouts**. The new unrestricted census contains **50,834 assignments on 502 layouts**. Newly exhausted layout IDs: 471, 482. The minimum remains between 17 and 278 edges. [Preceding census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/five-diagonal-census.md)

Layout 471 had 36 surviving assignments and layout 482 had 41. Selecting common refinements with three additional face diagonals produced 29 tests covering up to 815 different assignments, counting overlaps once. Each verified certificate excludes every realization obeying its common supporting-plane, uphill-tree and uniform-centroid constraints, including ones with unequal angles and edges. The proof uses 29 certificates. The arithmetic checker replays 4,263 integer matrices in each of two pivot orders. A separate graph enumeration checks which assignments they cover. The current input ledger is authenticated before removing the matches. [Geometric derivation](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-203-and-528.md)

Extract the archive and run `python -I -B -S check.py`. Standard Python suffices. [Certificates, checker and complete updated census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-layouts-471-482.zip)

Archive SHA-256 is `9d386b4624d23f21dc3663ffd7b7d88e3e428852f157ad50f21906c4f9261418`.
