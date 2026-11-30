# Primes in which every decimal digit occurs a prime number of times

Let $B(N)$ count the $N$-digit primes whose ten decimal digit frequencies are all prime. There are absolute constants $c,c'>0$ such that, for every sufficiently large $X$, at least $c'X$ integers $N\in[X,2X]$ satisfy
$$
 B(N)\ \ge\ c\,\frac{\pi(10^N)}{(\log N)^{10}}.                 \tag{1}
$$
In particular, these widths have positive lower natural density. The scale in (1) distinguishes even and odd widths. If $N$ is odd, at least one of the ten prime frequencies must be 2. Choosing its digit and its two positions gives $B(N)\le10\binom N2 9^{N-2}$, exponentially smaller than the right side of (1).

Gallardo previously recorded the smallest prime with this property, $100112233445566877989$, in *Prime Curios!* Our checker gives a certificate for its primality and minimality. A twenty-digit candidate would need two of each digit and would be divisible by three. At width 21 one digit occurs three times. Only an extra 1 can produce a smaller candidate with digit sum coprime to three, and 31 permutations remain to eliminate. [Earlier listing](https://t5k.org/curios/page.php/100112233445566877989.html) · [Arithmetic certificate](check_ten_digit_minimum.py)

## Primes with a prescribed histogram and exact width

Write $h=(h_0,\ldots,h_9)$ for a histogram of nonnegative integers summing to $N$, and put $S=\sum_{d=1}^9d h_d$. Fix $C>0$. Uniformly over histograms with $3\nmid S$ and $\max_d |h_d-N/10|\le C\sqrt N$, the number of $N$-digit primes with histogram $h$ is
$$
 \gg_C \pi(10^N) N^{-9/2}.                                      \tag{2}
$$

To see this, let $G_t$ count primes up to $10^t$ with the specified nine **nonzero** digit counts. For $t=N,N-1$, the local limit theorem of Martin, Mauduit and Rivat gives
$$
 G_t=c_0\,\pi(10^t;9,S)\,t^{-9/2}
       \big(\exp(-R(u_t)/2)+o_C(1)\big),\qquad
 (u_t)_d=(t/10-h_d)/\sqrt t ,
$$
where $c_0>0$ is fixed, $R$ is a fixed positive definite quadratic form, and $\pi(x;9,S)$ counts primes congruent to $S\bmod 9$. The vectors $u_t$ stay bounded and $u_N-u_{N-1}=O_C(N^{-1/2})$. The Gaussian factors therefore have ratio tending uniformly to 1. The prime number theorem in the six reduced residue classes modulo 9 gives $G_{N-1}/G_N=1/10+o_C(1)$. Their difference counts primes of exact width $N$, for which the zero count is forced to be $N-\sum_{d=1}^9 h_d$. This proves (2). The same subtraction is used by the authors in their proof for balanced primes. [Martin, Mauduit and Rivat, Theorem 2.3 and Section 7](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=6)

## How often ten prime counts give the same width

Fix a large integer $T$ and $H=\lfloor\sqrt T\rfloor$. For all but $o(T)$ integers $Y\in[T,2T-H]$, the interval $I=(Y,Y+H]$ contains $\gg H/\log T$ primes in each of the classes 1 and 2 modulo 3. Indeed, use Koukoulopoulos's Theorem 1.3 with $x=2T,\ h=H,\ Q=3$, and any fixed $0<\varepsilon<1/3$. Then $Q^2\le h/x^{1/15+\varepsilon}$ for large $T$. The theorem gives a lower bound for the logarithmically weighted count for both reduced residues apart from $O_A(T/(\log T)^A)$ integer starts, and the contributing primes have logarithm $O(\log T)$. [Koukoulopoulos, Theorem 1.3](https://arxiv.org/pdf/1405.6592#page=3)

For each such $Y$, choose the ten $h_d$ independently among primes in $I$, requiring $h_1\equiv2\bmod3$ and every other $h_d\equiv1\bmod3$. This gives
$$
 \gg H^{10}/(\log T)^{10}
$$
ordered histograms. They satisfy $S\equiv 45+1\equiv1\bmod3$, and their widths $N$ lie in $(10Y,10Y+10H]$. Each $h_d$ lies within $H$ of $N/10$.

We claim uniformly in $Y,N$ in these ranges that the number of choices having a specified sum $N$ is
$$
 \ll H^9/(\log H)^{10}.                                         \tag{3}
$$
Drop the residue requirements. Choose nine integers $x_1,\ldots,x_9\in I$, and sieve the ten forms $x_1,\ldots,x_9,N-\sum_i x_i$. Every choice counted in (3) avoids divisibility of these forms by every prime $20<p<z=H^{1/1000}$, since its ten values exceed $Y$. We may enlarge the sifted set by allowing the last form to fall outside $I$.

For each sieving prime $p$ the ten corresponding affine hyperplanes in $\mathbb F_p^9$ have density $1/p$ each and their pairwise intersections have density $1/p^2$. Their normals are the nine coordinate vectors and the vector of ones, any two of which are independent. Thus the union density $g(p)$ satisfies
$$
 0<10/p-45/p^2\le g(p)\le10/p<1.
$$
Put $P=\prod_{20<p<z}p$. The Chinese remainder theorem gives obstruction density $g(d)=\prod_{p\mid d}g(p)$ for simultaneous obstructions at every prime dividing $d\mid P$. In the integer box $I^9$ their number is $H^9g(d)+r_d$, with $|r_d|\ll H^8d$ for $d\le H$. Indeed each of at most $d^9$ residue vectors contributes $(H/d)^9+O((H/d)^8)$, since each coordinate class has $H/d+O(1)$ representatives.

Apply Selberg's upper-bound sieve at level $D=H^{1/8}$ to the box with unit weights. It permits arbitrary obstruction sets $E_p$, so one may simply enumerate the points of the box by integers. With $w(d)=\prod_{p\mid d}g(p)/(1-g(p))$ for $d\mid P$, the sieve bound is
$$
 \frac{H^9}{\displaystyle\sum_{\substack{d\mid P\\d\le\sqrt D}}w(d)}
 +\sum_{\substack{d\mid P\\d\le D}}3^{\omega(d)}|r_d|.
$$
Here $3^{\omega(d)}\le d^2$, so the remainder is $O(H^8D^4)$. [Tao, Selberg upper-bound sieve, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

The full sum of $w$ is $\prod_{p\mid P}(1-g(p))^{-1}\asymp(\log z)^{10}$ by Mertens's theorem and $g(p)=10/p+O(p^{-2})$. Under probability proportional to $w(d)$, each prime $p\mid P$ divides $d$ with probability $g(p)$. Consequently
$$
 \mathbb E\log d=\sum_{p\mid P}g(p)\log p
      \le (10+o(1))\log z <\tfrac12\log\sqrt D
$$
for large $H$. Markov's inequality leaves at least half the total weight at $d\le\sqrt D$, proving (3).

Let $U=H^9/(\log T)^{10}$. For each good $Y$ the $\asymp H$ possible widths together receive $\gg HU$ histograms, and (3) bounds each width's contribution by $O(U)$, since $\log H\asymp\log T$. Thus $\gg H$ of these widths receive at least $c_1 U$ histograms for some absolute $c_1>0$. For each width the histograms are disjoint, and (2) gives (1) because $H^9\asymp N^{9/2}$.

Choose good starts greedily at mutual distance at least $H$. At most $2H$ integer starts are discarded per choice, so $\gg T/H$ choices remain with disjoint width ranges. Together they yield $\gg T$ widths satisfying (1) in $[10T,20T]$. Taking $T=\lfloor X/10\rfloor$ and dropping at most ten widths below $X$ proves the stated bound for every sufficiently large real $X$.
