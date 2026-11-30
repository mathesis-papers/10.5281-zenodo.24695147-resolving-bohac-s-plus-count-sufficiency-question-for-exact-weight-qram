# Rebuilding the QRAM count-sufficiency note

## Contents and license

`note.tex` is the sole main document. Its bibliography is embedded; no external
figures, bibliography databases or TeX inputs are needed. `verify.py` is an
exact-arithmetic Python 3 checker. `metadata.json` contains the scientific
metadata. `MANIFEST.json` in the source archive records exact member hashes.

Creators: Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang (National
University of Singapore; ChronoAI Pte Ltd, Singapore). The note and its source
package are licensed CC BY 4.0 (`cc-by-4.0`).

## PDF

Use Tectonic 0.17.0:

```sh
mkdir -p build
tectonic --untrusted --outdir build note.tex
```

Alternatively, use a standard LaTeX installation with `geometry`, `amsmath`,
`amssymb`, `amsthm`, `fontenc`, `lmodern` and `hyperref`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

No BibTeX run is needed because the bibliography is embedded. First use of
Tectonic may require network access for TeX resources. Shell escape is not
needed. Keep compilation serial and allow memory headroom for the host runtime.
PDF byte hashes may vary because of build metadata; compare extracted text
and rendered pages as well as compiler diagnostics.

## Exact verification

Run from the extracted archive with Python 3's standard library:

```sh
python3 verify.py > verification-rebuilt.json
sha256sum verification-rebuilt.json
```

Expected output SHA256:
`f5725569425852370288ee478b2dad71eb9cd3f5d74fff47d14fdb81ffa9158b`.
The regenerable output is supplied separately as verification evidence, not
duplicated in the source archive. No third-party Python packages are required.

The checker retains the full two-copy enumeration: ten memories, sixteen
ordered Walsh pairs, eight deterministic count rules, normalized states,
the rank-three projector and both success probabilities. For every integer
copy count from 1 through 64 it independently constructs count distributions
by convolution, computes the Walsh decision error from the per-memory laws,
and checks all twelve cross-overlap terms and the exact lower-bound inputs.
For 1 through 6 copies it also exhausts all Walsh words and checks the optimal
classical decision after that measurement. At one copy the two strategies tie;
the gap is strict from two copies onward.

## Mathematical and formal scope

Proposition 1 reuses the two-copy witness from the pinned source cited in the
note, extending its deterministic count bound to randomization by affinity.
Proposition 2 proves, for every integer `t>=2`, count error `(1/2)(3/4)^t`,
Walsh error `(3/2)4^(-t)`, and error at least `4^(-t)/4` for every measurement.
The latter uses twelve equal-weight pure-state pairs, root-fidelity concavity,
Fuchs--van de Graaf and the equal-prior Holevo--Helstrom theorem. The resulting
optimal exponent is `ln(4)`, attained by local Walsh measurements; the count
exponent is `ln(4/3)`, the source's `xi_cl` for this instance.

The infinite-family statements follow from the written proof, not extrapolation
from finite tests. The exact finite-copy collective optimum is not calculated.
The general characterization across sizes and weights remains open. The Walsh
strategy is local, so the result is not a collective-versus-all-separable gap.
The all-copy exponent proof is not part of the cited two-copy formalization;
no new Lean execution is represented by this package.

The four references have explicit roles: the posing source, the reused finite
witness, the fidelity/Helstrom textbook results, and the original trace-distance
inequalities. Their exact versions and theorem locators appear in the note.
