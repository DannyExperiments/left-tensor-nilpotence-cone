# Q3701: the left tensor-nilpotent objects need not be triangulated

**Source.** Sam K. Miller, *On functoriality and the tensor product property in noncommutative tensor-triangular geometry*, arXiv:2505.01899v3 (9 September 2025), Remark 10.2, printed and PDF p. 25. The author asks for cases where “the collection in question is not a triangulated subcategory.” [Exact source page](https://arxiv.org/pdf/2505.01899v3#page=25). Here the collection consists of the objects Z such that f^{⊗n}⊗id_Z=0 for some n≥1, for a fixed morphism f in an essentially small monoidal triangulated category. We give a counterexample, even with f an endomorphism of a tensor-invertible object.

## Category and triangle

Set R=ℚ[t] and σ(t)=t+1. Let K be the full subcategory of D(R⊗_ℚ R^op) consisting of complexes whose restrictions to left and right R-modules are both perfect. Its product is ⊗^L_R with unit the diagonal bimodule R. This subcategory is closed under shifts and triangles and contains the unit. For tensor closure, to test right perfection of M⊗^L_R N one can forget the left action on M and compute with a bounded finite-projective right R-complex representing M; each term tensored with N is a direct summand of a finite sum of copies of N as right modules. To test left perfection one instead forgets the right action on N and uses the corresponding left-projective resolution. The resulting finite filtrations prove perfection. The ambient derived tensor is associative and exact in each variable. Finally, objects of K have only finitely many nonzero cohomology groups, each finitely generated over R on the left and hence over R⊗_ℚ R^op=ℚ[t,u]. Such objects form an essentially small category: they are finite iterated extensions of shifts of finitely generated modules over that fixed ring, with a set of isomorphism classes at each finite step.

Let X={}_1R_σ be the bimodule with its usual left action and right action r·s=rσ(s). Both restrictions are free of rank one, and twisting by σ^{-1} gives its tensor inverse. Let f:X→X be multiplication by t+1. It is bimodule-linear. Regard A=R/(t) and B=R/(t²) as diagonal bimodules. Both restrictions are perfect via the length-one free resolutions given by t or t², respectively. The exact sequence
```
0 → A --(1 ↦ t)→ B --(quotient)→ A → 0
```
gives a distinguished triangle A→B→A→A[1] in K.

## Tensor powers

All twists X^{⊗n} are right-free, so the relevant derived tensors may be computed as ordinary tensors. The identification
```
{}_1R_{σ^a} ⊗_R {}_1R_{σ^b} → {}_1R_{σ^{a+b}},
r ⊗ s ↦ r σ^a(s)
```
is well-defined, bimodule-linear, and has inverse r↦r⊗1. Consequently f^{⊗n} on {}_1R_{σ^n} multiplies by ∏_{j=1}^n(t+j). For Z a diagonal bimodule used in the triangle, the underlying right R-module of {}_1R_{σ^n}⊗_R Z is identified with Z by r⊗z↦σ^{-n}(r)z, inverse z↦1⊗z. Under this identification the induced multiplication is by
```
P_n(t) = σ^{-n}(∏_{j=1}^n(t+j)) = ∏_{j=0}^{n-1}(t−j).
```
For A it vanishes already at n=1, as an actual bimodule map. For B,
```
P_n(t) ≡ (−1)^{n−1}(n−1)! t mod t²
```
is nonzero for every n≥1 over ℚ. The tensor map on B is therefore nonzero on degree-zero cohomology and hence in K. Both outer terms of the triangle belong to N_f and the middle term does not. Equivalently, rotating yields a map A[−1]→A between members of N_f whose cone B is not a member. This disproves the universal triangulatedness claim.

## Source and prior-art check (29 November 2026)

The [arXiv record](https://arxiv.org/abs/2505.01899) lists v3 as current; the [author's research page](https://www.samkmiller.com/research/) lists the paper as submitted, and title/DOI searches did not locate a separate published or newer edition. The same paper discusses crossed-product categories, which supplies a setting for the twist, but Remark 10.2 explicitly asks for a counterexample; the general construction alone does not exhibit a map or a non-closed triangle. Proposition 10.3 requires a map ξ into the unit with ξ⊗cone(ξ)=0; f above targets the non-unit twist X. One cannot cancel that twist in all tensor powers while treating t+1 as the same scalar at each factor: conjugation translates it. [Balmer (2010), Lemma 2.11 and Theorem 2.15](https://msp.org/agt/2010/10-3/agt-v10-n3-p10-p.pdf) concern nilpotence in the symmetric setup and cannot rule out or supply this example: X⊗A has left support t=−1, whereas A⊗X has left support t=0, so there is no braiding here. Published counterexamples to noncommutative *support tensor-product properties*, checked by title/abstract and their statements, do not ask for failure of closure under cones for this specific collection. Searches for the exact remark, one-sided nilpotence plus cones, and automorphism/twisted-bimodule variants did not locate a documented answer. This is a bounded prior-art check, not a certification of priority or peer review.
