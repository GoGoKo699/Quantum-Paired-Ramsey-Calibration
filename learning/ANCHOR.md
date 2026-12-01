# Educational anchor

Shelby Kimmel, Guang Hao Low, and Theodore J. Yoder, *Robust Calibration of a Universal Single-Qubit Gate-Set via Robust Phase Estimation*, Phys. Rev. A **92**, 062315 (2015). Use the open full text of [arXiv:1502.02677v3](https://arxiv.org/abs/1502.02677v3), dated 21 October 2021, which includes the errata at the beginning. The [journal article](https://doi.org/10.1103/PhysRevA.92.062315) and [published erratum](https://doi.org/10.1103/PhysRevA.104.069901) record the publication and correction.

| Read | What to take from it |
| --- | --- |
| Section I, Theorem 1.1 and Eqs. (I.1)–(I.3) | Read the experimental promises before the scaling claim. The two experiment families expose the cosine and sine of the same accumulated angle with bounded additive probability errors. |
| Section III.A, Eq. (III.1) | Follow how repeated applications of a single-qubit rotation amplify its unknown angle and how the two analysis settings read out different quadratures. |
| Opening errata and Section V.A, Theorem V.1 and the construction following Eqs. (V.1)–(V.2) | Read the increasing sequence lengths and the way short sequences resolve longer-sequence aliases. The opening correction changes the relevant stage tolerance from $`\pi/(2k_j)`$ to $`\pi/(3k_j)`$ and supersedes the original constant analysis. |

For the additive-error proof, the correction points to Appendix B of Russo *et al.*, [Phys. Rev. A **103**, 042609](https://doi.org/10.1103/PhysRevA.103.042609). Kimmel, Low and Yoder provide the educational treatment of single-qubit angle amplification and scale selection. The paired experiment, causal nuisance model and finite-depth guarantee are developed in the [project bridge](ANCHOR_BRIDGE.md) and the [scientific model](../science/model.md).
