# Failure of cone closure for left tensor-nilpotence

[![Repository verification](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/left-tensor-nilpotence-cone/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24653039-blue)](https://doi.org/10.5281/zenodo.24653039)

Can the objects on which a fixed morphism is left tensor-nilpotent fail to form a triangulated subcategory? **Yes.** In a distinguished triangle with end terms both equal to Q[t]/(t), a power of the morphism vanishes on either end. Every tensor power acts nontrivially on the middle term Q[t]/(t²).

The twist t ↦ t+1 moves a scalar at each tensor step. The resulting product has exactly one factor t, hence a simple zero at the origin for every positive tensor exponent.

[Paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2505.01899v3#page=25) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Animated proof diagram](figures/guide.gif)

[Download the interactive diagram](figures/guide.html) and open it locally to rotate the view.

## Prior work and verification

Huang and Vashaw used translation in a crossed product to study spectra. The fixed morphism and the extension detecting its simple zero answer Miller’s Remark 10.2. The bounded search found no prior explicit counterexample in this scope.

Internally reviewed, not peer reviewed. The partial Lean check proves nonvanishing linear coefficient of the falling factorial modulo t² for every positive exponent. [Reproduction instructions](REPRODUCIBILITY.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
