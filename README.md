# Arithmetic periods in the density jump at the Potts gauge transition

Yitzchak Shmalo · 29 December 2026

[Manuscript](potts-periods.pdf) · [LaTeX source](potts-periods.tex) · [Proof checks](AUDIT.md) · [Contributions](PROVENANCE.md)

## Results

Consider the cyclic Potts gauge model on the d-dimensional integer lattice with k-cell interactions. At sufficiently large integer q the density of open cells has a jump. Theorem 1.1 determines the least simultaneous period of its expansion coefficients through each order L in powers of q to the power −1/d. The answer is a least common multiple of torsion exponents of finite cubical boundary matrices. The proof rules out cancellation at the first order detecting a given prime power.

For 2 ≤ k ≤ d−2, the first order detecting p to the power a is bounded above and below by constants times a log p. The periods grow doubly exponentially in L. For k = d−1 all coefficients are constant. The same conclusions hold for the jump in the density of satisfied interactions. Duality fixes the location of the transition in the self-dual case, even as its jump detects more and more arithmetic information.

The proof uses the large-q transition and contour estimates in [Area and perimeter laws for Potts lattice gauge theories at large q](https://doi.org/10.5281/zenodo.25738375) and draws on the finite-ball method of the companion paper *The first cycle correction to the Potts gauge transition*. The growing-order corollary uses the companion's quantitative counting lemma. The exact period and logarithmic order bounds have full arguments here. The paper leaves open whether the location of the transition detects arithmetic away from self-duality.

## Exact examples

Use Python 3.10 or later with assertions enabled. No network, data files or external packages are needed for the mathematics.

```sh
python -B verify_package.py
python -B witness.py
python -B binary.py
python -B binary.py 65535 65537 1048576 123456789
```

* [verify_package.py](verify_package.py) checks every recorded hash and parses the table and the cycle directly from the TeX. It also reruns both computations and compares the output bytes.
* [witness.py](witness.py) reads the same 24 squares in the same order as the printed table, forms their oriented boundary matrix and checks the incidence signs, rational and finite-field ranks and all single deletions. It also builds the earlier 52-square example. The smaller example shows that the order-48 period is even. Minimality of that order remains open. See [recorded output](witness-output.txt).
* [binary.py](binary.py) draws the unit squares of the logarithmic construction directly in four coordinates. It uses integral row and column operations, tests the exact square count and checks that removing the final cap eliminates the torsion. See [recorded output](binary-output.txt). The check accepts additional integers as command-line arguments.
* The examples verify particular integer matrices. The general statement uses the relative homology of surfaces glued along seam circles and an integral contraction for the opposite inequality.

## Reproduction

Use pdfLaTeX with AMS classes, geometry, booktabs, TikZ and hyperref. Run the following command three times in the source directory.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error potts-periods.tex
```

The release build sets `SOURCE_DATE_EPOCH=1798545600`, `FORCE_SOURCE_DATE=1` and `TZ=UTC`. Binary PDF hashes can vary with the TeX distribution. The [structural checks](verify_pdf.py) require PyMuPDF and can be rerun with `python -B verify_pdf.py`. The [recorded checks](pdf-check.json) include page counts, source and PDF hashes, references, font embedding, declaration checks and final compiler diagnostics.

Use `sha256sum -c SHA256SUMS` to check the distributed bytes before rebuilding. Source files use UTF-8 and LF line endings. Funding, competing interests and AI assistance are described in the paper. The accompanying review record distinguishes mathematical inputs, finite calculations and internal technical checks.
