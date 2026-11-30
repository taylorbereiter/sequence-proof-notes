# Quadratic stability around the best full lattice disk

For $n$ points $A$ in the plane let $S(A)$ be their number of squares, and let $D_{\rm full}(n)$ be the greatest number of squares in a full $n$-point disk of the unit square lattice. Write $k=k(A)$ for the least number of changes taking $A$ to such a disk, where a change deletes one point and inserts one point. The reference disk for $k$ can have any center and need not attain $D_{\rm full}(n)$. The points of $A$ need not belong to the lattice. All statements hold in any fixed similar copy of the square lattice after scaling.

**Theorem.** There are absolute $c_*>0$, $C<\infty$, $\eta>0$ and $n_0$ such that for $n\ge n_0$ and $k\le\eta n$,

$$
S(A)\le D_{\rm full}(n)-c_*k^2+C n^{2/3}.                 \tag{1}
$$

Consequently any configuration beating or matching the best full disk either requires more than $\eta n$ changes to reach any full disk, or requires at most $O(n^{1/3})$ changes. In particular every path of nondecreasing single-point exchanges starting at a best full disk stays within $O(n^{1/3})$ changes of a full disk, assuming $n$ sufficiently large. A path of strictly improving exchanges can be continued to a locally stable configuration because its square count is an integer bounded in terms of $n$. The local stability theorem then confines every changed site of that endpoint to a strip of radial width $O(n^{-1/6})$. This yields such a locally stable configuration for every sufficiently large $n$. These assertions concern stability relative to disks; the density of sizes with a globally optimal full disk remains unknown. [Scores, lattice estimates and local stability](swap-stability-near-disks.md)

## An expansion using pairs of edited sites

Use the virtual scores $F_D(p)$ and the two-point incidences $c_D(p,t)$ defined in the linked note. In particular any two distinct specified points are in at most three common squares. Fix a closest $n$-point disk $D$ of center $u$ and radius $R$, and put $d_0=(\pi-2)R^2/2$. Its count gives $R\asymp\sqrt n$. Let $X=D\setminus A$, $Y=A\setminus D$, each of size $k$, and let $s$ be the number of additions off the lattice. For $p\in X$ set $L(p)=R-|p-u|$; for $p\in Y$ on the lattice set $L(p)=\min(|p-u|-R,R)$. The monotone score estimate in the linked note shows that the virtual score of each deletion is at least $d_0+cR L(p)-O(R^{2/3})$, and that of each lattice addition is at most $d_0-cR L(p)+O(R^{2/3})$. An off-lattice addition has zero virtual score relative to $D$.

An elementary bound for the total square gain is

$$
S(A)-S(D)\ \le\ \sum_{p\in Y}F_D(p)-\sum_{p\in X}F_D(p)
             +6\binom{k}{2}.
\tag{2}
$$

The sum over deletions can count a lost square several times. Its excess is at most the number of its pairs of deleted corners, giving $3\binom{k}{2}$ over all squares. Single fresh corners create at most the sum of their virtual scores. Squares with at least two additions account for the remaining bound. Thus

$$
S(A)-S(D)\ \le\ -s d_0-cR\sum_{p\in(X\cup Y)\cap\mathbb Z^2} L(p)
                  +O(kR^{2/3}+k^2).
\tag{3}
$$

For the main argument, suppose there is a sequence with $k=o(n)$, $k/n^{1/3}\to\infty$ and $S(A)\ge D_{\rm full}(n)-o(k^2)$. All bounds below refer to this sequence, taking subsequences when necessary. Equation (3) implies $s=O(k^2/R^2)=o(k)$ and $\sum L(p)=O(k^2/R)$. Delete the off-lattice additions for now: they account for at most $3\binom{s}{2}=o(k^2)$ squares, since any square with one off-lattice corner requires another. Put $d=k/R$; then $R^{-1/3}=o(d)$ and $d=o(R)$.

Place every lattice edit in coordinates $\theta=\arg(p-u)$ and $z=(|p-u|-R)/d$. Assign any angle if $p=u$. Give each addition and deletion mass $1/k$ in separate positive measures $\nu_n^+$ and $\nu_n^-$. From the depth bound, for any fixed $T>0$ at most $O(k/T)$ edits have $|z|>T$, once $Td\le R$. Thus these measures are tight, and their weak limits $\nu^+,\nu^-$ have total mass one each. On every bounded strip, the normalized lattice count itself converges to $d\theta\,dz$ by the weighted disk discrepancy in the linked note. It follows that

$$
d\nu^+=a(\theta,z)\,d\theta\,dz,\qquad d\nu^-=b(\theta,z)\,d\theta\,dz,
$$

where $0\le a,b\le1$, with $a=0$ for $z<0$ and $b=0$ for $z>0$. Put $g(\theta)=\int(a-b)\,dz$, the density of the signed angular marginal. Its mean is zero.

The linear term of the square expansion, now omitting off-lattice corners, obeys

$$
\limsup \frac{\sum_{p\in Y\cap\mathbb Z^2}F_D(p)-\sum_{p\in X}F_D(p)}{k^2}
\ \le\ -2\int |z|(a+b)\,d\theta\,dz .
\tag{4}
$$

To see this, subtract the base value $d_0$ from all scores, and discard the resulting nonpositive constant $-s d_0$. For bounded $|z|\le T$ the score change divided by $k$ is $-2z+o(1)$ uniformly, by the first variation of the three-disk lens. All remaining signed score changes are bounded above by $O(R^{2/3})$ per site, by monotonicity and the lattice discrepancy. Let $T\to\infty$. The depth bound on fixed strips and monotone convergence also imply finiteness of the first absolute moment of the limiting measures.

## The limiting quadratic form

Write $\sigma_p=1$ for an added lattice site and $-1$ for a deletion. In the expansion of the four vertex membership indicators the quadratic term is

$$
\frac12\sum_{p\ne t}\sigma_p\sigma_t c_D(p,t).
$$

After division by $k^2$, this tends to

$$
\frac12\iint H(\theta-\phi)g(\theta)g(\phi)\,d\theta\,d\phi,
\qquad H(\alpha)={\bf1}_{\{|\alpha|_{\mathbb T}<\pi/2\}} .
\tag{5}
$$

In detail, restrict both sites to $|z|\le T$. Off angular neighborhoods of $j\pi/2$ for their separation, their codegree equals $H$ for all large $n$. Indeed two distinct sites on the limiting unit circle are adjacent corners of one inward square precisely at acute angular separation; they can be opposite corners with the others inside the circle only when antipodal. The linear coordinate formulas in the preceding note make these statements uniform away from transition angles. On a fixed strip the two limiting angular marginals have bounded densities, so the pairs in angular neighborhoods of width tending to zero have limiting mass zero. The diagonal, counted at most once per edit, is negligible. This gives convergence on each fixed strip by weak convergence of product measures. For pairs with a site outside the strip the absolute contribution is $O(k^2/T)$ using the codegree bound three. Letting $T$ grow gives (5).

After division by $k^2$ all terms of order three and four tend to zero. Their total absolute value is bounded by a constant times the number of squares with at least three edited sites. Those with a far edit and at least one other edit contribute $O(k^2/T)$. When all edits are in a fixed strip the three edited vertices must, in the limit at scale $R$, either coalesce or be three vertices of a square inscribed in the unit circle. Any pair among them has angular separation approaching a multiple of $\pi/2$, uniformly by compactness. Such pairs carry $o(k^2)$ mass, and each pair is in at most three squares. The argument uses only finitely many squares in the expansion, on the finite union of its old and new vertices.

## The only zero-cost deformation is translation

Since $D_{\rm full}(n)\ge S(D)$, our assumption gives $\liminf (S(A)-S(D))/k^2\ge0$. Equations (4) and (5) imply

$$
0\ \le\ -2\int |z|(a+b)\,d\theta\,dz+\tfrac12\langle g,H*g\rangle. \tag{6}
$$

For each $\theta$ put $u_+(\theta)=\int a(\theta,z)\,dz$ and $u_-(\theta)=\int b(\theta,z)\,dz$. Among densities bounded by one on a half-line and having integral $u$, the least first moment is $u^2/2$, attained only by filling the interval adjacent to zero. This follows by moving mass from beyond $u$ into gaps below $u$, or by integrating the product of $(z-u)$ with the difference of the two densities. Thus

$$
2\int |z|(a+b)\,d\theta\,dz\ \ge\ \int (u_+^2+u_-^2)\,d\theta
\ \ge\ \int g^2\,d\theta .
$$

In particular $g\in L^2$. Convolution by $H$ in ordinary angular measure has Fourier multiplier $2\sin(m\pi/2)/m$ at each nonzero integer frequency. This is at most two, attaining two only at $m=\pm1$. The zero frequency of $g$ vanishes. Thus $\langle g,H*g\rangle/2\le\int g^2$. All inequalities in (6) must be equalities. It follows that $g(\theta)=\alpha\cos\theta+\beta\sin\theta$, that $u_+u_-=0$ almost everywhere, and that almost every radial line has filled its closest interval of the appropriate sign. Together these conclusions say that after the edits the boundary profile agrees with $z<g(\theta)$ up to zero cylinder measure.

For explicit passage back to the lattice, take a fixed $T>\|g\|_\infty+1$. On the strip, the limiting edit densities just found are precisely the indicator of $0<z<g(\theta)$ for additions and of $g(\theta)<z<0$ for deletions. Weak convergence of the positive measures and of the total lattice measure shows that the actual edits differ from these prescribed strips at $o(k)$ sites; test the two regions and their complements, whose boundaries have zero limiting measure. Outside the fixed strip the limiting measures give zero mass and tightness controls the tails. The omitted off-lattice sites also number $o(k)$.

Now recenter at $u+d(\alpha,\beta)+o(d)$, choosing the perturbation generically, and take the $n$ nearest lattice points. The new radius is $R+O(R^{-1/3})=R+o(d)$ by disk discrepancy. The radial profile tends uniformly to $z=g(\theta)$, because $d=o(R)$. This new disk is $o(k)$ changes from $A$, contradicting that $k$ was the minimum. The conjectured sequence therefore cannot exist.

It follows that for some $\eta,c_*,M>0$ and all sufficiently large $n$, if $M n^{1/3}\le k\le\eta n$, then $S(A)\le D_{\rm full}(n)-c_*k^2$. Otherwise one could take $\eta=1/j$, $c_*=1/j$, $M=j$, $n\ge j$ to produce exactly the excluded sequence. For $k<M n^{1/3}$, (3) gives $S(A)\le D_{\rm full}(n)+O_M(n^{2/3})$; absorb $c_*k^2$ into the remainder. This proves (1).

Finally $k$ changes by at most one at a single exchange. For $n$ large, a nondecreasing path from a best full disk cannot cross from $k=O(n^{1/3})$ to $k>\eta n$, since it would have to visit the range forbidden by (1). The constants need no effective evaluation for this conclusion.
