# Euclidean distance, scale, and limits

## Why do we need eight points too?

The previous chapter gives a negative-type counterexample, but $d=cH$ is a special squared Euclidean metric. It does not settle the question for ordinary Euclidean distance $\|x-y\|_2$. Manuscript Section 4 uses an existing eight-point configuration of Stephen Huntsman. His arXiv:2509.19565v3, Appendix G.3, Theorem 4 already establishes simultaneous-deletion failure for the distance objective $p^TDp$. The step here extends that configuration to the exponential-similarity objective $p^Te^{-tD}p$, with the exponential applied entrywise.

The eight integer coordinates are below. Each row is a point in four-dimensional space. We do not need to visualize four dimensions to compute distances by squaring, adding, and taking a square root.

| $i$ | $a_i$ |
|---|---|
| 0 | $(-1,-1,1,2)$ |
| 1 | $(1,0,2,1)$ |
| 2 | $(-2,0,1,1)$ |
| 3 | $(-2,0,2,-3)$ |
| 4 | $(1,-2,-2,-1)$ |
| 5 | $(-1,0,-2,0)$ |
| 6 | $(0,1,0,1)$ |
| 7 | $(-1,-2,1,0)$ |

For example, $D_{01}=\sqrt{2^2+1^2+1^2+(-1)^2}=\sqrt7$. Shrinking the coordinates to $a_i/1000$ makes the actual distances $D_{ij}/1000$, and similarities $e^{-D_{ij}/1000}$.

::: {.remark #euclidean title="Manuscript Theorem 4: ordinary Euclidean distance also fails" mathesis="collected:bouafia-diversity-negative-type:2:s4"}
For these eight points $X=\{a_i/1000:0\leq i\leq7\}\subset\mathbb R^4$, let $Z_{ij}=e^{-D_{ij}/1000}$. Every nonempty principal submatrix is positive definite. Deletion removes exactly points 6 and 7 at the first step, then stops after the second solve with probability $p$ supported on $\{0,\ldots,5\}$. For $p'=(999/1000)p+(1/1000)e_6$,

$$
\frac{57}{10^9}<E(p)-E(p')<\frac{59}{10^9}.
$$

The manuscript supports this conclusion by rational outward enclosures. The Lean theorem cited in this book does not cover it.
:::

The improvement is tiny, but any strict improvement refutes “always optimal.” The manuscript does not use ordinary decimal output as proof. It encloses operations in rational intervals with denominator $2^{160}$, bounds square roots through integer square bounds, and bounds exponentials through alternating Taylor polynomials. Interval elimination encloses the two solutions; eight strictly positive pivot intervals in symmetric Schur elimination establish positive definiteness.

In particular, initial coordinate 6 lies in $(-0.003,-0.001)$ and coordinate 7 in $(-0.105,-0.100)$; all other coordinates are strictly positive. The six retained coordinates in the second solve are all strictly positive. After normalization, $0.996<E(p)<0.997$, and

$$
0.00003082<E(p)-(Zp)_6<0.00003084.
$$

Substituting these bounds into the previous chapter's quadratic expansion gives Theorem 4's strict improvement bounds. This explains the manuscript's certificate method; it is not a new execution of the supplied programs or a claim of Lean verification for the numerical certificate.

## Why can failure persist as scale shrinks?

The scale $t$ controls sensitivity to distance: $Z(t)_{ij}=e^{-tD_{ij}}$. At small $t$, all points look very similar. Expanding $e^{-tD_{ij}}=1-tD_{ij}+O(t^2)$ gives, for probabilities,

$$
E_t(p)=1-tp^TDp+O(t^2).
$$

Thus minimizing similarity approximately maximizes average distance at small scales. But approximation alone does not preserve a deletion trajectory. Every sign and the improving direction must remain strictly separated from zero.

::: {.remark #transfer title="Manuscript Proposition 5: transfer of strict signs and marginals" mathesis="collected:bouafia-diversity-negative-type:2:s5"}
Let the finite symmetric distance matrix $D$ be strictly negative definite on $\mathbf1^\perp=\{v:\sum_i v_i=0\}$: every nonzero zero-sum vector satisfies $v^TDv<0$. Suppose deletion through stationary solves for $p^TDp$ has no zero coordinates in any active solve, stops at a strictly positive probability $u$, and some deleted index $j$ satisfies $(Du)_j>u^TDu$. Then, for every sufficiently small $t>0$, deletion for $e^{-tD}$ has the same sequence of active sets and returns a suboptimal probability.
:::

A difficulty is that $Z(0)$ consists entirely of ones and is generally singular. We cannot simply assert continuity of its inverse. Instead set $B(t)=(\mathbf1\mathbf1^T-Z(t))/t$, with $B(0)=D$. On each active set $A$, solve $B_A(t)u_A(t)=c_A(t)\mathbf1$ together with $\mathbf1^Tu_A(t)=1$, a bordered linear system.

At $t=0$, any homogeneous solution $(v,\lambda)$ has $\mathbf1^Tv=0$ and $v^TD_Av=0$. Strict negative definiteness forces $v=0$ and then $\lambda=0$. Hence the bordered matrix is invertible and its solution varies continuously. Also $Z_A(t)u_A(t)=(1-tc_A(t))\mathbf1$. At small positive scales this factor is positive. A uniform strict-negativity bound on the zero-sum unit sphere also makes $Z_A(t)$ positive definite. Its actual weighting is therefore $u_A(t)/(1-tc_A(t))$, preserving the strict signs. Only finitely many active sets occur, so all these signs persist simultaneously.

The terminal marginal deficit is

$$
\begin{gathered}E_t(u(t))-(Z(t)u(t))_j\\=t\bigl((B(t)u(t))_j-c_A(t)\bigr)>0.\end{gathered}
$$

Moving a little probability to point $j$ still decreases energy: the same mechanism as before.

::: {.remark #smallscale title="Manuscript Corollary 6: Huntsman's configuration at small scales" mathesis="collected:bouafia-diversity-negative-type:2:s6"}
The eight Huntsman Euclidean points above are counterexamples to exponential-similarity deletion at every sufficiently small positive scale.
:::

The manuscript establishes strict negative definiteness using seven positive Schur pivots for $C_{ij}=D_{i7}+D_{7j}-D_{ij}$, $i,j<7$, since zero-sum vectors satisfy $v^TDv=-v_{<7}^TCv_{<7}$. The distance-objective initial solve is negative at 6 and 7; the second solve is strictly positive at the remaining six points. Its value lies in $(3.7026,3.7027)$, with $(Du)_6-u^TDu\in(0.03024,0.03025)$. These strict bounds allow Proposition 5 to apply. The conclusion does not assert failure at every positive scale or give the largest valid scale.

## An optimal limit can have suboptimal positive-scale outputs

::: {.remark #scale-family title="Manuscript Corollary 7: the five-point scale interval and zero-scale limit" mathesis="collected:bouafia-diversity-negative-type:2:s7"}
For the five binary points, deletion is suboptimal at every $0<c\leq\log(20/19)$. Nevertheless, its zero-scale distance-objective limit is optimal.
:::

Here the calculation can be explicit. Put $q=e^{-c}\in[19/20,1)$ and

$$
\begin{aligned}
K&=2q^8+2q^6-3q^4-3q^2-1,\\
B&=1+q^2+2q^4.
\end{aligned}
$$

The initial solve has numerators

$$
\begin{aligned}
N_0&=(1+q)(q^5-q^4+2q^3-2q^2-1),\\
N_1&=(q^2+q+1)(q^3-q^2-1),\\
N_2&=(q^2+1)(q^4+2q^3-q^2-1),\\
N_3&=2q^6+2q^4-q^2-q-1,\\
N_4&=-(q^2-q+1)(2q^2+q+1),
\end{aligned}
$$

with common denominator $(1+q)K$. The identity $K=-2q^2-1+q^2(q^2-1)(2q^4+4q^2+1)<0$, together with endpoint signs and monotonicity of the numerators, gives the same signs $(+,+,-,-,+)$. The second solve is

$$
v=\frac1{(1+q)B}\begin{pmatrix}1+q+q^2-q^3\\1+q+q^2\\0\\0\\1+q+q^2\end{pmatrix}.
$$

But the deleted point satisfies

$$
(Zv)_3-1=-\frac{(1-q)^2(1+q)(1+q+q^2)}B<0.
$$

There is a strict improvement at every $q<1$, yet the deficit tends to zero. Normalized $v$ tends to $p_0=(1/4,3/8,0,0,3/8)$, and

$$
Hp_0=(9/4,9/4,2,9/4,9/4).
$$

For any zero-sum $z$, $z^THz=-2\|\sum_i z_i b_i\|_2^2\leq0$. Together with $Hp_0\leq(9/4)\mathbf1$, expansion gives $r^THr\leq p_0^THp_0$ for every probability $r$. The limit really is optimal. Proposition 5's strict marginal hypothesis matters; we have not treated $c=0$ as an invertible instance of the similarity algorithm.

## From a small counterexample to arbitrarily many points

::: {.remark #robustness title="Manuscript Corollary 8: robustness and arbitrary cardinalities" mathesis="collected:bouafia-diversity-negative-type:2:s8"}
Five-point failure persists on an open interval of positive scales containing $\log(20/19)$. For every integer $n\geq5$, there is an $n$-point negative-type counterexample. For every $n\geq8$, an ordinary Euclidean counterexample exists in $\mathbb R^{n-4}$.
:::

The first assertion follows from continuity of matrix inversion: strict signs and a strict improvement survive small perturbations. For the second, append disjoint long blocks of binary coordinates, with each new point equal to 1 only in its own block. As the block length grows, the similarity matrix tends to $\operatorname{diag}(Z,I_{n-5})$. At the limit each new point has weight 1 in both solves, while the old deleted point retains a strict improvement. Sufficiently long finite blocks preserve these facts as well as negative type and positive definiteness.

For the Euclidean extension, put the eight original points in the first four coordinates and add distant points $Re_j$ in $n-8$ new orthogonal directions. As $R$ grows, similarities tend to $\operatorname{diag}(Z,I_{n-8})$, allowing the same continuity argument. The total dimension is $4+(n-8)=n-4$. These are existence statements, not minimum-dimension claims or a correctness theorem for a repaired algorithm.
