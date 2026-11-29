# Claims and evidence

| Claim | Scope | Evidence |
|---|---|---|
| The nilpotence class fails closure under cones; a second endomorphism witnesses the bilateral variant. | Proved (internally reviewed) | [Paper](paper/main.pdf), [independent reconstruction](audits/REFEREE.md) |
| nonvanishing linear coefficient of the falling factorial modulo t² for every positive exponent | Supporting lemma, Lean checked | [Lean source](formalization/Supporting.lean) |
| 5,050 factor multiplications; 100 exact reductions modulo t² | Computational diagnostic | [Python](verification/check.py) |

Huang and Vashaw used translation in a crossed product to study spectra. The fixed morphism and the extension detecting its simple zero answer Miller’s Remark 10.2. The bounded search found no prior explicit counterexample in this scope.
