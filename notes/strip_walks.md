# Closed walks on the three-row square-lattice strip

Rows are numbered 0, 1 and 2. Longitudinal columns are the integers. Let $G_r(x)$ count oriented closed self-avoiding walks rooted at $(r,0)$ by half their length. The empty walk contributes one. A walk that reverses its only edge has length two and contributes zero, as prescribed by both sequences. Every other counted walk traces a simple polygon. The middle row gives A022444, and either outside row gives A022445.

## Encoding every polygon

Translate a polygon longitudinally so that its leftmost column is 0. Let $w$ be its rightmost column. A nonempty polygon has $w\ge1$. At each of the $w$ cuts between successive columns there are at most three crossing edges. Their number is even, since the polygon enters and leaves each side equally often, and positive by connectedness. Exactly two edges cross. Their row positions give three possible states

$$
A=\{0,1\},\qquad B=\{0,2\},\qquad C=\{1,2\}.
$$

The first and last columns join the two endpoints by the unique vertical segment. Giving each edge weight $z$, the endcap weights are $v=(z,z^2,z)^T$. Every cut supplies two longitudinal edges with weight $x=z^2$. For an intermediate column the matrix of transverse-edge weights is

$$
T=\begin{pmatrix}1&z&0\\z&1&z\\0&z&1\end{pmatrix}.
$$

For equal cut states both rows continue straight. For $A,B$ and $B,C$, the row common to both sides continues straight and one transverse edge joins the other two endpoints. For $A,C$, row 1 already has two longitudinal edges in this column, so the remaining endpoints 0 and 2 cannot be joined vertically. These cases exhaust the degree-two possibilities. Conversely every allowed state sequence consists of two nonintersecting paths across the strip, joined by the endcaps into exactly one polygon.

Thus $xv^T(I-xT)^{-1}v$ counts polygons up to longitudinal translation. Its contribution with $w$ cuts is $x^w v^TT^{w-1}v$.

## Recovering a fixed root

Mark each visited vertex on row $r$ by multiplying by $y$ once in its column, including a middle vertex strictly inside a length-two endcap. For each normalized polygon, each possible mark translates uniquely to $(r,0)$. The two traversal directions are distinct and account for all rooted walks. Write $v'_r,T'_r$ for the derivatives of the marked weights at $y=1$. Both directions of every off-diagonal allowed transfer visit every row, so their derivatives are $z$. On the diagonals the derivative is 1 exactly for states containing $r$. The endcap derivatives are

$$
v'_1=(z,z^2,z)^T,\quad v'_0=(z,z^2,0)^T.
$$

The diagonal derivatives are $(1,0,1)$ on row 1 and $(1,1,0)$ on row 0. Put $H=(I-xT)^{-1}v=(a,b,a)^T$. Differentiating the formal series and using symmetry of $T$ gives

$$
G_r(x)=1+2x\bigl(2(v'_r)^TH+xH^TT'_rH\bigr).
$$

Solving $(1-x)a-xzb=z$ and $(1-x)b-2xza=x$ with $z^2=x$ gives

$$
D=(1-x)^2-2x^3=(1-2x)(1+x^2),\qquad
a=\frac{z(1-x+x^2)}{D},\quad b=\frac{x(1+x)}{D}.
$$

For the middle row the expression is $1+2x[4za+2xb+x(2a^2+4zab)]$. For an outside row it is $1+2x[2za+2xb+x(a^2+b^2+4zab)]$. Expansion gives

$$
G_1(x)=\frac{1-4x+14x^2-24x^3+37x^4-36x^5+16x^6-12x^7}{(1+x^2)^2(1-2x)^2},
$$

$$
G_0(x)=\frac{1-4x+10x^2-14x^3+27x^4-18x^5+10x^6-6x^7}{(1+x^2)^2(1-2x)^2}.
$$

The matrix argument proves the identities for every $n$. The companion script separately verifies the numerator algebra and enumerates literal rooted walks, without the transfer encoding, through length 20. This is an independent reconstruction of the two catalogued formulas.

[A022444](https://oeis.org/A022444) · [A022445](https://oeis.org/A022445)
