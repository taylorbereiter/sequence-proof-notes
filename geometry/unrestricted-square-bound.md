# An upper bound below one eighth for squares spanned by planar points

Let $S(n)$ be the largest number of distinct nondegenerate squares with vertices in an arbitrary set of $n$ points in the Euclidean plane. All sizes and orientations are allowed. For every $n\ge1$,

$$
S(n)\ \le\ \frac{349n(n-1)+299n}{2800}.
$$

Consequently $\limsup_{n\to\infty} S(n)/n^2\le349/2800=0.124642857\ldots$. This lowers the upper coefficient $1/8$ of Kurz, Munn and van der Sanden by $1/2800$. The known disk construction gives the lower coefficient $(\pi-2)/(4\pi)=0.090845\ldots$. The value of the limiting maximum, its existence, and Munn's conjecture that disks supply exact optimizers for almost all cardinalities remain open here. [Disk construction and Proposition 4.33](https://oeis.org/A051602/a051602_2.pdf)

The argument counts squares according to their first split into two residue classes. Near equality in the elementary count would force two large sets of potential diagonal endpoints into a configuration with a small sumset. A theorem of Shao and Xu then puts most of each transformed set on a line. Completing the diagonals would require too many points on two perpendicular lines.

## Counting at one split

Kurz's Theorem 28 gives, for any $n$ planar points, $n$ Gaussian integer points spanning at least as many squares. Put $\rho=1+i$. Split a set in $\mathbb Z[i]$ into its two residue classes modulo $\rho$. Translate each child by its residue representative and divide by $\rho$ before splitting again. This is a plane similarity within each child. Each distinct pair first separates at some finite split because a nonzero Gaussian integer is divisible by only finitely many powers of $\rho$. Retain levels with an empty child when interpreting the classes modulo $\rho^2$. Stop splitting singletons. [Kurz, Theorem 28](https://arxiv.org/pdf/2112.12716)

Write $a,b$ for the child sizes and $U$ for the number of squares meeting both children. These squares alternate between the two classes around their boundary. Their side vectors are nonzero modulo $\rho$, and their diagonal vectors are divisible by $\rho$ exactly once, being the side vector multiplied by $1+i$ or $1-i$ up to sign. Thus each diagonal joins different grandchildren within one child. An unordered pair of opposite vertices determines a unique square. With grandchild sizes $a_0,a_1,b_0,b_1$ (allow empty classes), this gives

$$
U\le\min(a_0a_1,b_0b_1)\le \frac{\min(a^2,b^2)}4\le\frac{ab}{4}. \tag{1}
$$

Every square is counted at its first split and $\sum ab=\binom n2$, since the term counts pairs first separated there. In particular $S(n)\le n(n-1)/8$. We improve (1) at nodes of size at least 300.

## A contradiction from near equality

Take $\delta=1/350$ and suppose $U>(1-\delta)ab/4$ at a node with $a+b\ge300$, where $0<a\le b$. Define

$$
r=b/a,\quad s=|a_0-a_1|/a,\quad g=1-(1-\delta)r,\quad m=\min(a_0,a_1)=a(1-s)/2 .
$$

By (1), $1\le r<350/349$ and $0\le s^2<g\le1/350$. Select $m$ points in each grandchild of $a$, calling the two resulting sets $A,C$. Let $V$ be the other child, of size $b$. Each of the $U$ mixed squares corresponds to exactly one pair in the untrimmed product of the two grandchildren. Call such pairs good. The number of bad pairs in $A\times C$ is at most $a_0a_1-U<(g-s^2)a^2/4$. In particular their proportion is at most $e^2$, where

$$
e=\max\left\{\frac1{32},\ \frac{\sqrt{g-s^2}}{1-s}\right\}.
$$

For $p\in A$ and $q\in C$, write $x=(1+i)p/2$, $y=(1-i)q/2$. The other two corners of the square with diagonal $(p,q)$ are exactly $x+y$ and $i(y-x)$. Write $X,Y$ for the sets of these transformed inputs; for all good pairs both outputs lie in $V$.

**Constants for the inverse theorem.** Put $K=(3+\sqrt5)/2$. We have $m\ge64$, $b/m<2.13$, $e<0.06$, and

$$
b/m+11e<K. \tag{2}
$$

Indeed $a=(a+b)/(1+r)$, $m=a(1-s)/2$ and $s<1/\sqrt{350}$ give the first two bounds. Also $\sqrt{g}/(1-s)\le1/(\sqrt{350}-1)<0.06$. If $e=1/32$, (2) follows immediately. For the other branch, multiply (2) by $1-s$ and use Cauchy–Schwarz to bound the needed left side:

$$
2r+Ks+11\sqrt{g-s^2}
\ \le\ \frac{700}{349}+\sqrt{\frac{K^2+121}{350}}<K .
$$

For the last inequality one may use $2.618<K<2.619$, $\sqrt{121+2.619^2}<11.31$ and $\sqrt{350}>18.7$.

**Where the lines come from.** For two $m$-element subsets of the integers, Theorem 1.1 of Shao and Xu applies if $m\ge\max(3,2/e)$, a set of good pairs has density at least $1-e^2$, and its set of sums has size less than $(K-11e)m$. It gives two arithmetic progressions with a common nonzero step, each covering at least $(1-e)m$ points of its respective set. The length of each progression is at most the number of good sums minus $(1-5e)m$. [Shao and Xu, Theorem 1.1](https://arxiv.org/pdf/1711.11060)

To apply this integer result, double all points of $X,Y$ to clear denominators and use the map $L(u+iv)=u+Mv$ for a sufficiently large integer $M$. Choose it injective on the doubled input sets and their sumset. Also choose it nonzero on every nonzero vector of the form $kD-\ell D'$ where $D,D'$ are differences of the doubled input points and $k,\ell$ are integers of magnitude at most $2m$. Only finitely many choices of $M$ are forbidden. The doubled good sums lie in $2V$, so their projected sumset has size at most $b$. The size and threshold hypotheses follow from $m\ge64$, $e\ge1/32$ and (2).

Each of the two progressions furnished by the theorem has length less than $(2.13-1+5\cdot0.06)m<2m$. All within-progression differences are integer multiples, with multipliers of absolute value at most $2m$, of their common step. Fix two distinct retained points in the first input and let $D$ be their doubled difference, with projected multiplier $k\ne0$. For every doubled difference $D'$ within either retained input, let its multiplier be $\ell$. Then $L(kD'-\ell D)=0$ implies $kD'=\ell D$ by the choice of $M$. Accordingly the retained sets in the plane lie on two parallel affine lines, possibly the same one. Trim them to the same size $q\ge(1-e)m\ge0.94m$, and denote them by $X',Y'$.

**How many distinct completions are needed?** The good outputs $x+y$ now lie on one line, and $i(y-x)$ on a perpendicular line. To bound the number of distinct good sums, order the two inputs along a real linear functional injective on each. In the $q$ by $q$ array of pairs, use the first row and then the last column as a path of length $2q-1$. Delete that row and column, and repeat inside the remaining square. The first $k$ disjoint paths have total size $k(2q-k)$. Sums are strictly increasing along each path. At most $e^2m^2$ of all the pairs are bad, so some path gives at least $2q-k-e^2m^2/k$ distinct good sums. Reorder $-X'$ and $Y'$ and repeat to obtain the same lower bound for the number of distinct good differences.

Taking $k=\lceil m/10\rceil\le q$, each of the two lines contains at least

$$
2(0.94m)-(m/10+1)-10(0.06)^2m=1.744m-1
$$

points of $V$. The lines intersect in a single point. Their union therefore requires at least $3.488m-3>2.13m$ points of $V$, contradicting $|V|<2.13m$. This proves $U\le(349/350)ab/4$ for every node of size at least 300.

## The universal bound

The maximal subtrees of size below 300 have disjoint point sets with respective sizes $n_j$. The sum of $ab$ in these subtrees is $\sum_j\binom{n_j}{2}\le299n/2$. Apply (1) to them and the improved inequality to the rest of the tree. This gives

$$
S(n)\le \frac{349}{1400}\binom n2+\frac1{1400}\frac{299n}{2},
$$

as asserted. The proof uses no assumption about regularity or density of the input arrangement. The disk lower coefficient shows that the remaining asymptotic interval has width about $0.03380$. The accompanying program checks the numerical margins and tests the decomposition against exact square counts on finite configurations. [Exact finite checks](check_unrestricted_square_bound.py)
