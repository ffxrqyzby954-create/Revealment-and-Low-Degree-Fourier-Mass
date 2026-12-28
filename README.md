# Small revealment with positive Fourier mass below the reciprocal revealment scale

**Zhouding Liu** · Research preprint · [PDF](Revealment.pdf) · [LaTeX](Revealment.tex)

## Questions

In [Schramm and Steif, Annals of Mathematics 171 (2010), 619–672](https://annals.math.princeton.edu/2010/171-2/p01), the paragraph following [Theorem 1.8 on p. 623](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n2-p01-p.pdf#page=7) asks about summing the level bound through degree $k$. If a randomized decision tree computes a real function $F$ with revealment $\delta$, can a universal constant $C$ give

$$
\sum_{1\le |S|\le k} \widehat F(S)^2\le C k\delta\,\|F\|_2^2
$$

on every uniform discrete cube?

[Section 10, Question (5), p. 660](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n2-p01-p.pdf#page=44) asks for the sharp form of the single-level inequality in Theorem 1.8.

## Results

Theorem 1.1 constructs balanced Boolean sign functions with $k\delta$ of order $1/\log k$ and with a positive fraction of the variance below or at degree $k$. In particular a resampling rate arbitrarily large compared with revealment need not decorrelate these outputs.

The construction counts open paths on a layered binary shift graph. It uses a weighted sum of the projections onto the final edge layers, followed by a product of independent copies. Section 4 transfers the construction to balanced signs by taking a difference of independent sums, with an independent low-revealment input for ties.

Theorem 1.2 also answers the single-level question up to universal constants. Among balanced sign functions computable with revealment at most $\delta$, allowing arbitrary finite cubes, the supremum of level-$k$ mass is comparable to $\min(1,k\delta)$. For the first $k$ nonconstant levels together the supremum is at least $c\min(1,k\delta\log(2k))$. The optimal constant in the single-level estimate and a matching cumulative upper bound remain open here.

## Files

Build the paper with `latexmk -pdf Revealment.tex`. Run `python3 check_paths.py` for exact enumeration checks of the path collision recurrence and the projection identity in two small graphs. These checks illustrate the identities, whose general proofs are in the paper.

Keywords include revealment, Schramm–Steif inequality, randomized decision trees, low-degree Fourier weight, noise sensitivity, Walsh spectrum and branching processes.
