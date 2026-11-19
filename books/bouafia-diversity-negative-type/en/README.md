# Can a deleted point deserve to come back?

Haobo Ma and Wenlin Zhang, original paper version 2 (2026), CC BY 4.0. This is a bilingual explanation of that paper; the original title and authorship are retained in the [paper record](https://mathesis-omega-research.apps.chrono-ai.fun/papers/bouafia-diversity-negative-type?version=2). Haobo Ma is affiliated with Chrono AI, Singapore. Wenlin Zhang is affiliated with the National University of Singapore and Chrono AI, Singapore.

Source paper: Haobo Ma and Wenlin Zhang, [Negative answers to Bouafia's Open problem (arXiv:2605.03681v1, Section 4.1, p. 18): a five-point example and an exponential-similarity extension of Huntsman (2026)](https://doi.org/10.5281/zenodo.24212421), version 2. Manuscript references in this reading refer to this version.

## Start with a playlist

Imagine choosing how often to play each of five songs. The proportions must add to 1. Playing one song repeatedly gives little variety; playing two very similar songs often can also feel repetitive. We would like two independently selected songs to be as dissimilar as possible on average.

This analogy motivates the objective; the paper studies points satisfying the axioms of a metric, rather than a real music dataset. Write the distance between points as $d(i,j)$, and define their similarity by $Z_{ij}=e^{-d(i,j)}$. Zero distance gives similarity 1, and increasing distance decreases similarity. A distance of $\log 2$, for example, gives similarity $1/2$.

If point $i$ is chosen with probability $p_i$, two independent choices produce $i,j$ with probability $p_ip_j$. Their average similarity is therefore

$$
\begin{gathered}E(p)=\sum_i\sum_j p_iZ_{ij}p_j=p^TZp,\\p_i\geq0,\qquad\sum_i p_i=1.\end{gathered}
$$

“Energy” is simply a name for this average similarity. The paper's diversity maximization problem is equivalent to minimizing it. Giving a point zero probability in the final answer is different from deciding at the start that it can be permanently discarded.

## A plausible shortcut

Searching over every probability distribution can be difficult. The deletion algorithm starts with every point. On the current set $A$, it solves the linear equations $Z_Aw=\mathbf1$: every row, multiplied by the weights, must give 1. These temporary weights can be negative. If any are negative, retain only the strictly positive coordinates and solve again. At the first entirely nonnegative solve, divide by the total weight to return a probability $p$.

Negative probabilities make no sense, so deleting negative weights sounds sensible. But the equations balance the whole current collection. Once other points are removed, a previously negative point can acquire a different role. Could the negative sign be temporary?

Philippe Bouafia asks in *Magnitude and diversity of trees*, arXiv:2605.03681v1, Section 4.1, p.18, whether this algorithm works for every finite Euclidean point set, and for every finite metric space of negative type. Ma and Zhang's paper answers both questions negatively. Bouafia's correctness theorem for weighted trees retains its stated hypotheses.

“Negative type” does not mean negative distances. It means that taking the square root of each distance allows the points to be placed in a Euclidean space with exactly those square-root distances. The binary example below constructs this placement explicitly. Having a Euclidean square-root metric does not make the original metric ordinary Euclidean distance; that is why the paper also needs a separate Euclidean example.

## How to read this story

[The exact five-point example](01-example.md) starts with binary strings and two linear solves, finds failure through a rational inequality, and explains the missing optimality test. [Euclidean distance and scale](02-extension.md) explains how Huntsman's eight-point configuration extends to exponential similarity, and why an optimal limit does not guarantee optimality at small positive scales. [Evidence and sources](03-sources.md) distinguishes each manuscript argument from the precise Lean statement.

The central mechanism is easy to remember: balance among surviving points does not rule out an improvement obtained by moving probability to a deleted point. The academic presentation follows the same story.

::: {.slides src="seminar"}
Aligned Chinese and English academic presentations, with speaker notes retained in the sources.
:::

The short film below introduces the question and the idea behind the argument.

::: {.film src="001-deleted-point"}
A narrated introduction to the question and its mathematical mechanism.
:::
