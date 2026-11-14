# Negative answers to Bouafia's Open problem

Posing source: Philippe Bouafia, *Magnitude and diversity of trees*,
arXiv:2605.03681v1, Section 4.1, page 18.
https://arxiv.org/abs/2605.03681v1

The note gives an exact five-point negative-type example and an
exponential-similarity extension of Steve Huntsman's eight-point Euclidean
counterexample (2026, Appendix G.3, Theorem 4):
https://arxiv.org/abs/2509.19565v3

## Contents and mathematical coverage

- `note.tex`, `note.pdf`: statements, focused proofs and source-item coverage.
- `verify.py`: exact rational five-point solves, principal minors, energy gap,
  unique optimizer, polynomial scale-family identities and scale-zero limit.
- `euclidean_checks.py`: rational outward intervals for the eight-point
  Euclidean example, exponential similarities, positive-definiteness pivots,
  both solves, violating marginal, strict energy gap and scale-zero data.
- `verification.json`: deterministic output of the supplied checker.
- `metadata.json`, `coverage.json`: authors, license and statement coverage.
- `SHA256SUMS`: member hashes.

The pinned Lean declaration `result` in
https://github.com/the-omega-institute/trureturing/blob/e277c80d045570daf43bd03b4e313f7ce457b4e2/D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.lean
negates the universal negative-type correctness assertion using the fixed
five-point metric, its first nonnegative stop and its explicit competitor.
The optimizer formula and the Euclidean extension have finite arithmetic
evidence and written proofs in the note. Scale persistence, arbitrary
cardinality and the distance-to-exponential transfer have written proofs.

Only the existing problem identifier `bouafia-diversity-negative-type` is
included in metadata; the source-item table records the companion question.

## Check the arithmetic

Requires Python 3.9 or later and its standard library; no additional packages.

```sh
python3 verify.py > verification-rebuilt.json
cmp verification.json verification-rebuilt.json
```

The top-level status is `ALL_CHECKS_OK`. The Euclidean bounds use 160-bit
fixed dyadic endpoints and alternating Taylor sums of degrees 20 and 21;
they are rational enclosures, not floating-point approximations.

## Build the note

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively use a standard LaTeX distribution:

```sh
pdflatex note.tex
pdflatex note.tex
```

The bibliography is included in `note.tex`; no BibTeX database is required.
The mathematical text and page layout are the comparison targets for builds
whose PDF metadata differ.

## Authors and license

Haobo Ma — ChronoAI Pte Ltd, Singapore.

Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore.

Copyright 2026 Haobo Ma and Wenlin Zhang.
Licensed under CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
