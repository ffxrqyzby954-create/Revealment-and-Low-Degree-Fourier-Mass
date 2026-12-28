# Small revealment with positive Fourier mass below the reciprocal revealment scale

**Zhouding Liu** · Research preprint · [PDF](Revealment.pdf) · [LaTeX](Revealment.tex)

## Question

In [Schramm and Steif, Annals of Mathematics 171 (2010), 619–672](https://annals.math.princeton.edu/2010/171-2/p01), the paragraph following [Theorem 1.8 on p. 623](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n2-p01-p.pdf#page=5) asks about summing the level bound through degree $k$. If a randomized decision tree computes a real function $F$ with revealment $\delta$, can a universal constant $C$ give

$$
\sum_{1\le |S|\le k} \widehat F(S)^2\le C k\delta\,\|F\|_2^2
$$

on every uniform discrete cube?

## Negative answer

Theorem 1.1 constructs mean-zero, variance-one functions with $k\delta$ of order $1/\log k$ and with a positive fraction of the variance below or at degree $k$. In particular a resampling rate arbitrarily large compared with revealment need not decorrelate these outputs.

The construction counts open paths on a layered binary shift graph. It uses a weighted sum of the projections onto the final edge layers, followed by a product of independent copies. The examples have real outputs. The paper makes no claim about the Boolean restriction, the optimal single-level bound or the optimal cumulative upper bound.

## Files

Build the paper with `latexmk -pdf Revealment.tex`. Run `python3 check_paths.py` for exact enumeration checks of the path collision recurrence and the projection identity in two small graphs. These checks illustrate the identities, whose general proofs are in the paper.

Keywords include revealment, Schramm–Steif inequality, randomized decision trees, low-degree Fourier weight, noise sensitivity, Walsh spectrum and branching processes.
