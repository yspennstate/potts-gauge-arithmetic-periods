# Scope of review

## Mathematical dependencies

| Item | Checks and limitations |
| --- | --- |
| Phase transition | The cited large-q preprint supplies phase separation, free-box weights, contour sum and pressure limits. Its Sections 2–4 and 7 were inspected for those inputs. The proof here assumes that result. |
| Finite families | Vertical columns are independent by differencing along a line. The projection argument groups cells by active axes and active lower coordinates. The two extreme degrees are treated separately by forest incidence and integral Alexander duality. |
| Exterior exploration | A root that gets examined need not be occupied. A selected path to a neighbor suffices. Stopping at the first exit gives a finite event before the free-box limit. The activity estimate makes the integral over the remote tail finite. |
| Period comparison | Both phases contribute with the same sign in the jump. At the first affected order the changed denominator and the changed transition shift multiply a term of positive degree. The CRT comparison tests divisibility of a period of the individual first affected coefficient. The argument does not establish a nonconstant coefficient for the transition point. |
| Torsion cost | The vertical path quotient is free in each degree. Its boundary rank is controlled by the number of cells on the most frequently used axis. Relative homology modulo seam circles distinguishes torsion from additional free cycles in the binary construction. Two full caps shift reduced homology. The upper bound for an individual family is separate from simultaneous detection of several prime factors by an lcm. |
| Growing order | Uses the counting lemma in Section 6 of the companion temperature paper and the fixed-order coefficients here. The contracting disk shrinks with L. The result does not prove convergence on a disk of fixed radius. |
| Four-dimensional example | Signed edge incidence and exact rational and finite-field ranks give order 48 as an upper bound for parity. The argument leaves open whether a larger dependent family has a smaller defect. |

## Internal reads and corrections

* Codex d8a9 and d7bc read the first realization and the first-order comparison. Codex 89b2 reviewed the periodicity and endpoint argument. The subsequent eight-page source received reads by d7bc, d8a9 and afea. Each of these reports describes an earlier revision.
* Codex afea, d7bc, d8a9 and 89b2 checked the later direct construction in the proof notes. Their replies highlighted the need for a single input cylinder before branching, explicit end circles among the seams and counting the faces of the full caps. The copying boxes were reduced after those reads. Their two punctures are still disjoint discs on opposite ends of a cubical sphere.
* In the preliminary 24-square table, the proposed signed cycle could not be reproduced in row order. The direct incidence test rejected the pair 14 and 24. The corrected cycle and its signs are verified against the printed order. All single deletions and the old construction are checked in the same script.
* These are internal AI-assisted technical reads. No external peer review, formal proof verification, blanket priority assessment or personal approval of a particular PDF is inferred.

## Reproduction

The scripts and outputs are given in [README.md](README.md). The [package checker](verify_package.py) reads the table and cycle from the TeX and reruns the exact calculations. The binary construction is tested with and without its closing disc. The [document check](verify_pdf.py) verifies labels, references, citations, embedded fonts, declarations, bounds of the printed text, link schemes, attachments and final compiler messages. The source contains the physical definitions and the proof. Neither the examples nor the document checks substitute for that proof.
