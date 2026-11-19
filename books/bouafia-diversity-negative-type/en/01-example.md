# Five points: the return of point 3

## Begin by counting different bits

Take five binary strings, indexed $0,1,2,3,4$:

$$
\begin{aligned}
b_0&=(0,0,0,0,0),& b_1&=(1,1,0,0,1),\\
b_2&=(0,0,1,0,1),& b_3&=(0,1,0,1,1),\\
b_4&=(0,0,1,1,1).
\end{aligned}
$$

The number of positions where two strings differ is their Hamming distance. For example, $b_2,b_4$ differ only in position four, so their distance is 1; $b_1,b_4$ differ in four positions, so their distance is 4. These counts satisfy the triangle inequality: wherever two endpoints differ, an intermediate string must differ from at least one endpoint.

The full distance table is

$$
H=\begin{pmatrix}
0&3&2&3&3\\3&0&3&2&4\\2&3&0&3&1\\3&2&3&0&2\\3&4&1&2&0
\end{pmatrix}.
$$

Set $c=\log(20/19)>0$ and scale every distance to obtain $d=cH$. With $q=19/20$, the similarity becomes $Z_{ij}=e^{-cH_{ij}}=q^{H_{ij}}$. Although logarithms occur in the distances, every similarity is rational. The strict comparisons below therefore need no floating-point approximation.

A binary coordinate difference has square 0 or 1, so $H_{ij}=\|b_i-b_j\|_2^2$. Multiplying each $b_i$ by $\sqrt c$ makes the ordinary Euclidean distance between images equal to $\sqrt{cH_{ij}}=\sqrt{d(i,j)}$. This proves negative type.

The matrix is also positive definite: $v^TZv>0$ for every nonzero real vector $v$. This guarantees a unique solution to each linear solve. To see why, consider all $32$ binary strings of length five. Each bit contributes the matrix $\left(\begin{smallmatrix}1&q\\q&1\end{smallmatrix}\right)$, whose eigenvalues $1+q$ and $1-q$ are positive. The full similarity matrix is the tensor product of five such matrices; its eigenvalues are products of those positive numbers. Selecting a subset of strings amounts to setting all other vector coordinates to zero, so every nonempty principal submatrix remains positive definite. This is the manuscript's written argument.

::: {.remark #five-point title="Manuscript Theorem 1: the full five-point certificate" mathesis="collected:bouafia-diversity-negative-type:2:s1"}
The metric $d$ above is of negative type, and every nonempty principal submatrix of $Z$ is positive definite. Deletion returns, after two solves,

$$
p=\frac1{61601}(15961,22820,0,0,22820)^T.
$$

However, the feasible probability

$$
\begin{gathered}p'=\frac{999}{1000}p+\frac1{1000}e_3\\=\frac1{61601000}\begin{pmatrix}15945039\\22797180\\0\\61601\\22797180\end{pmatrix}.\end{gathered}
$$

satisfies $E(p)-E(p')=1707687919/246404000000000>0$. Thus the output is suboptimal. This is the complete manuscript statement; the Lean theorem below cites its precise universal-correctness refutation without treating every clause of this remark as the same declaration.
:::

## What do the two solves remove?

The first weighting is

$$
w^{(0)}=\frac1{558104619267}\begin{pmatrix}188194292000\\254397360000\\-101751788000\\-21051416000\\305206400000\end{pmatrix}.
$$

Its denominator is positive, so the signs are $(+,+,-,-,+)$. The algorithm simultaneously removes points 2 and 3, retaining $\{0,1,4\}$. The second weighting, extended by zero outside this set, is

$$
w^{(1)}=\frac1{11018319}\begin{pmatrix}3192200\\4564000\\0\\0\\4564000\end{pmatrix}.
$$

The three retained weights are positive and total $12320200/11018319$. Normalizing gives $p$ above. Since the first solve has negative entries and the second is entirely nonnegative, this is indeed the first stop. Lean counts iterations from zero, so this stop is $k=1$, after two solves.

How can these numbers be checked? Multiplying $w^{(0)}$ by $Z$ must give five ones. Multiplying the three nonzero entries of $w^{(1)}$ by $Z_{\{0,1,4\}}$ must give three ones. Positive definiteness ensures that these are the unique solutions.

## Why does moving one thousandth help?

Write $C=E(p)=11018319/12320200$. On retained points, $(Zp)_i=C$. But deleted point 3 satisfies

$$
\begin{gathered}(Zp)_3=\frac{438997299}{492808000},\\\delta=C-(Zp)_3=\frac{1735461}{492808000}>0.\end{gathered}
$$

The value $(Zp)_3$ is the average similarity of point 3 to the current distribution. It is below the current overall average, suggesting that adding this point will reduce repetition. Let $p_\varepsilon=(1-\varepsilon)p+\varepsilon e_3$: remove a fraction $\varepsilon$ proportionally from the old distribution and give it to point 3. Expanding the quadratic gives

$$
E(p_\varepsilon)=C-2\varepsilon\delta
+\varepsilon^2(1-C+2\delta).
$$

For small $\varepsilon$, the linear improvement outweighs the quadratic cost. At $\varepsilon=1/1000$, the exact decrease is the positive rational number in Theorem 1. Both distributions are nonnegative and total 1. This is an explicit better candidate, rather than merely the output of an optimization program.

## The missing optimality test

::: {.remark #optimality title="Manuscript Proposition 2: optimality on a simplex" mathesis="collected:bouafia-diversity-negative-type:2:s2"}
Let the real matrix $Z$ be symmetric positive definite, with $p_i\geq0$ and $\sum_i p_i=1$. Then $p$ minimizes $E$ if and only if $(Zp)_i=E(p)$ whenever $p_i>0$, and $(Zp)_j\geq E(p)$ at every point $j$. Positive definiteness also makes the minimizer unique. This reproves the finite positive-definite case of Bouafia's Proposition 3; see manuscript Section 3.
:::

For necessity, use the same probability-transfer direction: an optimum cannot immediately decrease along any $e_j-p$, so $2((Zp)_j-E(p))\geq0$. The average of these quantities with weights $p_j$ is zero, forcing equality wherever $p_j>0$.

For sufficiency, any feasible probability $r$ satisfies $(r-p)^TZp\geq0$. Expand:

$$
\begin{aligned}E(r)-E(p)&=2(r-p)^TZp\\&\quad+(r-p)^TZ(r-p)\\&\geq0.\end{aligned}
$$

If $r\ne p$, positive definiteness makes the last term strictly positive, also proving uniqueness. Deletion checks balance on surviving points but misses the inequalities at deleted points.

::: {.remark #optimizer title="Manuscript Corollary 3: a unique optimum restores a point" mathesis="collected:bouafia-diversity-negative-type:2:s3"}
For the five-point example, the unique optimal probability and energy are

$$
\begin{aligned}
p_*&=\frac1{1290598}\begin{pmatrix}333299\\456400\\0\\44499\\456400\end{pmatrix},\\
E(p_*)&=\frac{9232505841}{10324784000}.
\end{aligned}
$$

Point 3 has strictly positive probability despite its initially negative weight. This is manuscript Corollary 3; the Lean declaration refuting universal correctness does not separately cover this formula.
:::

Direct rational multiplication gives

$$
Zp_*-E(p_*)\mathbf1
=\left(0,0,\frac{3910959}{516239200},0,0\right)^T.
$$

The residual is zero at the positive-probability points 0, 1, 3, 4, and strictly positive at the only omitted point, 2. The criterion above finishes the argument. Thus permanent exclusion of negative-weight points fails in general negative-type spaces. This does not contradict Bouafia's tree-specific exclusion results or prove that five is the smallest possible counterexample.
