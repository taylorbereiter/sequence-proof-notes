# An exact pair-count identity for a translated lattice disk

There is an exact reduction of the translated disk count to a truncated pair count. For any $u\in\mathbb C$ put $A=\mathbb Z[i]\cap B_R(u)$, where $B_R(u)$ is closed, $N=|A|$ and $T=\#\{(p,q)\in A^2:|p-q|\le\sqrt2 R\}$. Let $L=\sqrt2 R$, $D_L=\{d\in\mathbb Z[i]:|d|\le L\}$, $N_L=\#D_L$ and $M_L=\sum_{d\in D_L}|d|^2$. Then

$$
4S(A)+N=2T-NN_L+M_L .
\tag{1}
$$

For each nonzero Gaussian integer $d$ with $|d|\le L$, every translate of $d\mathbb Z[i]$ modulo the ordinary lattice has a point in $A$, by covering radius $|d|/\sqrt2$. In each such translate use horizontal step $d$ and vertical step $id$. The nonempty rows of $A$ are consecutive and consist of nested intervals of grid points: all the row intervals come from intervals with the same real center, of increasing lengths on approaching the central row and decreasing lengths thereafter. Their lengths form a unimodal sequence. The number of elementary grid squares between two successive rows of lengths $l_j,l_{j+1}$ is $\min(l_j,l_{j+1})-1$, since these two intervals are nested and nonempty. Summing over rows gives the number of sites minus the number of columns minus the number of rows plus one. This uses $\sum_j\min(l_j,l_{j+1})=\sum_j l_j-\max_j l_j$, and the longest row contains all columns.

Write $C(d)=|A\cap(A-d)|$. Summing row counts across translates gives $N-C(d)$ by counting horizontal edges in each nonempty consecutive row, and similarly the sum of column counts is $N-C(id)$. There are $|d|^2$ nonempty translates, so this direction contributes $C(d)+C(id)-N+|d|^2$ elementary squares. Larger side lengths cannot occur since the circumradius exceeds $R$. Summing over $0<|d|\le L$ counts every square four times, while $\sum_{0<|d|\le L}C(d)=T-N$. This gives (1), including all boundary ties.

[Independent enumeration on translated disks](check_annular_squares.py)
