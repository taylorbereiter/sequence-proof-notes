# Long blocks of halting Antihydra inputs

Start with $a=k$, $b=0$. At an even $a$, increase $b$ by two. At an odd $a$, halt if $b=0$, and otherwise reduce $b$ by one. After a nonhalting step put $a=\lfloor3a/2\rfloor$. Let $\mathcal H$ be the positive even inputs that eventually halt. Christopher Smolen's A398746 gives the finite-time residue count and conjectures that $\mathcal H$ has natural density $\sqrt5-2$ relative to the even integers. Sean A. Irvine records finite searches. That unbounded-time natural-density question remains open here. The corresponding registry pull request is a statement. [Original OEIS entry](https://oeis.org/A398746) · [Registry statement, PR 48037](https://github.com/lefttosolve2/open-math-agents/pull/48037)

**Theorem.** For any $m$ prescribed even offsets $v_1,\ldots,v_m$, there is an even residue class $t\bmod 2^K$, with
$$
 K\le(3^{m+1}-1)/2,
$$
such that every positive input $t+v_i$ halts within $K$ steps, for every translate in that class. In particular arbitrarily long blocks of consecutive even inputs all halt. Such blocks recur with bounded gaps, and $\mathcal H$ has upper Banach density one relative to the evens.

Write $f(a)=(3a-(a\bmod2))/2$, continuing this unconditioned map regardless of a halt. The first $k$ parities depend only on $a\bmod 2^k$, and
$$
 f^k(a+2^k u)=f^k(a)+3^k u.
$$
Indeed at each step the difference is multiplied by $3/2$ while it remains even. This also shows that the first $k$ parities are in bijection with the $2^k$ input residue classes, by lifting at each successive bit. These facts underlie the finite-time enumeration already recorded by Smolen.

Start with the class $t=0\bmod2$, of depth $k=1$. Assume the first several offsets are settled throughout the present class, and consider $t+v_i$. If it has not halted in its known $k$ steps, let $y=f^k(t+v_i)$ and let $b$ be its resulting counter. Then $0\le b\le2k$. Inputs congruent to $1\bmod2^{b+1}$ have their next $b+1$ parities odd, by comparison with $f(1)=1$. Refine the class by replacing $t$ with $t+2^ku$, where
$$
 u\equiv (1-y)(3^k)^{-1}\pmod{2^{b+1}} .
$$
The new input follows the same first $k$ steps and then halts on the last of $b+1$ odd steps. Earlier commitments persist. The new depth satisfies $k'\le3k+1$, proving the bound by induction. Taking $v_i=2i$ proves the block assertion. Any representative large enough makes all the inputs positive. [Constructive checker](check_antihydra_blocks.py)

## What a logarithmic cutoff detects

If $1<C<3/2$ is fixed, the number of even inputs $a\le X$ halting within $\lfloor C\log_2 X\rfloor$ steps is
$$
 \frac{\sqrt5-2}{2}X+O_C(X^{1-\eta_C})
$$
for some $\eta_C>0$. This cutoff is longer than the range of $\lfloor\log_2 X\rfloor$ parity bits that one can sample directly from a complete residue interval.

To see this, put $h=\lfloor\log_2X\rfloor$. A first halt at time $j$ requires exactly $(j-1)/3$ even bits. Thus at most $O(2^{\sigma j})$ words can first halt there, where $\sigma=H_2(1/3)<1$ and $H_2(s)=-s\log_2s-(1-s)\log_2(1-s)$. This follows from the binomial bound $\binom jm\le 2^{jH_2(m/j)}$. Each word supplies one residue class modulo $2^j$; its number of representatives up to $X$ differs from $X/2^j$ by at most one. Sum this error through $j=h$, including only words starting even. The fair-bit mass of all first halts at $j>h$ is $O(2^{-(1-\sigma)h})$. Thus the count through time $h$ equals its infinite fair-bit prediction times $X$, with error $O(X^\sigma)$.

For fair bits let $q$ be the probability that a walk with increments $+2,-1$, each of probability $1/2$, ever reaches $-1$ from zero. The first step gives $2q=1+q^3$, since starting from 2 requires three successive downward level crossings. To identify the smaller root, regard the walk as exploring a Galton–Watson tree with offspring 0 or 3. The finite-generation extinction probabilities iterate $z\mapsto (1+z^3)/2$ from zero, hence converge to its smallest fixed point $q=(\sqrt5-1)/2$. Conditional on starting even, the first step is $+2$ and the halt probability is $q^3=\sqrt5-2$.

If a new halt occurs after $h$ and by $\lfloor C\log_2 X\rfloor$, and its first $h$ bits contained $e$ even steps, its counter at time $h$ was $3e-h$. A further $3e-h+1$ steps are needed even if every one is odd. Consequently $e\le(C\log_2 X-1)/3$. Since $C/3<1/2$, the number of such length-$h$ words is $O_C(2^{(1-\eta)h})$ for some $\eta>0$, again by the binomial bound. Each word represents at most two inputs up to $X$. This proves the assertion. It also gives a power-saving one-sided lower estimate for the full halting set; finite residue data give no corresponding upper estimate for arbitrarily late first halts.

## Two kinds of typical translate

The same parity construction extends to the 2-adic integers because each finite parity word is determined by finitely many input bits. In $2\mathbb Z_2$, the set of halting inputs is open and dense: after any finite prefix either the input has halted or a suffix of odd bits forces a halt. The Baire category theorem therefore implies that for a residual set of even 2-adic translates $\theta$, every input $\theta+2n$, $n\ge1$, halts. In contrast, translation by 2 on $2\mathbb Z_2$ is ergodic for normalized Haar measure, as addition by 1 is transitive on every finite quotient of $\mathbb Z_2$. The pointwise ergodic theorem applied to the halting indicator says that for Haar-almost every $\theta$ the fraction that halt tends to $q^3$. Neither generic assertion specifies the ordinary translate $\theta=0$ in Smolen's question.
