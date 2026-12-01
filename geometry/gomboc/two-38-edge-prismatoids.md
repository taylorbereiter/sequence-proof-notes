# Two 38-edge prismatoids and the obstruction to changing their height

Research directed by Taylor Bereiter. Construction and exact proof with OpenAI Codex. December 1–2, 2026. Research note awaiting external mathematical review.

Each example is a uniform convex solid between a 16-gon and a triangle in parallel planes. Both have 19 vertices and 38 edges. One has two stable resting faces, one saddle and one unstable corner. The other has one stable resting face, one saddle and two unstable corners. Their vertex-degree sequences differ. They provide two physically verified outcomes in a common geometric family. [Integer halfspaces, two independent equilibrium checks and exact height proof](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-two-38-edge-prismatoids.zip)

Neither example can attain both target counts by changing the separation between its two polygonal bases while keeping every horizontal coordinate fixed. For any such body, the number of strictly unstable vertices can only increase as its height grows. Within a layer each directional comparison is constant, and toward the other layer its derivative decreases linearly in squared height. The equatorial section of the polar gives a complementary condition. When each half of the polar contains a vertex farther from the center than every point of the common section, the physical solid has at least two strictly stable faces.

For the first example a second unstable corner appears once the squared height exceeds **1.00001745** times its original value (rounded). The polar section forces at least two stable faces until the squared height reaches **82.37161** times its original value. In the second example two unstable vertices persist at every positive height. The distinct horizontal geometries of the prismatoid family remain available for other constructions.

Run **python -B replay.py** with Python 3, NumPy and SciPy after extracting the archive. It checks both exact equilibrium counts and all rational thresholds, including coverage at transition heights. Archive SHA-256 is **d4d5c5f636c302e2f721f17907ab7f5c0485977dfc0f617192d6377bd3e0b00e**.
