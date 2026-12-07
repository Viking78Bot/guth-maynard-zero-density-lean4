import OMAReductions.R_DensityHypothesis_guth_maynard_zero_density_R1_H2_R3

/-!
# Proof of `DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H2`

Monotonicity of `DensityHypothesis.zetaZeroCount` at height `T = 2` for `4 / 5 ≤ σ ≤ 1`:
shrinking the real-part strip `[σ, 1] ⊆ [4 / 5, 1]` yields a subset of the finite zero
support of `riemannZeta` in `[4 / 5, 1] × (0, 2]`, so summing multiplicities `analyticOrderNatAt`
gives `zetaZeroCount σ 2 ≤ zetaZeroCount (4 / 5) 2`.
-/

open DensityHypothesis

private lemma finite_zero_support_box {S : Set ℂ} {σ T : ℝ}
    (hS : S ⊆ {z : ℂ | σ ≤ z.re ∧ z.re ≤ 1 ∧ 0 < z.im ∧ z.im ≤ T}) :
    (S ∩ Function.support (analyticOrderNatAt riemannZeta)).Finite :=
  (zetaZeroSet_finite σ T).subset fun z hz => by
    have hh := hS hz.1
    have hzero : riemannZeta z = 0 := by
      by_contra hn
      exact hz.2 (Complex.analyticOrderNatAt_eq_zero_of_ne_zero hn)
    exact ⟨hh.1, hh.2.1, hh.2.2.1, hh.2.2.2, hzero⟩

theorem OMA.solution :
    OMA.R_DensityHypothesis_guth_maynard_zero_density_R1_H2_R3.H2 := by
  intro σ hσ0 _hσ1
  let A : Set ℂ := {z : ℂ | σ ≤ z.re ∧ z.re ≤ 1 ∧ 0 < z.im ∧ z.im ≤ 2}
  let B : Set ℂ := {z : ℂ | (4 / 5 : ℝ) ≤ z.re ∧ z.re ≤ 1 ∧ 0 < z.im ∧ z.im ≤ 2}
  have hAB : A ⊆ B := fun z hz => ⟨hσ0.trans hz.1, hz.2.1, hz.2.2.1, hz.2.2.2⟩
  have hB : (B ∩ Function.support (analyticOrderNatAt riemannZeta)).Finite :=
    finite_zero_support_box (σ := 4 / 5) (T := 2) (S := B) Set.Subset.rfl
  have hA : (A ∩ Function.support (analyticOrderNatAt riemannZeta)).Finite :=
    finite_zero_support_box hAB
  change Complex.zeroCountOn riemannZeta A ≤ Complex.zeroCountOn riemannZeta B
  unfold Complex.zeroCountOn
  rw [finsum_mem_eq_sum _ hA, finsum_mem_eq_sum _ hB]
  apply Finset.sum_le_sum_of_subset
  intro z hz
  rw [Set.Finite.mem_toFinset] at hz ⊢
  exact ⟨hAB hz.1, hz.2⟩
