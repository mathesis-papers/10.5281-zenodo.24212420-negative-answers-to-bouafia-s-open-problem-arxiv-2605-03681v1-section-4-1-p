# Exact evidence, sources, and next steps

## What exactly does Lean prove?

Manuscript Theorem 1 includes specific five-point data, positive definiteness, two solves, and an exact improvement. The public Lean theorem instead negates a universal correctness proposition. Using the same example in its proof does not make every conclusion of the paper the statement of that one theorem.

::: {.theorem #universal-refutation title="Universal correctness on negative-type spaces is false" lean="D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.result" mathesis="collected:bouafia-diversity-negative-type:2:s1"}
The following proposition is false: for every positive integer $n$ and every metric on $\{0,\ldots,n-1\}$ whose square-root metric embeds isometrically in some finite-dimensional real Euclidean space, deletion for $Z_{ij}=e^{-d(i,j)}$ has a first nonnegative stopping time; and at every such first stop, the normalization mass is strictly positive and the output belongs to the probability simplex with energy no greater than that of any other probability.

A “first stop” additionally requires all active sets up to that time to be nonempty, all their principal determinants to be nonzero, and all preceding solves not to be entirely nonnegative. Each deletion keeps strictly positive coordinates; stopping allows zero coordinates.
:::

This corresponds exactly to the public statement `result : ¬ claim`. It shares a manuscript node with Theorem 1 but extracts only the universal-correctness refutation; the complete five-point certificate appears separately in the previous chapter. The Lean proof constructs the same five points, square-root isometric embedding, two genuine inverse solves, positive mass, and explicit better probability. The failure is therefore not a trick involving a singular matrix, division by zero, or nontermination. With zero-based indexing, the first stop is $k=1$.

`DiversityMaximizing` requires an actual nonnegative probability of total mass 1 and comparison with every feasible probability, including those using deleted points. The assumption $n>0$ excludes an empty space. The exponential uses the metric itself; the square root appears only in the negative-type definition. Positive definiteness of all principal submatrices, the optimizer formula, and the later Euclidean claims are not separately stated by this public theorem.

## Coverage and shared work

The paper supplies written proofs or certificates for the results below. The shared requests invite contributors to formalize their full statements; the universal-correctness refutation already has the separate Lean proof described above.

| Manuscript result | Evidence used here | Shared request |
|---|---|---|
| Theorem 1 (Section 2): Full five-point scaled-Hamming certificate | Manuscript argument; universal refutation separately matches Lean | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/31) |
| Proposition 2 (Section 3): Positive-definite simplex optimality criterion | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/32) |
| Corollary 3 (Section 3): Unique optimizer restoring a deleted point | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/33) |
| Theorem 4 (Section 4): Eight-point Euclidean exponential-similarity failure | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/34) |
| Proposition 5 (Section 4): Strict-sign small-scale transfer of deletion failure | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/35) |
| Corollary 6 (Section 4): Huntsman configuration at all sufficiently small scales | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/36) |
| Corollary 7 (Section 5): Hamming positive-scale failure with optimal zero-scale limit | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/37) |
| Corollary 8 (Section 5): Robustness and arbitrary-cardinality deletion failures | Manuscript argument; no complete public match identified | [Formalization task](https://github.com/the-omega-institute/trureturing-requests/issues/38) |

## Credit and the boundary with earlier work

The question is [Bouafia's *Magnitude and diversity of trees*](https://arxiv.org/abs/2605.03681v1), Section 4.1, p.18. His Theorem 4 retains its weighted-tree assumptions; this example does not refute it. Repeated restriction of exponential weightings appears earlier in [Huntsman's *Diversity enhancement via magnitude*](https://arxiv.org/abs/2201.10037v1), Appendix A, where the optimality conclusion concerns the surviving subset.

The eight coordinates and distance-objective counterexample belong to [Huntsman's *Peeling metric spaces of strict negative type*](https://arxiv.org/abs/2509.19565v3), Appendix G.3, Theorem 4. The present paper contributes the exponential-similarity extension, a specified positive-scale certificate, and transfer conditions; it does not originate Huntsman's configuration. The small-scale limit formula for normalized weightings is prior work of [Roff–Willerton, *The microscopic weighting on a metric space*](https://arxiv.org/abs/2607.05349v1), Theorem 4.11; see also [Huntsman–Thomas–Ukawu, *Scalably computing metric magnitude*](https://arxiv.org/abs/2607.23354v1), Appendix C.1, equation (4).

The general subset-maximization theory is in [Leinster–Meckes, *Maximizing diversity in biology and beyond*](https://arxiv.org/abs/1512.06314v1), Theorem 7.1 and Proposition 10.3. It does not license permanent exclusion of initially negative coordinates. Related failure for a general positive-definite quadratic form appears in [Kosachev](https://arxiv.org/abs/2610.33908v1), Appendix A; its diagonal entries are unequal, so it is not a metric exponential-similarity matrix.

## Contributing a formalization

The [Lean source at the exact book revision](https://github.com/the-omega-institute/trureturing/blob/8a24ea4e79de962725aab9d9b49cc605fcc211d8/D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.lean) allows direct inspection of definitions and proof. The [statement comparison](https://github.com/mathesis-papers/bouafia-diversity-negative-type/blob/main/.mathesis/REVIEW.md) records each mathematical scope. Coordinate through the shared requests above, state the scope you plan to tackle, and use a focused branch in your own fork with a PR directly to `dev` under [upstream contribution rules](https://github.com/the-omega-institute/trureturing/blob/dev/docs/CONTRIBUTING.md).

The mathematical limits matter too. The paper does not prove five-point minimality, correctness of a general repair algorithm allowing re-entry, or a classification at all scales. It teaches a reliable check: balance on surviving points must be supplemented by checking whether each deleted point can lower the energy.
