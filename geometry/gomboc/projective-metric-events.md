# A three-variable test for one unstable corner throughout a projective class

Research directed by Taylor Bereiter, with proof development and exact computation by OpenAI Codex. December 2026. Computational preprint awaiting external mathematical review.

Fix any one of the eight-parameter projective shapes of a remaining seventeen-edge layout. **The existence of an affine metric giving exactly one strictly unstable corner is constant on each connected sign region of explicit polynomials in the three chart parameters, of degree at most 42.** This accounts simultaneously for all three perspective parameters and all five stretch and shear parameters. The other eight shape coordinates remain free across the whole layout. The test concerns unstable corners. A positive answer still requires a stable-face test to qualify for the prize. [Eight-coordinate atlas](projective-corner-frame.md) · [Earlier one-variable theorem](all-affine-degree-seven.md)

## Centered vectors in a changing chart

Let the fixed corner coordinates be $y_i$ and put $z_i=(1,y_i)$. Write $A=(a_0,a_1,a_2,a_3)$ and $l_i=A\cdot z_i$. A genuine chart uses $l_i>0$ at all ten vertices. For a bounded representative with vertex at zero we can set $a_0=1$. After an affine change of metric the chart coordinates can be taken as the last three components of $z_i/l_i$. A triangulation of the reference has positive tetrahedron determinants $v_B$, equal to six times the cell volumes. Set

$$
D=\prod_{i=1}^{10} l_i,\qquad
N=\sum_B v_B\prod_{i\notin B}l_i,\qquad J=N/D.
$$

The four-dimensional vector $g=-\nabla_A\log J/4$ is the affine lift of the transformed uniform centroid to $A\cdot z=1$. Differentiating each term $v_B/\prod_{i\in B}l_i$ gives the sum of its four transformed vertices times its transformed mass, apart from the common volume scale. Consequently, if

$$
C_i=4N(D/l_i)z_i-(N\nabla D-D\nabla N),\qquad
E_{ij}=l_i z_j-l_j z_i ,
$$

then $C_i/(4ND)=z_i/l_i-g$ and $E_{ij}/(l_i l_j)=z_j/l_j-z_i/l_i$. Both vectors lie in $\ker A$. The formulas account for the uniform volume distribution after the projective change. For example, simply applying that change to the old centroid could give incorrect corner comparisons. [Projective volume and centroid identities](projective-slack-genericity.md)

Delete coordinate zero and write $u\odot v$ for the six coefficients of $u^TMv$ in a symmetric three-by-three metric $M$. Each true directed edge $i\to j$ gives the row $C_i\odot E_{ij}$ after deletion. All discarded multipliers are positive on a genuine chart. Take any six distinct directed edges and form their six-row determinant. The raw homogeneous degree is $6(15+1)=96$, unless it vanishes identically.

## Removing factors that never change a physical sign

First, deleting coordinate $h$ gives a determinant $W_h$. Any two deletions whose coordinates of $A$ are nonzero define bases on the same space $\ker A$. The determinant of their change of three-dimensional coordinates is, up to sign, $a_h/a_j$ in the direction from deletion $j$ to $h$. On the space of symmetric products the determinant is its fourth power, as can be checked on diagonal matrices and extended to all invertible matrices. Hence $a_j^4W_h=a_h^4W_j$ identically. Since distinct coordinate variables are relatively prime, there is a single polynomial $W$ of degree 92 with $W_h=a_h^4W$.

Next, in each $C_i$ the term $-(N\nabla D-D\nabla N)$ is common. Rows made with that one common vector and arbitrary second vectors span at most three dimensions. Expanding a six-row determinant therefore uses the other term at least three times in every nonzero summand. It follows that $N^3$ divides the result. No $l_k$ divides $N$. Indeed one may evaluate on a supporting affine form exposing vertex $k$ alone. All other slacks are strictly positive, and a tetrahedral term containing $k$ survives in $N$. In particular $N$ is coprime to $D$. The same factor $N^3$ divides $W$ by using two different coordinate deletions.

For any vertex $k$, let $m_k$ be the number of the six arrows meeting it as head or tail. Modulo $l_k$, the vectors $C_i$ are multiples of $z_k$, with common factor $N(D/l_k)$ and coefficient $3$ at $k$ and $-1$ elsewhere. Each $E_{ij}$ on an arrow meeting $k$ is also a multiple of $z_k$ there. Work in a deletion chart whose $a_h$ is relatively prime to $l_k$, and choose a constant basis making the nonzero projected $z_k$ longitudinal. Both transverse entries of every $C_i$ are divisible by $l_k$. The same holds for $E_{ij}$ on an incident arrow.

In the six symmetric columns there is one longitudinal square, two longitudinal-transverse columns and three transverse-transverse columns. The last three columns each supply a factor $l_k$ in every row. After removing those three factors, an incident row still carries a factor $l_k$ in every column except the longitudinal square. Only one row can claim that column in a determinant term. Thus $l_k^{3+\max(0,m_k-1)}$ divides $W$. These ten linear forms are pairwise nonproportional, so all divisors can be removed together.

If the six arrows meet $s$ different vertices, then $\sum_k\max(0,m_k-1)=12-s$. After division by $N^3D^3\prod_k l_k^{\max(0,m_k-1)}$, the resulting homogeneous polynomial has degree at most

$$92-18-30-(12-s)=32+s\le42.$$

Setting $a_0=1$ gives the required three-variable polynomials. All removed factors have positive sign there.

## From signed determinants to equilibrium

For a positive metric, a weak uphill edge strictly increases squared radius between its distinct endpoints. Thus precisely one strictly unstable corner exists if and only if some rooted spanning tree has all its oriented comparisons weakly uphill. For ten-corner homogeneous solids, the projected-outline theorem excludes a nonzero singular positive semidefinite metric satisfying a full rooted tree. The trace-one feasible set of any feasible tree with a positive definite metric is consequently bounded and consists entirely of positive definite matrices. An extreme point has five independent active edge rows. All 34 edge rows together span dimension six because the incident directions span at every vertex. These arguments also cover weak comparisons at isolated parameter values. [Metric and projection theorem](affine-peak-orbits.md) · [Earlier six-row argument](all-affine-degree-seven.md) · [Vertex inequalities in the homogeneous setting](https://arxiv.org/abs/2401.17906)

Fix one feasible point of a connected region where all six-row signs are constant. Select its five independent active rows and one edge row completing the rank. The five-row cofactor metric never vanishes on the region because the completing determinant stays nonzero. All tree inequalities on it keep their signs. Choose the cofactor sign making the original metric positive definite. It cannot leave the positive definite cone on that connected region, since the first boundary would be a nonzero singular positive semidefinite solution of the same tree. Thus feasibility is constant. The converse follows by starting at any point with a feasible metric.

For rational fixed shape data this gives a finite exact decision procedure. Partition the positive chart domain into connected sign cells of the listed polynomials, including lower-dimensional cells if testing exactly one strictly unstable corner at all charts. At an algebraic sample in each cell, test the signed cofactor metrics. There are at most $\binom{34}{6}=1,344,904$ initial six-row choices before removing repetitions or impossible rooted assignments. The bound is a description of the decision problem. A complete three-dimensional sign decomposition of a surviving class has not been computed here.

## A degree-42 example

Take layout 0 of the frozen atlas, translate its integer coordinates by $(1,2,4)$ and use $A=(1,t,2t,3t)$. The physical path $0,7,1,3,2,6,4,5,9,8$ is rooted at its last corner. Select the first, second, third, fifth, seventh and ninth arrows, so all ten vertices occur. For the fan from vertex 0, after the divisions above the coefficient of $t^{42}$ modulo the prime $1,000,003$ is **672401** in the checker's column order. Finite differences give this coefficient from 43 values, and the checker compares 102 samples and all four deletion choices. In particular the uniform degree bound is attained for the displayed determinant representation. Whether degree 42 is required by a change in *positive metric feasibility* is open.

Run `python -B -S check_projective_metric_events.py gomboc-chain-chart-atlas.zip` with both Python files in the same directory. [Event checker](check_projective_metric_events.py) · [Geometry routines](check_projective_corner_frame.py) · [Frozen source atlas](https://github.com/taylorbereiter/sequence-proof-notes/releases/download/v2026.12.01.2/gomboc-chain-chart-atlas.zip)
