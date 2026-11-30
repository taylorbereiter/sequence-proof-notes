# Exact square counts and partial shells of centered lattice disks

Let $u\in\mathbb C$ satisfy $(1+i)u\in\mathbb Z[i]$, so quarter-turns about $u$ preserve the square lattice. Write $D_R=\{p\in\mathbb Z[i]:|p-u|\le R\}$ and $n=|D_R|$. A square here is nondegenerate and may have any orientation. Then

$$ S(D_R)=\frac{n(n-1)}4-\sum_{p\in D_R}|p-u|^2. \tag{1}$$

If a boundary shell is only partly retained, a consecutive arc of the prescribed size always attains the maximum among all choices on that shell. Every such arc can be obtained by perturbing the center and radius and is therefore a full lattice disk at that cardinality. The assertions hold for the two center classes $u=0,(1+i)/2$ up to lattice translations. Neither statement compares the result to configurations with arbitrary changes at other radii.

## An exact boundary degree

Let $p$ be a lattice point of the outer circle of positive radius $R$, and let $B$ be its number of incident squares in $D_R$. Form the two caps of the disk cut off by the chords $p p_\pm$, where $p_\pm=u\pm i(p-u)$, on the side away from $u$. For clarity work in coordinates with $u=0,p=(R,0)$, rotating the lattice as well. Write a candidate opposite vertex as $q=(x,y)$. The other two corners have squared norms $(R^2+x^2+y^2\pm2Ry)/2$. For $y\ge0$ the farther corner, chosen continuously up to $y=0$, is

$$c=((R+x+y)/2,(R-x+y)/2).$$

It lies on the upper cap side $c_x+c_y\ge R$. The inverse map $q=p+(1+i)(c-p)$ takes the full grid of $c$ bijectively to the parity class $q\equiv p\pmod{1+i}$ in the original coordinates. One tests the disk by $|c|\le R$, since the other adjacent corner is no farther, and $x^2+y^2\le R^2$ follows from $|c|\le R$. The analogous map handles $y\le0$ with the lower cap. Let $h$ be the lattice length of either chord (one less than its number of sites); their direction vectors differ by a quarter-turn. The two lists have $h+1$ common opposite vertices on the radial line, detected by either chord. The two caps themselves share just the site $p$. Excluding $q=p$ gives $B=C-h-1$ where $C$ counts sites in the union of the two caps.

The half-disk on the side of $p$ has $(n+g+1)/2$ lattice sites by central symmetry, where $g$ is the lattice length of the diameter $p_-p_+$. Its complement to the caps is the closed lattice triangle $p p_- p_+$ with its two sloping edges removed. The triangle has area $R^2$ and boundary lattice length $g+2h$. Pick's formula shows that the remaining portion contains $R^2+g/2-h$ sites, since the two removed edges together have $2h+1$. Hence

$$ B=(n-1)/2-R^2. \tag{2}$$

## Duplicate incidences on a shell

Let the shell have $t=4m$ sites in circular order. A pair at angular separation strictly between zero and a quarter-turn lies in exactly one square in the disk, with these sites adjacent. A pair strictly between a quarter-turn and a half-turn lies in none. To verify this, rescale the two sites to $1,e^{i\phi}$. In the two adjacent completions the squared distances of the remaining two sites from the center are respectively $3-2(\cos\phi+\sin\phi)$ and $3-2(\cos\phi-\sin\phi)$, equal within each completion. The opposite completion fits only for antipodal distinct sites, as is seen from the far-corner formula above. At angular separation $\pi/2$ or $\pi$, the only fitting square is the inscribed orbit square. Every square containing three shell sites is inscribed, since three distinct vertices fix the circumcircle.

The acute pairs therefore give $t(m-1)$ two-shell-vertex squares, and there are $t/4$ squares using four shell vertices. Summing the $t$ degrees in (2) counts the former one extra time and the latter three extra times. The number of squares added at the shell is exactly

$$tB-t(m-1)-3t/4=\frac{n(n-1)-(n-t)(n-t-1)}4-tR^2.$$

Telescoping proves (1), including the possible center singleton.

## A consecutive arc maximizes the partial-shell count

Let $X$ be the $k$ omitted shell sites. All such choices subtract the same $kB$ from the full-disk count, subject to a rebate for repeatedly counted destroyed squares. Acute shell pairs entirely in $X$ give one unit of rebate each. On each of the $m$ inscribed rotation orbits, let $d_j$ be its number of omitted sites. Its square gives rebate $(d_j-1)_+$. The total rebate is the acute pair count plus $k-\#\{j:d_j>0\}$.

Between each pair of distinct orbits the graph of acute pairs is a cycle of length eight alternating between the orbits: the eight sites appear alternately on the circle, each lying at angular distance less than $\pi/2$ from its two nearest sites of the other orbit. For orbit counts $d,e$ the number of induced edges is at most

$$d+e-q(d,e),\qquad q(d,e)=|d-e|+{\bf1}_{\{d=e\in\{1,2,3\}\}}.$$

Indeed it is at most $2\min(d,e)$ by degree two; an equality of counts strictly between zero and four requires an additional loss of one because a nonempty proper induced subgraph of the eight-cycle is a union of paths. For $k$ consecutive omitted sites the bound is reached for every pair simultaneously. Such a block contains $a$ or $a+1$ sites from each orbit where $a=\lfloor k/m\rfloor$, and the sites selected in any pair of orbits form a consecutive segment of their alternating eight-cycle, possibly empty or the full cycle. The segment has $d+e-1$ edges in the nontrivial proper case, as required.

It remains to optimize the orbit counts. For fixed sum $k$ the pair bound asks us to minimize

$$\sum_{i<j}q(d_i,d_j)+\#\{j:d_j>0\}.$$

For any $e\in\{0,1,2,3,4\}$ the function $d\mapsto q(d,e)$ is convex on these five integers (when $0<e<4$ it is $\max(1,|d-e|)$). Moving counts $a,b$ with $b-a\ge2$ to $a+1,b-1$ cannot increase the terms paired with other orbits. In the pair being balanced the cost drops by at least one. This absorbs the possible unit increase in the number of nonempty orbits. Repetition gives the balanced multiset of the consecutive block, proving its optimality. A tiny displacement of the center along a direction selecting that consecutive arc, with a radius adjustment between the selected and unselected squared distances, realizes the choice as a full disk: fix two angular cutpoints in the gaps separating the two runs, use their chord as a linear threshold of the finite shell, and use a tiny displacement with that normal. The finitely many interior and nearest exterior sites keep their previous status.

## Gauss circle form

Write $E(r)=|D_r|-\pi r^2$ and $c=(\pi-2)/(4\pi)$. Partial summation of the moment in (1) gives the exact identity

$$S(D_R)-cn^2+n/4=E(R)^2/(2\pi)+\int_0^R 2rE(r)\,dr.$$

Indeed the moment is $R^2 n-\int_0^R2r|D_r|\,dr$. The weighted error is a standard first Riesz mean of the circle discrepancy. The Fourier transform of $(R^2-|x|^2)_+$ at a nonzero frequency $v$ is $R^2 J_2(2\pi R|v|)/(\pi |v|^2)$ by radial integration. Summing the translates using Poisson is justified by the absolute convergence of the Fourier coefficients, which are $O(R^{3/2}|v|^{-5/2})$ for $R\ge1$. The standard $E(R)=O(R^{2/3})$ estimate thus implies $S(D_R)=cn^2-n/4+O(R^{3/2})$. The earlier lens argument establishes the leading term in the literature, and the first Riesz mean for the origin-centered disk is classical. [Kurz–Munn–van der Sanden, Theorem 5.3](https://oeis.org/A051602/a051602_2.pdf) · [Jayakar–Strichartz, Lemma 1 and Theorem 2](https://arxiv.org/pdf/1206.1613) · [Uniform disk discrepancy proof](swap-stability-near-disks.md)

## A positive-density lower bound on the remainder of the planar maximum

Use the integer-centered shell just large enough to contain at least $n$ sites, with radius $R$ and full cardinality $N$. Delete $k=N-n$ consecutive sites on the outer shell. The result $A_n$ is a full disk after a small perturbation. The shell size is $O(R^{2/3})$ by bounding the discrepancy both at the radius and just below it. Write $r=\sqrt{n/\pi}$. Then $|R-r|=O(r^{-1/3})$. The correction $S-(cN^2-N/4)$ changes in absolute value by $O(k(|E(R)|+1)+k^2)=O(R^{4/3})$ upon deletion, by (2) and the pair rebate bound. The formula uses the new cardinality $n$ in the quadratic after deletion.

With the origin as center, $J_2(x)=\sqrt{2/(\pi x)}\cos(x-5\pi/4)+O(x^{-3/2})$ in the Poisson series gives the uniformly convergent function

$$ P(s)=\pi^{-2}\sum_{v\in\mathbb Z^2\setminus\{0\}} |v|^{-5/2}\cos(2\pi|v|s-5\pi/4). $$

The integrated circle error is $R^{3/2}P(R)+O(R^{1/2})$. The squared discrepancy contributes $O(R^{4/3})$. Also $|P(s+\delta)-P(s)|=O(|\delta|^{1/2})$ for $|\delta|\le1$: sum $|v|^{-5/2}\min(2,2\pi|v\delta|)$ inside and outside $|v|=1/|\delta|$, using $O(j)$ lattice points at radii between $j$ and $j+1$. We can therefore replace $R$ by $r$ to obtain

$$ S(A_n)=cn^2-n/4+r^{3/2}P(r)+O(r^{4/3}). \tag{3}$$

For every fixed $\lambda\ne0$, the average of $\exp(i\lambda\sqrt{n/\pi})$ over $1\le n\le X$ tends to zero: the sum differs from the corresponding integral by $O_\lambda(\sqrt X+1)$ by integrating the absolute derivative on unit intervals, and the integral is $O_\lambda(\sqrt X+1)$ after substituting $y=\sqrt{x}$. Approximate the absolutely convergent series for $P$ by finite sums, grouping equal radii. It follows that the sampled values $Y_n=P(\sqrt{n/\pi})$ have mean tending to zero and mean square tending to a positive number. Indeed distinct positive frequencies are orthogonal in the limiting sampled mean; the four vectors of length one give a nonzero coefficient. Put $M=\sup |P|$. Since $|Y_n|\ge Y_n^2/M$ and the signed mean tends to zero, both the positive and negative parts have positive limiting inferior mean. Their uniform bound then gives constants $b,\delta>0$ such that each of $\{n:Y_n>b\}$ and $\{n:Y_n<-b\}$ has lower asymptotic density at least $\delta$.

By (3), the unrestricted maximum $S(n)\ge S(A_n)$ satisfies $S(n)\ge cn^2-n/4+\eta n^{3/4}$ on a set of positive lower density, for some absolute $\eta>0$. In particular an error $o(n^{3/4})$ in a uniform two-term expansion for $S(n)$ is impossible. The negative tail belongs to the chosen construction and gives no upper bound on $S(n)$. Direct integer enumeration checks (1), (2), and the optimality of consecutive arcs against every shell subset on the included small cases. [Exact square enumeration](check_radial_square_identity.py)
