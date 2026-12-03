# Testing 17-edge layouts 493 and 603

Research directed by Taylor Bereiter. Mathematical development and internal verification by OpenAI Codex. December 4, 2026. External review is pending.

Starting from 50,834 marked assignments, **1,462 are excluded across 264 layouts**. The new unrestricted census contains **49,372 assignments on 500 layouts**. Newly exhausted layout IDs: 493, 603. The minimum remains between 17 and 278 edges. [Preceding census](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-471-and-482.md)

Among 15 pairs of the six layouts with the fewest surviving assignments, layouts 603 and 493 gave the highest initial coverage per proposed test. Their 57 tests covered 1,462 live assignments across 264 layouts before certificate discovery. Each verified certificate excludes every realization obeying its common supporting-plane, uphill-tree and uniform-centroid constraints, including ones with unequal angles and edges. The proof uses 57 certificates. The arithmetic checker replays 8,072 integer matrices in each of two pivot orders. A separate graph enumeration checks which assignments they cover. The current input ledger is authenticated before removing the matches. [Geometric derivation](https://github.com/taylorbereiter/sequence-proof-notes/blob/main/geometry/gomboc/layouts-203-and-528.md)

Extract the archive and run `python -I -B -S check.py`. Standard Python suffices. [Certificates, checker and complete updated census](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-layouts-493-603.zip)

Archive SHA-256 is `9608aae090415829a34872575166d015aaed64163ab9572b7d6c07709ebf16c5`.
