# A uniform separation from cones over arbitrary planar convex bases

Research directed by Taylor Bereiter. Proof development with OpenAI Codex. December 1, 2026. Research note awaiting external mathematical review.

Let $P$ be a full-dimensional convex polyhedron of uniform density, with exactly one strictly stable face and one strictly unstable vertex about its volume centroid. There exists an absolute constant $\delta>0$ such that, for every compact planar convex base $B$ of positive area and every apex $A$ outside its plane,

$$ d_H(P,\operatorname{conv}(A,B))\ \ge\ \delta\,\operatorname{diam} P. $$

The base may have infinitely many extreme points. There is no bound on the number of faces of $P$. There also exists an absolute $c<3$ such that both consecutive ratios of principal standard deviations of $P$ are at most $c$, and its centered ratio of outer to inner radius is at most $c^3$. The proof establishes existence. The numerical values of $\delta$ and $c$ remain undetermined.

## Persistence of separated extrema

For a convex body with interior centroid $C$, parameterize the boundary by rays from $C$. A closed patch on the unit sphere whose radial function has a value strictly smaller than every boundary value traps a local radial minimum in its interior. The corresponding assertion holds for a strict gap above the boundary values and a maximum. Two patches with disjoint interiors trap distinct extrema. The radial function may be constant on a whole set of minimizers or maximizers.

Under Hausdorff convergence to a full-dimensional convex body, uniform volume centroids converge. This follows by bounded convergence of the volume, first and second moments, since the limiting boundary has three-dimensional measure zero. The centered radial functions converge uniformly. Indeed, if the centered limit contains $rB_2$ and the Hausdorff error after centering is $\eta<r$, the support-function comparison sandwiches the approximants between the dilates of the limit by $1-\eta/r$ and $1+\eta/r$. Thus each of the strict gaps persists.

For a polyhedron any local radial minimum lies in the relative interior of a strictly stable face. The centered sphere at that radius has a whole cap inside the body near the contact, so every supporting plane there must be its unique tangent plane. The contact therefore lies in a facet interior and is the perpendicular foot. At a local radial maximum the squared distance also has a local maximum over the solid, by the radial parametrization. Its strict convexity forces the point to be a vertex. Its derivative into every incident edge must be strictly negative, since a zero derivative would give strict quadratic increase. This is a strictly unstable vertex.

## The two patches on a cone

Choose coordinates with the planar base $B$ at $z=0$ and its area centroid at the horizontal origin. Write the apex as $A=(t,H)$ with $H>0$. Horizontal sections give volume centroid $C=(t/4,H/4)$. The inclusions $-B/2\subset B$ and $-B^\circ/2\subset B^\circ$ hold for every such base. For polygons the first follows by averaging the triangle centroids in a fan based at a vertex. General planar convex bodies follow by approximating with polygons and translating their converging centroids. The polar inclusion follows by duality. [Polygonal pyramid proof](pyramids.pdf)

**When $t/4$ is interior to $B$, the base and the lateral surface trap separate minima.** The base foot is interior. Its entire rim is farther from $C$ than the foot. For $w\in B^\circ$ put $p=w\cdot t$ and $D(w)=H^2|w|^2+(1-p)^2$. The cone is cut out by $z\ge0$ and the inequalities

$$ w\cdot x+(1-p)z/H\le1 \quad(w\in B^\circ). $$

The distance from $C$ to such a plane is $3H/(4\sqrt{D(w)})$. Choose a maximizer of $D$ on the compact polar. Comparison with $-w/2$ gives $H^2|w|^2+p^2-4p\ge0$. Also $p<4$ since $t/4$ is interior to $B$. The perpendicular foot $Q$ to every nearest such plane satisfies

$$ Q_z/H=\bigl(H^2|w|^2+p^2-4p+4-p\bigr)/(4D(w))>0. $$

The ball centered at $C$ with this nearest-plane radius lies in every lateral halfspace. Thus $Q$ belongs to the cone and to its lateral surface. Every rim point belongs to some lateral supporting plane. A rim point at the minimum lateral distance would have to be the foot of a nearest plane, contrary to $Q_z>0$. Compactness makes the minimum on the rim strictly greater than the minimum on the lateral surface. The closed base and lateral patches meet only on the rim and therefore give two persistent minima, including if the lateral minimizing set is a full circle.

**When $t/4$ is on or outside the rim, there are two maximum patches.** First, choose a base point $b$ maximizing $|b-t/4|$. Comparison with $-b/2$ gives $b\cdot t\le |b|^2$. Hence

$$ ((b,0)-C)\cdot(A-(b,0))
=\tfrac34 b\cdot(t-b)-\tfrac14|b-t|^2-\tfrac14H^2\le-H^2/4. $$

This holds at every point of the entire compact maximizing set, including on curved arcs. Consequently the maximum squared distance on the section $z=sH$ is strictly less than its value on the base for all sufficiently small $s>0$. In detail, the section is parameterized by $(1-s)(b,0)+sA$ for $b\in B$. Near the base maximizing set the derivative with respect to $s$ is uniformly negative for small $s$ by compactness. Outside that neighborhood the squared distance has a strict initial gap and varies uniformly continuously. The boundary patch below one such section traps a maximum.

If $(A-C)\cdot((d,0)-A)<0$ for every $d\in B$, compactness makes the descent uniform, so a small, disjoint apex cap traps a second maximum. Otherwise choose $d\in B$ with $t\cdot(d-t)\ge H^2$. Choose a supporting line of $B$ for which $Y/4\ge a$, where $Y=t_y$ and $a=\max_{b\in B} b_y>0$; at a rim projection use any supporting line at the projection. Orient the other horizontal coordinate so $T=t_x\ge0$. Put $K_0=\sqrt{Y^2+H^2}$. Since $d_y\le Y/4$,

$$T(d_x-T)\ge H^2+3Y^2/4>3K_0^2/4.$$

In particular $T>0$. Write $L=\max_{b\in B}b_x$. Then $L>T+3K_0^2/(4T)$ and $\min b_x\le-L/2$. The inequalities $-2a\le b_y\le a$ bound every point of the cone by $|y-C_y|\le3Y/4$ and $|z-C_z|\le3H/4$. On the separating section $x=C_x$ the radius is at most $3K_0/4$. On its two sides, there are base points with radii at least $L-T/4>3K_0/2$ and $L/2+T/4>3K_0/\sqrt8$, respectively, by the arithmetic–geometric mean inequality. Maximizing the boundary radius on either closed side gives two persistent maximum patches. The argument retains a strict gap when $Y/4=a$ and when the apex comparison is an equality.

## Uniformity over all bases and apex positions

Suppose qualified polyhedra $P_j$ and cones $K_j$ violate every positive bound. Rescale by $\operatorname{diam}P_j$ and translate both by the centroid of $P_j$. Each resulting $P_j$ has diameter one and contains the centered ball of radius $1/54$. Indeed its outer radius is at least $1/2$, and the existing covariance and centered-radius bounds give $R/r\le27$. All $P_j$ lie in the unit ball. Compactness of the family of nonempty compact convex subsets of a bounded ball supplies a Hausdorff limit on a subsequence. It contains the $1/54$ ball. The $K_j$ have the same limit because their distances to $P_j$ tend to zero. [Earlier covariance and radius bounds](affine-spectral-covariance.md)

On a further subsequence the apexes, planar bases, and unit base normals converge. The limiting base is contained in a plane, and convex hull commutes with these convergences. A base of dimension below two or an apex in its plane would give a lower-dimensional common limit, impossible here. This limit is therefore a full-dimensional cone. Its two separated minimum or maximum patches would eventually give the same kind of two equilibria on every $P_j$, a contradiction. This proves the positive uniform Hausdorff gap.

## Consequences for covariance and centered radius

For a full-dimensional convex body with mean zero and identity covariance, the farthest point $a$ obeys $|a|\le\sqrt{15}$. Equality forces a cone, even with a curved base. To see this, for directions $u$ about $a$ let $\ell(u)$ be the distance to the far endpoint of the body on the ray (zero for rays with zero interior length). Choose $u$ with probability proportional to $\ell(u)^3$ times spherical area and write $Y=a+\ell(u)u$. Independently take $T$ with density $3t^2$ on $(0,1)$. Polar integration about $a$ makes $X=(1-T)a+TY$ uniform on the body. From $EX=0$ it follows that $EY=-a/3$. For any unit vector $v$, conditioning on $T$ gives

$$1=\operatorname{Var}(v\cdot X)=(v\cdot a)^2/15+(3/5)\operatorname{Var}(v\cdot Y).$$

If $|a|=\sqrt{15}$, take $v=a/|a|$. Then $Y$ lies almost surely in the fixed plane $v\cdot Y=-|a|/3$. The closed convex hull of $a$ and the body section by that plane contains $X$ almost surely and therefore the entire body. The opposite inclusion follows from convexity. This proves the equality characterization.

For each qualifying $P$ let $K$ be its centered, covariance-whitened image. The Kannan–Lovász–Simonovits theorem gives $\sqrt{5/3}\,B_2\subseteq K\subseteq\sqrt{15}\,B_2$, so $\kappa(K)=R(K)/r(K)\le3$. If a sequence of these ratios tended to three, compactness in normalized physical coordinates as above would give a full-dimensional limit $P_*$ and convergence of covariance matrices to a positive-definite matrix. Whitening is continuous there. The whitened limit $K_*$ would have ratio three and thus $R(K_*)=\sqrt{15}$. By the equality characterization it is a cone. Its inverse affine image $P_*$ is also a cone, contradicting separation. Consequently all such whitened ratios obey $\kappa(K)\le c$ for some common $c<3$. [Kannan, Lovász and Simonovits, Theorem 4.1](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=12)

The earlier plane-section argument bounds each consecutive physical principal standard deviation ratio by $\kappa(K)$. The physical ratio $\kappa(P)$ is at most $\kappa(K)$ times the product of the two consecutive standard deviation ratios. This proves the stated bounds $c$, $c$ and $c^3$, respectively. [Plane-section argument](affine-spectral-covariance.md)
