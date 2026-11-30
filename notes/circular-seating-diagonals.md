# How many circular seatings preserve all but a prescribed number of pairs?

Write $H(N,d)$ for the number of undirected Hamiltonian cycles on $N\ge3$ labeled vertices that omit exactly $d$ edges of a fixed cycle. Witold Tatkiewicz's triangle A326411 has entry $T(N,N-d)=H(N,d)$. For $d=4,5,6$, the polynomials printed in its OEIS entry evaluate $T(k+d,k)$ when their variable is $k$, the number of preserved pairs. This holds at every $k\ge1$. A complementary result below describes the transition when $d$ grows with $N$. [A326411](https://oeis.org/A326411) · [catalog statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a326411.lean)

The triangle is over a century old. In 1919 P. Poulet tabulated it, gave recurrences, and displayed the deficit-2 through deficit-5 diagonals. In his variable $N$, his fourth diagonal is $N(N-5)(25N^2-229N+534)/24$. His fifth is $N(208N^4-4700N^3+40340N^2-155680N+227712)/120$. Direct substitution $N=k+d$ gives the fourth and fifth OEIS polynomials. In 2026 the catalog refuted the literal formulas. Reviewer @matthewalbert-tech then identified the shift and checked all three intended formulas to 30. The argument here derives all three and the general statement by inclusion and exclusion. Poulet's recurrences already determine the sixth diagonal; Richard J. Mathar implemented the recurrences and Andrew Howroyd supplied another computation. [Poulet, original volume, pp. 117–121](https://archive.org/details/lintermediairede2619unse/page/120/mode/2up) · [literal refutation](https://github.com/lefttosolve2/open-math-agents/pull/67107) · [earlier correction and finite check](https://github.com/lefttosolve2/open-math-agents/issues/113490)

## An exact count

Let $M_j$ sum, over choices of $j$ edges to cut from the reference cycle, the number of cycles containing every uncut edge. Then $M_0=1$ and $M_N=(N-1)!/2$. For $1\le j<N$,
$$
 M_j=N(j-1)!\sum_{r=1}^j \frac{2^{r-1}}r
 {j-1\choose r-1}{N-j-1\choose r-1}.
\tag{1}
$$
There are $j$ path components after cutting, including singletons. Suppose $r$ components contain edges. The $j$ cuts and $N-j$ uncut edges each form $r$ runs in circular order. Mark the first cut of a run. Choosing its position and the $r$ positive lengths of each kind gives $N{j-1\choose r-1}{N-j-1\choose r-1}$ marked configurations. Each has $r$ possible marks. In a directed cyclic ordering of the $j$ paths, each nontrivial path can be oriented in two ways. Dividing by reversal yields $2^{r-1}(j-1)!$ undirected cycles containing the required edges. This also counts a single spanning path correctly.

Binomial inversion gives the required exact answer,
$$
 H(N,d)=\sum_{j=0}^d(-1)^{d-j}{N-j\choose d-j}M_j.
\tag{2}
$$
A cycle missing $s\le d$ original edges contributes
$\sum_{j=s}^d(-1)^{d-j}{N-j\choose d-j}{N-s\choose j-s}
={N-s\choose d-s}(1-1)^{d-s}$.
Only cycles with $s=d$ remain.

For $N>d$, (1) makes $M_j$ polynomial of degree at most $j$ in $N$. Thus $P_d(k)=H(k+d,d)$ is a polynomial in $k$ of degree at most $d$ on $k\ge1,\ k+d\ge3$. The following table gives its coefficients in descending order, after the displayed denominator has been cleared.

| $d$ | Denominator | Numerator coefficients |
|---:|---:|---|
| 2 | 2 | $1,1,-2$ |
| 3 | 3 | $2,3,-8,3$ |
| 4 | 24 | $25,46,-169,170,-72$ |
| 5 | 30 | $52,125,-415,1105,-897,390$ |
| 6 | 240 | $707,2037,-6195,33495,-44432,44868,-13680$ |

Each row can be verified by substituting $k=1,\ldots,d+1$ in (2). The degree bound makes these finitely many evaluations a proof. The accompanying checker also enumerates every undirected cycle independently through ten guests. [Exact verifier](check_seating_diagonals.py)

## The three sibling triangles

The symmetry group acts freely on circular words with distinct labels, so for $N\ge3$ the other OEIS diagonals with $k=N-d$ preserved pairs are

| Triangle | Count |
|---|---|
| [A326390](https://oeis.org/A326390), all words | $2N P_d(k)$ |
| [A326397](https://oeis.org/A326397), identified under reflection | $N P_d(k)$ |
| [A326404](https://oeis.org/A326404), identified under rotation | $2P_d(k)$ |

This supplies all their corrected diagonals through $d=6$. A326390's $d=2$ polynomial already uses $N$ correctly. Its $d=3$ expression uses $k$ and the leading coefficient is $4/3$. For A326397 the first formula labeled $d=3$ actually corresponds to $d=2$, with value $(k^3+3k^2-4)/2$. The undefined coefficient $10647/0$ in its $d=6$ expression becomes $10647/10$. A326404's five displayed polynomials all match after shifting the variable.

For all four arrays, a uniformly random seating keeps each given pair with probability $2/(N-1)$, giving mean $2N/(N-1)$. The denominator is the row sum. For A326411 specifically, dividing the weighted sum by $N!$, as printed, gives $1/(N-1)$. Earlier registry work covers the mean and literal inconsistencies. [A326390 refutation](https://github.com/lefttosolve2/open-math-agents/pull/14917) · [A326397 refutation](https://github.com/lefttosolve2/open-math-agents/pull/15150) · [A326404 mean](https://github.com/lefttosolve2/open-math-agents/pull/15223)

## When the number of cuts grows

Put $L_{N,d}={N\choose d}2^{d-1}(d-1)!$. For $N\to\infty,\ d\to\infty,\ d\le N$,
$$
 \frac{H(N,d)}{L_{N,d}}\ \longrightarrow\
 \begin{cases}
 e^{-(1+\lambda)/2},&d^2/N\longrightarrow\lambda<\infty,\\
 0,&d^2/N\longrightarrow\infty .
 \end{cases}
\tag{3}
$$
The factor $e^{-1/2}$ is familiar in the traveling salesman literature for reconnecting isolated cuts without restoring an original edge. At $d$ of order $\sqrt N$, adjacent cuts create single-vertex components, changing the answer by the factor $e^{-\lambda/2}$. Mak and Morton study isolated-cut reconnections in their analysis of the $k$-exchange neighborhood. Xu and collaborators study the distribution of common adjacencies for random orderings. [Mak and Morton](https://www.sciencedirect.com/science/article/pii/0166218X93E0115F) · [Xu et al.](https://doi.org/10.1093/bioinformatics/btn295)

Choose a uniform $j$-element subset of cut edges and let $Y_j$ count the circularly adjacent pairs of cuts, including the last–first pair. Each such pair isolates one vertex. Consequently
$$
 M_j={N\choose j}2^{j-1}(j-1)!\,E[2^{-Y_j}],\qquad 1\le j\le N .
$$
This identity includes $j=N$, where $Y_N=N$. Dividing (2) by $L_{N,d}$ and setting $i=d-j$ gives
$$
 \frac{H(N,d)}{L_{N,d}}=
 \frac{(-1)^d}{2^{d-1}(d-1)!}
 +\sum_{i=0}^{d-1}\frac{(-1)^i}{2^i i!}\frac{d}{d-i} E[2^{-Y_{d-i}}].
\tag{4}
$$

For fixed $i$, let $j=d-i$. If $d^2/N\to\lambda<\infty$, then $Y_j$ tends in distribution to $\operatorname{Poisson}(\lambda)$. Indeed, the $m$-th falling factorial moment sums over ordered choices of $m$ distinct adjacency constraints. A configuration of $r$ runs of these constraints requires $m+r$ cut edges, with probability $(j)_{m+r}/(N)_{m+r}$, where parentheses denote falling factorials. For fixed $m$ there are $O_m(N^r)$ configurations with $r$ runs. Those with $r<m$ contribute $O_m(N^{(r-m)/2})=o(1)$ in this regime. The $N^m(1+O_m(N^{-1}))$ configurations with $r=m$ contribute $\lambda^m+o(1)$. The Poisson law is determined by these moments. Hence $E[2^{-Y_j}]\to e^{-\lambda/2}$.

If $d^2/N\to\infty$, then $E[Y_j]=j(j-1)/(N-1)\to\infty$. Two constraints on disjoint pairs have nonpositive covariance in sampling without replacement. Each adjacency overlaps only two others, and joint occurrence requires three selected edges. Thus $\operatorname{Var}(Y_j)\le E[Y_j]+2N(j)_3/(N)_3$. Its ratio to $E[Y_j]^2$ tends to zero, so $E[2^{-Y_j}]\to0$.

Finally the factor $d/(d-i)$ is at most 2 for $i\le d/2$, and it is at most $d$ everywhere. The tail with $i>d/2$ vanishes by factorial decay. Passing to the limit in (4) and summing $\sum_i(-1)^i/(2^ii!)=e^{-1/2}$ proves (3).

For $N=d^2$ the checker gives normalized counts $0.349300,0.358924,0.363485$ at $d=16,32,64$, approaching $e^{-1}=0.367879\ldots$. For $N=4d^2$ it gives $0.517382,0.526476,0.530908$, with limit $e^{-5/8}=0.535261\ldots$.
