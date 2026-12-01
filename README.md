# Resolving Bohac's plus-count sufficiency question for exact-weight QRAM discrimination

**Authors:** Haobo Ma, Wenlin Zhang

We answer negatively the open question of plus-count sufficiency posed in Bohac's Remark 5.3 (arXiv:2512.17503v1). For a uniformly sampled persistent Boolean memory on four addresses, with equal priors on exact weights one and two, the best two-copy count-only success is 23/32, whereas independent Walsh measurements achieve 29/32. For this same instance and every t>=2, the count error is (1/2)(3/4)^t, while the Walsh error is (3/2)4^(-t). A fidelity bound shows that every measurement has error at least 4^(-t)/4. Thus the optimal collective error exponent is ln(4), attained by local Walsh measurements, rather than the count exponent ln(4/3). The general characterization of the optimal exponent remains open.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24695148](https://doi.org/10.5281/zenodo.24695148)
- Concept DOI: [https://doi.org/10.5281/zenodo.24695147](https://doi.org/10.5281/zenodo.24695147)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [bohac-2025-qram-count-statistic-insufficiency](https://mathesis-omega-research.apps.chrono-ai.fun/papers/bohac-2025-qram-count-statistic-insufficiency?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Resolving Bohac's plus-count sufficiency question for exact-weight QRAM discrimination. Mathesis, version 3. https://doi.org/10.5281/zenodo.24695148

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Proposition (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d3e7a2a33969395472b916b63bf7f8227802f45f/D5/S3/Quantum/Tomography/QramCountStatisticInsufficiency.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d3e7a2a33969395472b916b63bf7f8227802f45f/D5/S3/Quantum/Tomography/QramCountStatisticInsufficiency.lean) | No public receipt |

## Contributions

Original authors are listed above. Formalization contributors and attribution are retained in `formalization/nodes.json`; repository pull requests do not confer verification or credit. Submit formalization attempts through the Mathesis attempt path described in [CONTRIBUTING.md](CONTRIBUTING.md).
