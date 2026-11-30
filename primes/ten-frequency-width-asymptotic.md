# How often all ten decimal digit frequencies of a prime are prime

Let $B_N$ count the primes with exactly $N$ decimal digits for which **the frequencies of all ten digits, including zero, are prime**. Put $Q_N=\pi(10^N)-\pi(10^{N-1})$. Across a set of relative natural density one among the even widths,

$$
B_N\sim K(N)\frac{Q_N}{(\log(N/10))^{10}}.
\tag{1}
$$

The width dependence is explicit. For a prime $\ell$ put $c_\ell(N)=\ell-1$ if $\ell\mid N$, and $c_\ell(N)=-1$ otherwise. Then

$$
\begin{aligned}
K(N)&=2{\bf1}_{2\mid N}\,\gamma_3(N)
\prod_{\ell\ge5,\ \ell\ {\rm prime}}
\left(1+\frac{c_\ell(N)}{(\ell-1)^{10}}\right),\\
\gamma_3(N)&=\begin{cases}513/512&3\mid N,\\999/1024&3\nmid N.\end{cases}
\end{aligned}
\tag{2}
$$

The average over even widths is $63/32$, and over all widths it is $63/64$. If $\mathcal P$ is the set of all primes with this ten-frequency property, then at **every** real threshold $y\to\infty$,

$$
\sum_{\substack{p>y\\ p\in\mathcal P}}\frac1p
\sim \frac{7}{64}(\log\log y)^{-9}.
\tag{3}
$$

For odd $N$ at least one of the ten counts must be 2, since ten odd integers have even sum. Thus $B_N\le10\binom N2 9^{N-2}$. The smallest example, $100112233445566877989$, was previously listed by Gallardo. An earlier note established a lower bound for a positive proportion of widths and gave a certificate for this minimum. [Gallardo's entry](https://t5k.org/curios/page.php/100112233445566877989.html) · [Earlier lower bound and certificate](https://github.com/taylorbereiter/sequence-proof-notes/blob/e7a4d9bf723c239fd54ebfec15f55a0c83bbbbcc/primes/ten-prime-digit-frequencies.md)

## Counting across each even decade

Write $a=10^{N-1}$, $b=10^N$, $\lambda_N=\log(N/10)$, and $B_N(x)=\#\{p\in\mathcal P:a<p\le x\}$ for $a\le x\le b$. The uniform assertion we prove is that for every $\eta>0$ and $A>0$, all but $O_{\eta,A}(T/(\log T)^A)$ even $N\in[T,2T]$ satisfy

$$
\sup_{a\le x\le b}
\left|\lambda_N^{10}B_N(x)-K(N)(\pi(x)-\pi(a))\right|
\le\eta\,\pi(b)
\tag{4}
$$

when $T$ is large in terms of $\eta,A$. The absolute error here also applies near the lower endpoint. At $x=b$, $Q_N\sim(9/10)\pi(b)$ and $K(N)$ is bounded above and away from zero on even widths. These facts give (1) by taking shrinking tolerances on successive groups of dyadic blocks, increasing the tolerance index only when the fraction of exceptional widths in all subsequent blocks is suitably small.

### The exact-width Gaussian

Let $h=(h_1,\ldots,h_9)$ record the nonzero counts. Write $S(h)=\sum_{d=1}^9d h_d$. For width $N$, the zero count is determined by $h_0=N-\sum_{d=1}^9h_d$. Let $M_z(h)$ count primes through $z$ having those nine nonzero counts, with no condition on the zeros. The number of exact-width primes with the full prescribed histogram through $x\in[a,b]$ is exactly $M_x(h)-M_a(h)$. This subtraction keeps the same nine input counts and the same desired zero-count test based on $N$. The left endpoint is composite for large $N$.

If $3\nmid S(h)$ and $\|h-N{\bf1}/10\|_\infty\le C\sqrt N$, the Martin–Mauduit–Rivat local limit theorem and the prime number theorem in the six reduced classes modulo 9 give a Gaussian $G_N(h)$, independent of $x$ in this decade, such that

$$
M_x(h)-M_a(h)
=(\pi(x)-\pi(a))\,G_N(h)
+O_{C,\varepsilon}(\pi(b)N^{-5+\varepsilon}).
\tag{5}
$$

In detail $G_N(h)=cN^{-9/2}\exp[-R((h-N{\bf1}/10)/\sqrt N)/2]$ with $c>0$ and $R$ positive definite. At either endpoint in the subtraction the theorem uses $u=\log_{10}z\in[N-1,N]$ in place of $N$. Its Gaussian differs relatively by $O_C(N^{-1/2})$, since the normalized vector changes by $O_C(N^{-1/2})$. The local theorem has uniform absolute error $O_\varepsilon(\pi(z)N^{-5+\varepsilon})$. If $3\mid S(h)$, the only possible prime is 3 and it is outside this decade. The product of the factor for the reduced classes and the fixed Gaussian normalization has been absorbed in $c$. [Martin, Mauduit and Rivat, Theorem 2.3 and their exact-width subtraction in §7](https://www.numdam.org/item/10.24033/bsmf.2781.pdf#page=6)

The sum of $G_N(h)$ over $3\nmid S(h)$ within $C\sqrt N$ of the mean is $1+O(e^{-c_1 C^2})+o_C(1)$ for $C\ge1$. Indeed one may normalize at $b$, where the total prime mass is one. The local theorem can be summed out to $C_0\sqrt{N\log N}$ with error $o(1)$. Beyond that radius the proportion of primes tends to zero by Hoeffding's inequality on uniform $N$-digit words, including leading zeros for this estimate, and $10^N/\pi(10^N)\ll N$. The Gaussian lattice sum between these cutoffs supplies the asserted tail.

### Counting the ten prime forms in a cell

In the central window the ten affine-linear forms in nine independent variables are

$$
h_1,\ldots,h_9,\qquad N-h_1-\cdots-h_9.
$$

Their linear parts are pairwise nonproportional. The system has Cauchy–Schwarz complexity at most one: for each chosen form, split its nine competitors into two nonempty proper subsets. Any nine of the ten linear parts are independent, so neither subset spans the chosen form.

Fix $C\ge1$, then $0<\delta<1$. Choose $w\ge3$, put $W=\prod_{\ell\le w}\ell$ over primes, $D=\lfloor\delta\sqrt T/W\rfloor$, and $m=\lfloor N/(10W)\rfloor$. Tile a central window by cells of side $WD$, with lower corners $a_d'=Wm+j_d WD$. For example take $-J\le j_d<J$ with $J=\lceil3(C+1)/\delta\rceil$. For all large $T$ their union contains the radius $C\sqrt N$ cube and lies in a cube of radius $O((C+1)\sqrt N)$.

Write positions in a cell uniquely as $h_d=a'_d+Wt_d+v_d$, with $1\le t_d\le D$ and $-W+1\le v_d\le0$. Let $\mathcal A(N,W)$ consist of the residue vectors satisfying

$$
3\nmid\sum d v_d,\quad (v_d,W)=1\ (1\le d\le9),\qquad
\left(N-\sum v_d,W\right)=1.
\tag{6}
$$

Inside this window all ten counts exceed $w$ for large $T$, so a nonunit frequency cannot be prime. For retained classes write the ten outputs in the form $W(n_i+\psi_i(t))+\rho_i$, $1\le\rho_i\le W$, with $\rho_i$ a unit. For $i=1,\ldots,9$ use $\psi_i(t)=t_i$. For the remaining form use $\psi_0(t)=9D+1-\sum t_d$, which maps the box into $[1,9D]$. Its start is

$$
n_0=\frac{N-\sum_d(a'_d+v_d)-\rho_0}{W}-9D-1.
$$

The interval norm for every input is taken on $[1,9D]$. Once $N\bmod 10W$, $j$, and $v$ are fixed, each $n_i$ equals $m$ plus a constant independent of $N$. In particular each start is positive, comparable to $T/W$, and is sampled with bounded multiplicity. The integer interval length $9D$ is of order $\sqrt T/W$. It meets the short-interval range $X^{1/3+\varepsilon}\le9D\le X^{1-\varepsilon}$ on the bounded set of dyadic ranges containing the starts, for fixed parameters and $\varepsilon=1/12$.

Here are the analytic inputs for the product count. MRSTT Theorem 1.3(i) gives $U^2$ distance $o_{w\to\infty}(1)$ from $1$ for the function
$(\varphi(W)/W)\Lambda(W(n_i+\cdot)+\rho_i)$ on this interval outside $O_{A,\varepsilon}(X/(\log X)^A)$ starting points. Integer lengths permit counting integer exceptions because the interval norm is constant when a real start varies between consecutive integers. Replacing $\Lambda$ by its prime-only part $\Lambda'$ costs $o(1)$ in $U^2$. There are $O(\log T)$ higher prime powers in the output interval of length $O(\sqrt T)$ at height comparable to $T$: for each possible exponent at least two there are $O(1)$ candidate bases, by the derivative bound for $x^{1/k}$. A function of size $O(\log T)$ on $E$ points of an interval of length $9D$ has normalized $U^2$ norm $O((E/D)^{1/4}\log T)$. [MRSTT, *Higher uniformity II*, Theorem 1.3(i)](https://arxiv.org/pdf/2411.05770#page=8)

For the relative generalized von Neumann theorem the translated $W$-tricked functions have a common sieve majorant on $[1,9D]$, uniformly for the unit residues and starts above. Specifically use the average of 1 and the ten translated squared truncated-divisor weights, with a fixed constant multiplier outside the average to majorize each input. Its linear-forms error tends to zero when $w$ is chosen large and then $T$ large. In the mixed linear-forms test for this average, the small-divisor congruence indicators can be replaced by their periodic densities with a boundary error independent of the translations. The local factors for primes $\ell\le w$ depend only on the coprimality of the residues. For $\ell>w$, past the finitely many relevant slope minors, the normalized factors are $1+O(\ell^{-2})$ uniformly in translations. This is the translated-majorant step after (10.9) of *Higher uniformity I*; a detailed localization with the same two parameter limits is in the previous digit-power proof. Lemma 8.4 of *Higher uniformity II* allows the intercept $9D+1=O(9D)$ in $\psi_0$. [Part I, proof of Theorem 1.7](https://arxiv.org/pdf/2204.03754#page=97) · [Part II, Lemma 8.4](https://arxiv.org/pdf/2411.05770#page=93) · [Mixed common majorant and its local factors](https://github.com/taylorbereiter/sequence-proof-notes/blob/e7a4d9bf723c239fd54ebfec15f55a0c83bbbbcc/primes/arbitrarily-many-prime-digit-powers.md)

Expanding the product as a product of $1+(F_i-1)$ for the ten normalized prime-only weights $F_i$, every nonconstant term is small by that lemma. Thus in each admissible residue class the normalized sum is $D^9(1+e)$, with $|e|\le\epsilon_{C,\delta}(w)+o_{T\to\infty;C,\delta,w}(1)$ and $\epsilon_{C,\delta}(w)\to0$. The fixed ratio $(9D)^9/D^9$ is harmless here. A union bound covers every one of the finitely many cells, residues and width residues, with exceptional width bound $O_{C,\delta,w,A}(T/(\log T)^A)$. Uniform relative errors on the admissible classes remain relative after summation. All ten output logarithms are $\log(N/10)+O_C(N^{-1/2})$ in this central window.

There are exactly $2(WD)^9/3$ baseline histograms with $3\nmid S(h)$ in each cell. The ratio of prime-qualified to baseline histogram counts in that cell, multiplied by $\lambda_N^{10}$, is therefore

$$
\frac32\left(\frac W{\varphi(W)}\right)^{10}
\mathbb P_{v\bmod W}\big(v\in\mathcal A(N,W)\big)\,(1+e'),
\tag{7}
$$

where $e'$ satisfies the same two-limit error bound. This finite factor is the product in (2) cut off at $w$, as computed below. Its partial products are uniformly bounded. The weight $G_N$ varies relatively by $1+O_C(\delta)$ inside a cell, so (7) remains valid for weighted counts with this additional error. The central sum of the additive errors in (5), even multiplied by $\lambda_N^{10}$, is $o_C(\pi(b))$.

For the prime-tested tail outside the window, bound the exact-width count up to $x$ by the count up to $b$ with those ten affine tests on the nine nonzero-digit counts, using intercept $N$ even for the discarded shorter numbers. The translated-histogram upper sieve applies to these primitive, pairwise nonproportional rows, uniformly in all intercepts. The resulting bound is $O(e^{-c_2 C^2}\pi(b)/(\log N)^{10})$. Together with the baseline Gaussian tail this allows the choices $C$ large, then $\delta$ small, then $w$ large, then $T$ large, for any requested tolerance in (4). The same upper sieve at $C=0$ gives the uniform all-width bound $B_N\ll\pi(b)/(\log N)^{10}$. [Upper sieve and Gaussian tail](https://github.com/taylorbereiter/sequence-proof-notes/blob/e7a4d9bf723c239fd54ebfec15f55a0c83bbbbcc/primes/upper-sieve-digit-powers.md)

## Computing the width-dependent product

For $\ell\ne3$ the number of admissible residues modulo $\ell$ is the number of ten ordered units with sum $N$. Additive-character orthogonality gives

$$
\frac{(\ell-1)^{10}+c_\ell(N)}{\ell}.
$$

Indeed the sum over units of a nontrivial additive character is $-1$, whose tenth power is 1. Dividing by $\ell^9$ and multiplying by $(1-1/\ell)^{-10}$ gives the factor in (2), including the parity factor at 2.

At 3 write the ten units as signs. The following numbers count the $2^{10}$ sign vectors by $N=\sum h_d\bmod3$ and $S=\sum d h_d\bmod3$:

| $N\backslash S$ | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 114 | 114 | 114 |
| 1 | 119 | 111 | 111 |
| 2 | 119 | 111 | 111 |

One can multiply $\prod_{d=0}^9(XY^d+X^{-1}Y^{-d})$ modulo $X^3-1,Y^3-1$ to obtain the table. Retaining the last two columns gives 228 or 222 allowed classes, each corresponding to one vector of nine independent residues. The multiplier at 3, including the outside $3/2$ in (7), is $(3/2)^{11}/3^9=9/2048$, giving the two stated values of $\gamma_3$. Absolute convergence, uniform in $N$, follows from $|c_\ell(N)|/(\ell-1)^{10}\le(\ell-1)^{-9}$. Each factor at $\ell\ge5$ is bounded below by $1-(\ell-1)^{-10}$, giving the positive uniform lower bound on even widths. The checker enumerates the signs, uses an independent recurrence at all primes through 61, and certifies numerical examples of (2) by a rational bound on the discarded Euler factors. [Arithmetic checker](check_ten_frequency_constants.py)

The width average has a bounded cumulative error:

$$
\sum_{N\le X}K(N)=\frac{63}{64}X+O(1).
\tag{8}
$$

To see this, $g(N)=2{\bf1}_{2\mid N}\gamma_3(N)$ has period 6 and mean $63/64$. For $\ell\ge5$ set $b_\ell=1-(\ell-1)^{-10}$, $a_\ell=\ell/((\ell-1)^{10}-1)$. Its local factor is $b_\ell(1+a_\ell{\bf1}_{\ell\mid N})$. Expanding the product gives coefficients $a_d=\prod_{\ell\mid d}a_\ell$ supported on squarefree $d$ coprime to 6, with $\sum a_d<\infty$ and $a_1=1$. For each such $d$, $g(dm)=g(m)$, and its partial sum through $X/d$ is $(63/64)X/d+O(1)$, uniformly in $d$. Summing the errors costs $O(1)$. In the leading term the product cancels because $b_\ell(1+a_\ell/\ell)=1$. This proves (8).

## Reciprocal sums

For a good even width, partial summation using (4) shows

$$
\sum_{\substack{a<p\le b\\p\in\mathcal P}}\frac1p
=\frac{K(N)}{\lambda_N^{10}}\sum_{a<p\le b}\frac1p
+O\left(\frac{\eta}{N\lambda_N^{10}}\right).
$$

In fact the uniform absolute prefix error in (4) costs at most $\eta\pi(b)/(a\lambda_N^{10})$, which is of the displayed order. The usual prime number theorem and partial summation give $\sum_{a<p\le b}1/p=(1+o(1))\log(N/(N-1))=(1+o(1))/N$. For an arbitrary even width, the all-width upper bound from the sieve bounds the entire reciprocal contribution by $O(1/(N(\log N)^{10}))$. For odd widths the elementary counting bound gives $O(N^2(9/10)^N)$.

Let $M=\lfloor\log_{10}y\rfloor$. The single incomplete starting decade contributes at most $O(1/(M(\log M)^{10}))$. With $\eta$ fixed the exceptional even widths have density zero in dyadic ranges, so summing their crude bounds over the ranges $T\le N\le2T$, $T$ doubling from $M$, costs $o_\eta((\log M)^{-9})$. The errors from the good widths total $O(\eta(\log M)^{-9})+o_\eta((\log M)^{-9})$. By (8) and partial summation the sum of $K(N)/(N(\log(N/10))^{10})$ beyond $M$ is asymptotic to $(63/64)(\log M)^{-9}/9$. Letting $\eta$ decrease to zero proves (3).

## Why the even-width qualification matters

Unrestricted representations of an integer as a sum of primes are classical. The ten frequencies here must lie close to their common mean for the Gaussian contribution to be large. Hua treats additive representations by primes; Matomäki, Maynard and Shao prove an all-target almost-equal three-prime theorem on the wider scale $n^{11/20+\varepsilon}$. Neither supplies a square-root-scale all-target estimate for these digit frequencies. [Hua, *Additive Theory of Prime Numbers*](https://doi.org/10.1090/mmono/013/13) · [Matomäki, Maynard and Shao](https://arxiv.org/abs/1610.02017)

Indeed, an all-even lower bound $B_N\gg Q_N/(\log N)^{10}$ would imply that every sufficiently large real $x$ has a prime within $O(\sqrt x)$. Choose fixed $C$ large enough that the upper-sieve tail outside $C\sqrt N$ accounts for less than half that lower bound. Then at least one qualifying central histogram exists for each large even $N$, and its prime frequency $h_1$ is within $C\sqrt N$ of $N/10$. Taking the even integer nearest to $10x$ gives the conclusion. Thus such an all-even lower bound would in particular prove $p_{n+1}-p_n=O(\sqrt{p_n})$, beyond the known all-interval estimates used here. [Runbo Li's short-interval bound with exponent $0.52$](https://runbolicarey.com/assets/downloads/The_number_of_primes_in_short_intervals_and_numerical_calculations_for_Harman_s_sieve.pdf)
