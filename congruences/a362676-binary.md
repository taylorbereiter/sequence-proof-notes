# The exact power of two dividing A362676

For $n\ge1$, put

$$
F(n)=\sum_{k=0}^n4^{n-k}\binom nk\binom{n-1}k\binom{2k}k.
$$

Let $s_2(n)$ count the ones in the binary expansion of $n$ and let $v_2$ be normalized by $v_2(2)=1$. Then

$$
 \boxed{v_2(F(n))=3v_2(n)+s_2(n)+1.}
$$

Consequently $v_2(F(2n)-F(n))=3v_2(n)+s_2(n)+1$ for every $n\ge1$. Indeed the two terms have valuations differing by exactly three. For odd $m\ge1$ and $r\ge1$ this reads

$$
 v_2\bigl(F(m2^r)-F(m2^{r-1})\bigr)=3r+s_2(m)-2 .
$$

The uniform modulus is therefore $2^{3r-1}$, with equality of valuations at $m=1$ for every $r$. For example $F(4)-F(2)=3840-32=3808=2^5\cdot119$.

Bala's stated A362676 conjecture concerns primes $p\ge5$. Wentao Li's November 2026 proof covers all those primes and all levels, following the first two levels treated by rbajaj5. This note determines the valuation at the excluded prime $2$, both for the individual terms and for their adjacent differences. [Bala's original sequence](https://oeis.org/A362676) · [Li's proof overview and Lean declarations](https://github.com/VictorLiwentao/fc-palomar-proofs/blob/2329f9d4bebb30be1bb59e40476a89b44d6e034c/FCPalomar/OeisA363985/README.md) · [Earlier second-level proof](https://github.com/rbajaj5/a183068-supercongruence/pull/122)

## A normalized sum

Write $C_d=\binom{2d}{d}$ and, for $d\ge1$, put

$$
c_d=\frac{2^d(d-1)!}{d},\qquad
D_d(x)=\prod_{i=0}^{d-1}\bigl(2x-(2i+1)\bigr),\qquad
S_d(x)=c_d\frac{\binom{x-1}{d-1}^{3}}{D_d(x)}.
$$

At $x=0$ we use $\binom{-1}{d-1}=(-1)^{d-1}$. The denominator $D_d(x)$ is odd for all integer $x$. In the original sum put $d=n-k$. The $d=0$ term vanishes. For $1\le d\le n$,

$$
\frac{C_{n-d}}{C_n}=
\frac{2^{-d}n(n-1)\cdots(n-d+1)}{D_d(n)}.
$$

Substitution, using $\binom nd=(n/d)\binom{n-1}{d-1}$, gives

$$
  \frac{F(n)}{n^2C_n}=S(n),\qquad S(x)=\sum_{d\ge1} S_d(x).       \tag{1}
$$

This sum is finite at $x=n$. At $x=0$ it converges in $\mathbb Q_2$, since $v_2(c_d)=d+v_2((d-1)!)-v_2(d)$ tends to infinity.

## The value at zero

From $(2d-1)!!=(2d)!/(2^d d!)$ we have

$$
 S(0)=-\sum_{d\ge1}\frac{4^d}{d^2 C_d}=0
 \quad\text{in }\mathbb Q_2.                                    \tag{2}
$$

Here is a proof of the vanishing. Set $G(z)=\sum_{d\ge1}z^d/(d^2C_d)$. The formal inverse-binomial generating function satisfies

$$
  G\!\left(-\frac{(t-1)^2}{t}\right)=-\frac{(\log t)^2}{2}
  \qquad\text{in }\mathbb Q[[t-1]].                              \tag{3}
$$

To check it, let $\theta=z\,d/dz$. The coefficient ratio in $G$ gives $(4-z)\theta^2G-2\theta G=z$. With $z=-(t-1)^2/t$, the derivation $\theta$ becomes $t(t-1)/(t+1)\,d/dt$. Direct differentiation shows that $-(\log t)^2/2$ satisfies the transformed equation. Both sides have zero constant and linear terms in $t-1$. For uniqueness in that class, the transformed homogeneous operator on a series with lowest term $a(t-1)^j$, $j\ge2$, has lowest term $j(j-1)a(t-1)^j$.

We may evaluate (3) at $t=-1$ in $\mathbb Q_2$. Indeed in the expansion of $(-(t-1)^2/t)^d$ at $t=1$ all coefficients are integers, starting in degree $2d$. At $t-1=-2$, a term of degree $j\ge2d$ on the left of (3) has valuation at least $j-2v_2(d)-v_2(C_d)$, which tends to infinity with $j$ uniformly in $1\le d\le j/2$. Here $v_2(C_d)=s_2(d)\le 1+\log_2 d$ by the factorial valuation formula. Thus the series can be evaluated in either order. The $2$-adic logarithm converges on $1+2\mathbb Z_2$ and $\log(-1)=0$ since $2\log(-1)=\log(1)=0$. Substitution gives $G(4)=0$, proving (2).

## The first nonzero power of two

Fix $n\ge1$ and write $e=v_2(n)$. We show $S(n)-S(0)\equiv2n\pmod{2^{e+2}}$. First, $D_d(n)\equiv D_d(0)\pmod{2^{e+1}}$, and the same holds for their inverses in $\mathbb Z_2$. As $v_2(c_d)\ge1$ for every $d$, denominators can be replaced by $D_d(0)$ when taking the difference modulo $2^{e+2}$.

For $\ell\ge1$, Vandermonde's identity gives

$$
\binom{n-1}{\ell}-\binom{-1}{\ell}
 =\sum_{i=1}^\ell(-1)^{\ell-i}\binom ni.
$$

For $i\le n$, $\binom ni=(n/i)\binom{n-1}{i-1}$, and for $i>n$ it vanishes. The displayed difference, and therefore the difference of the corresponding cubes, has valuation at least $e-\lfloor\log_2\ell\rfloor$.

For $d\ge3$ one has $v_2(c_d)\ge2+\lfloor\log_2(d-1)\rfloor$. This is immediate by substitution at $d=3,\ldots,7$. For $d\ge8$ use $v_2(d)\le\lfloor\log_2d\rfloor$ and $d-2\lfloor\log_2d\rfloor\ge2$ (on each intervening dyadic interval its minimum is at the left endpoint). Applying the preceding bound at $\ell=d-1$ shows that each $S_d(n)-S_d(0)$ for $d\ge3$ vanishes modulo $2^{e+2}$.

The $d=1$ numerator is constant, so its difference also vanishes. For $d=2$, $c_2=2$, $D_2(0)=3$, and

$$
 S_2(n)-S_2(0)\equiv\frac{2}{3}\bigl((n-1)^3+1\bigr)
 =\frac{2n}{3}(n^2-3n+3)\equiv 2n\pmod{2^{e+2}} .
$$

The last step uses that $n^2-3n+3$ is odd. By the convergence already established, the termwise congruences can be summed. Equation (2) now gives $v_2(S(n))=e+1$. From (1) and $v_2(C_n)=s_2(n)$, the claimed formula follows.

The accompanying checks use both the original finite sum and the independent recurrence recorded by Kotesovec on the OEIS entry. [Exact-arithmetic verifier](check_a362676_binary.py)
