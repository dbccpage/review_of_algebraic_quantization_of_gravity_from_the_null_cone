/-!
# Bounded formal checks for Chandrasekaran (2026) "An algebraic quantization of gravity from the null cone"

Core Lean 4 only (no Mathlib, no sorry, no custom axioms, no Classical.choice, no native_decide).
Every theorem operates on finite or elementary algebraic carriers, with names matched to actual Lean types:
1. `weighted_cauchy_schwarz` & `cauchy_schwarz_area_clock_bound`: discrete weighted Cauchy-Schwarz over `List (Nat × Nat)` and conditional scalar `Nat` implication for (5.21a)-(5.21d).
2. `sen_log_coefficient_and_fn23_consistency`: exact cleared-denominator integer arithmetic encoding `106/45`, `257/302`, `257/347`, and `q^2 < x^2 < q` for (5.67c)-(5.69) and Footnote 23 (5.61).
3. `cycle_variance_bound_and_sign_obstruction`: conditional scalar `Nat`/`Int` implication for (D.24)-(D.25) and the sign step in (5.38).
4. `zero_point_angular_sum_diverges`: angular multiplicity sum `(L+1)^2 - 4` grows without bound when multiplied by a uniform positive `c : Nat`.
5. `second_arg_invariant_pred_unbounded_and_penalty_bound`, `two_cutoff_mode_cost_bounds`, `infinite_mean_finite_cutoff_mass`, `spectral_markov_rank_bound`, `spectral_markov_rank_bound_le`: second-argument-invariant predicate lemma + `(l-1)(l+2) <= Qmax -> l <= Qmax + 1`, two-cutoff mode-cost bounds, infinite-mean finite-spectral-mass identity `sumPow2Down N + 1 = 2^N`, and finite-dimensional spectral Markov rank bound `m * Λ <= Λ * R + m * E`.
6. `given_rank_one_projector_sandwich` & `rank_one_projector_idempotent_of_unit`: conditional rank-one sandwich identity on `Fin n -> Int` assuming the rank-one formula, plus idempotence `P0 (P0 x) = P0 x` from `dotInt v0 v0 = 1`.
7. `nat_prefix_sum_unbounded_iff_neg_mul_unbounded_below`, `disjoint_product_l1_sum_factorizes`, `disjoint_cut_paired_zero_vs_neg_subset`: true `iff` between unbounded `Nat` prefix sums and negative-multiplied unboundedness below, factored `L1` product sum `∑|w_i c_a| = (∑ w_i)(∑ |c_a|)`, and paired-zero vs `-N` negative-subset witness.
8. `int_additive_defect_vanishes_iff_zero`, `gram_orthogonal_residual_iff_in_span`, `gram_example_schur_witness`: integer additive-defect equivalence `(sum_prod + delta) - sum_prod = 0 ↔ delta = 0`, orthogonal projection residual iff-in-span over `Fin d -> Int`, and exact `6×6` integer Schur residual witness from `records/gram_example.json`.
-/

namespace NullConeAudit

/-! ## 1. Weighted Cauchy-Schwarz and the area-clock bound (5.21a)-(5.21d) -/

def sumW : List (Nat × Nat) → Nat
  | [] => 0
  | (w, _) :: xs => w + sumW xs

def sumWR : List (Nat × Nat) → Nat
  | [] => 0
  | (w, r) :: xs => w * r + sumWR xs

def sumWR2 : List (Nat × Nat) → Nat
  | [] => 0
  | (w, r) :: xs => w * r * r + sumWR2 xs

theorem two_mul_le_sq_add_sq_of_le {a b : Nat} (h : a ≤ b) : 2 * a * b ≤ a * a + b * b := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  have hL : 2 * a * (a + d) = 2 * (a * a) + 2 * (a * d) := by
    rw [Nat.mul_add, Nat.mul_assoc 2 a a, Nat.mul_assoc 2 a d]
  have hR : a * a + (a + d) * (a + d) = 2 * (a * a) + 2 * (a * d) + d * d := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hda : d * a = a * d := Nat.mul_comm d a
    omega
  rw [hL, hR]
  omega

theorem two_mul_le_sq_add_sq (a b : Nat) : 2 * a * b ≤ a * a + b * b := by
  cases Nat.le_total a b with
  | inl h => exact two_mul_le_sq_add_sq_of_le h
  | inr h =>
    have h1 := two_mul_le_sq_add_sq_of_le h
    have hc : 2 * b * a = 2 * a * b := by rw [Nat.mul_assoc, Nat.mul_comm b a, ← Nat.mul_assoc]
    omega

theorem cross_le (r : Nat) : ∀ xs : List (Nat × Nat),
    2 * r * sumWR xs ≤ sumWR2 xs + r * r * sumW xs
  | [] => by simp [sumWR, sumWR2, sumW]
  | (w, r0) :: xs => by
    have ih := cross_le r xs
    have hpt : 2 * r * (w * r0) ≤ w * r0 * r0 + r * r * w := by
      have hsq := two_mul_le_sq_add_sq r r0
      have hmul : w * (2 * r * r0) ≤ w * (r * r + r0 * r0) := Nat.mul_le_mul_left w hsq
      have h1 : 2 * r * (w * r0) = w * (2 * r * r0) := Nat.mul_left_comm (2 * r) w r0
      have h2 : w * r0 * r0 + r * r * w = w * (r * r + r0 * r0) := by
        rw [Nat.mul_assoc w r0 r0, Nat.mul_comm (r * r) w, ← Nat.mul_add w (r0 * r0) (r * r),
            Nat.add_comm (r0 * r0) (r * r)]
      rw [h1, h2]
      exact hmul
    simp only [sumWR, sumWR2, sumW]
    have hmuladd : 2 * r * (w * r0 + sumWR xs) = 2 * r * (w * r0) + 2 * r * sumWR xs :=
      Nat.mul_add (2 * r) (w * r0) (sumWR xs)
    have hradd : r * r * (w + sumW xs) = r * r * w + r * r * sumW xs :=
      Nat.mul_add (r * r) w (sumW xs)
    rw [hmuladd, hradd]
    omega

/-- Discrete weighted Cauchy-Schwarz inequality over finite `List (Nat × Nat)`. -/
theorem weighted_cauchy_schwarz : ∀ xs : List (Nat × Nat),
    sumWR xs * sumWR xs ≤ sumW xs * sumWR2 xs
  | [] => by simp [sumWR, sumW, sumWR2]
  | (w, r) :: xs => by
    have ih := weighted_cauchy_schwarz xs
    have hc := cross_le r xs
    have hc' : 2 * (w * r) * sumWR xs ≤ w * sumWR2 xs + w * r * r * sumW xs := by
      have hmul := Nat.mul_le_mul_left w hc
      have h1 : 2 * (w * r) * sumWR xs = w * (2 * r * sumWR xs) := by
        rw [Nat.mul_assoc 2 (w * r) (sumWR xs), Nat.mul_assoc w r (sumWR xs),
            Nat.mul_left_comm 2 w (r * sumWR xs), Nat.mul_assoc 2 r (sumWR xs)]
      have h2 : w * sumWR2 xs + w * r * r * sumW xs = w * (sumWR2 xs + r * r * sumW xs) := by
        rw [Nat.mul_add, Nat.mul_assoc w r r, Nat.mul_assoc w (r * r) (sumW xs)]
      rw [h1, h2]
      exact hmul
    simp only [sumWR, sumW, sumWR2]
    have hL : (w * r + sumWR xs) * (w * r + sumWR xs) =
        (w * r) * (w * r) + 2 * (w * r) * sumWR xs + sumWR xs * sumWR xs := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have d2 : (w * r) * sumWR xs + sumWR xs * (w * r) = 2 * (w * r) * sumWR xs := by
        rw [Nat.mul_comm (sumWR xs) (w * r), ← Nat.two_mul ((w * r) * sumWR xs), ← Nat.mul_assoc 2 (w * r) (sumWR xs)]
      omega
    have hR : (w + sumW xs) * (w * r * r + sumWR2 xs) =
        (w * r) * (w * r) + (w * sumWR2 xs + w * r * r * sumW xs) + sumW xs * sumWR2 xs := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have d2 : w * (w * r * r) = (w * r) * (w * r) := by
        calc
          w * (w * r * r) = w * (w * (r * r)) := by rw [Nat.mul_assoc w r r]
          _ = w * (r * (w * r)) := by rw [Nat.mul_left_comm w r r]
          _ = (w * r) * (w * r) := by rw [← Nat.mul_assoc w r (w * r)]
      have d3 : sumW xs * (w * r * r) = w * r * r * sumW xs := Nat.mul_comm (sumW xs) (w * r * r)
      omega
    rw [hL, hR]
    omega

/-- Conditional scalar `Nat` implication encoding (5.21a)-(5.21d):
given `oneMinusEps * A ≤ u * a_val`, `a_val^2 ≤ C4pi * A`, `u ≤ l`, and `0 < A`,
deduces `oneMinusEps^2 * A ≤ C4pi * l^2` (does not derive operator premises). -/
theorem cauchy_schwarz_area_clock_bound
    (oneMinusEps A u a_val C4pi l : Nat) (hA : 0 < A)
    (hclock : oneMinusEps * A ≤ u * a_val)
    (hcs : a_val * a_val ≤ C4pi * A)
    (hcut : u ≤ l) :
    oneMinusEps * oneMinusEps * A ≤ C4pi * l * l := by
  have h1 : (oneMinusEps * A) * (oneMinusEps * A) ≤ (u * a_val) * (u * a_val) :=
    Nat.mul_le_mul hclock hclock
  have h2 : (u * a_val) * (u * a_val) ≤ (l * l) * (C4pi * A) := by
    have hu : u * u ≤ l * l := Nat.mul_le_mul hcut hcut
    have ha : (u * a_val) * (u * a_val) = (u * u) * (a_val * a_val) := by
      rw [Nat.mul_assoc u a_val (u * a_val), Nat.mul_left_comm a_val u a_val, ← Nat.mul_assoc]
    rw [ha]
    exact Nat.mul_le_mul hu hcs
  have h3 : (oneMinusEps * oneMinusEps * A) * A ≤ (C4pi * l * l) * A := by
    have hL : (oneMinusEps * A) * (oneMinusEps * A) = (oneMinusEps * oneMinusEps * A) * A := by
      rw [Nat.mul_assoc oneMinusEps A (oneMinusEps * A), Nat.mul_left_comm A oneMinusEps A,
          ← Nat.mul_assoc, ← Nat.mul_assoc]
    have hR : (l * l) * (C4pi * A) = (C4pi * l * l) * A := by
      rw [Nat.mul_comm (l * l) (C4pi * A), Nat.mul_assoc C4pi A (l * l),
          Nat.mul_comm A (l * l), ← Nat.mul_assoc, Nat.mul_assoc C4pi l l]
    rw [← hL, ← hR]
    exact Nat.le_trans h1 h2
  exact Nat.le_of_mul_le_mul_right h3 hA

/-! ## 2. Exact integer arithmetic for Sen's 106/45, q = 257/302, and Footnote 23 -/

/-- Exact cleared-denominator integer identities encoding (5.67c), (5.68), (5.69), and Footnote 23 (5.61). -/
theorem sen_log_coefficient_and_fn23_consistency :
    -- (5.67c): (53 / (45 * 16)) * (64 / 2) = 106 / 45
    (53 * 64) * 45 = 106 * (45 * 16 * 2) ∧
    -- (5.68): alpha = 106/45 + 1/2 = 257/90, and q / (1 - q) = 2 * alpha = 257/45 iff q = 257/302
    (106 * 2 + 45 = 257 ∧ 257 * 45 = 257 * (302 - 257)) ∧
    -- (5.69): q / (2*(1 - q)) - 1/2 = 106/45
    257 * 45 - 45 * 45 = 106 * (2 * 45) ∧
    -- Footnote 23 (5.61): at x^2 = 257/347, 2*x^2/(1+x^2) = 257/302 and x^2/(1-x^2) = 257/90
    (2 * 257 * 302 = 257 * (347 + 257) ∧ 257 * 90 = 257 * (347 - 257)) ∧
    -- Ordering q^2 < x^2 < q at x^2 = 257/347, q = 257/302
    (257 * 257 * 347 < 257 * 302 * 302 ∧ 257 * 302 < 257 * 347) := by
  decide

/-! ## 3. Cycle-averaging scalar variance bound (D.24)-(D.25) and sign step (5.38) -/

/-- Conditional scalar `Nat`/`Int` implication for (D.25) variance averaging and the sign step `Z_P <= 0 < Z -> Z <= Z - Z_P`. -/
theorem cycle_variance_bound_and_sign_obstruction
    (m r k_out n_in delta_sq s_star_sq : Nat)
    (_hm : 0 < m)
    (hcyc : k_out * r ≤ k_out + n_in) :
    r * m * (n_in * delta_sq + k_out * s_star_sq) ≤
      m * (k_out + n_in) * (r * delta_sq + s_star_sq) ∧
    (∀ Z_P Z : Int, Z_P ≤ 0 → 0 < Z → Z ≤ Z - Z_P) := by
  refine ⟨?_, ?_⟩
  · have h1 : n_in ≤ k_out + n_in := Nat.le_add_left n_in k_out
    have h2 : r * (n_in * delta_sq) ≤ (k_out + n_in) * (r * delta_sq) := by
      have hn : r * n_in ≤ r * (k_out + n_in) := Nat.mul_le_mul_left r h1
      have hnd : (r * n_in) * delta_sq ≤ (r * (k_out + n_in)) * delta_sq :=
        Nat.mul_le_mul_right delta_sq hn
      rw [Nat.mul_assoc r n_in delta_sq] at hnd
      rw [Nat.mul_comm r (k_out + n_in), Nat.mul_assoc (k_out + n_in) r delta_sq] at hnd
      exact hnd
    have h3 : r * (k_out * s_star_sq) ≤ (k_out + n_in) * s_star_sq := by
      have hc : r * k_out ≤ k_out + n_in := by rw [Nat.mul_comm r k_out]; exact hcyc
      have hcs : (r * k_out) * s_star_sq ≤ (k_out + n_in) * s_star_sq :=
        Nat.mul_le_mul_right s_star_sq hc
      rw [Nat.mul_assoc r k_out s_star_sq] at hcs
      exact hcs
    have hsum : r * (n_in * delta_sq + k_out * s_star_sq) ≤
        (k_out + n_in) * (r * delta_sq + s_star_sq) := by
      rw [Nat.mul_add r, Nat.mul_add (k_out + n_in)]
      exact Nat.add_le_add h2 h3
    have hmul := Nat.mul_le_mul_left m hsum
    have hL : r * m * (n_in * delta_sq + k_out * s_star_sq) =
        m * (r * (n_in * delta_sq + k_out * s_star_sq)) := by
      rw [Nat.mul_comm r m, Nat.mul_assoc m r (n_in * delta_sq + k_out * s_star_sq)]
    have hR : m * (k_out + n_in) * (r * delta_sq + s_star_sq) =
        m * ((k_out + n_in) * (r * delta_sq + s_star_sq)) :=
      Nat.mul_assoc m (k_out + n_in) (r * delta_sq + s_star_sq)
    rw [hL, hR]
    exact hmul
  · intro Z_P Z _ _
    omega

/-! ## 4. Sum of tensor-harmonic multiplicities (2l+1) diverges as L -> infty -/

def angularMultSum : Nat → Nat
  | 0 => 0
  | 1 => 0
  | n + 2 => angularMultSum (n + 1) + (2 * (n + 2) + 1)

theorem angularMultSum_closed : ∀ L : Nat, 1 ≤ L → angularMultSum L + 4 = (L + 1) * (L + 1)
  | 0, h => by omega
  | 1, _ => by simp [angularMultSum]
  | n + 2, _ => by
    have ih := angularMultSum_closed (n + 1) (by omega)
    simp only [angularMultSum]
    have hexp : (n + 2 + 1) * (n + 2 + 1) = (n + 1 + 1) * (n + 1 + 1) + 2 * (n + 2) + 1 := by
      have ha : n + 2 + 1 = (n + 1 + 1) + 1 := by omega
      rw [ha, Nat.add_mul, Nat.mul_add]
      omega
    omega

/-- Assuming a uniform positive `c : Nat` per mode, `c * angularMultSum L` exceeds any bound `M`.
Does not prove that the nonlinear shear operator has a uniform positive per-mode coefficient. -/
theorem zero_point_angular_sum_diverges (c M : Nat) (hc : 0 < c) :
    ∃ L : Nat, 2 ≤ L ∧ M < c * angularMultSum L := by
  refine ⟨M + 3, by omega, ?_⟩
  have hclosed := angularMultSum_closed (M + 3) (by omega)
  have hsq : (M + 4) * (M + 4) = M * M + 8 * M + 16 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    omega
  have hge : M + 1 ≤ angularMultSum (M + 3) := by
    have hm : M + 4 = M + 3 + 1 := by omega
    rw [← hm, hsq] at hclosed
    omega
  have h1 : M + 1 ≤ c * (M + 1) := Nat.le_mul_of_pos_left (M + 1) hc
  have h2 : c * (M + 1) ≤ c * angularMultSum (M + 3) := Nat.mul_le_mul_left c hge
  omega

/-! ## 5. Clock vs transverse-focusing mode bounds, infinite-mean witness, and spectral Markov bound -/

/-- Any predicate `P : Nat × Nat → Prop` assumed invariant in its second argument remains true at
arbitrarily large second-argument labels, whereas `(l - 1) * (l + 2) ≤ Qmax` forces `l ≤ Qmax + 1`. -/
theorem second_arg_invariant_pred_unbounded_and_penalty_bound
    (P : Nat × Nat → Prop)
    (hblind : ∀ k l1 l2 : Nat, P (k, l1) ↔ P (k, l2))
    (k0 : Nat) (hk0 : P (k0, 0)) :
    (∀ N : Nat, ∃ l : Nat, N ≤ l ∧ P (k0, l)) ∧
    (∀ Qmax k l : Nat, (P (k, l) ∧ (l - 1) * (l + 2) ≤ Qmax) → l ≤ Qmax + 1) := by
  refine ⟨?_, ?_⟩
  · intro N
    exact ⟨N, Nat.le_refl N, (hblind k0 0 N).mp hk0⟩
  · intro Qmax k l ⟨_, hpen⟩
    cases l with
    | zero => omega
    | succ m =>
      cases m with
      | zero => omega
      | succ p =>
        have h1 : p + 1 ≤ (p + 1) * (p + 4) := Nat.le_mul_of_pos_right (p + 1) (by omega)
        have h2 : (p + 2 - 1) * (p + 2 + 2) = (p + 1) * (p + 4) := by
          have hs1 : p + 2 - 1 = p + 1 := by omega
          have hs2 : p + 2 + 2 = p + 4 := by omega
          rw [hs1, hs2]
        rw [h2] at hpen
        omega

/-- Two-cutoff toy mode-cost bound: imposing `k + l*(l+1)/k ≤ B` (cleared as `k*k + l*(l+1) ≤ B*k`
for `k > 0`) forces both `k ≤ B` and `l*(l+1) ≤ B*B`. -/
theorem two_cutoff_mode_cost_bounds (k l B : Nat) (hk : 0 < k)
    (hcost : k * k + l * (l + 1) ≤ B * k) :
    k ≤ B ∧ l * (l + 1) ≤ B * B := by
  have hk2 : k * k ≤ B * k := Nat.le_trans (Nat.le_add_right _ _) hcost
  have hkB : k ≤ B := Nat.le_of_mul_le_mul_right hk2 hk
  have hl1 : l * (l + 1) ≤ B * k := Nat.le_trans (Nat.le_add_left _ _) hcost
  have hl2 : B * k ≤ B * B := Nat.mul_le_mul_left B hkB
  exact ⟨hkB, Nat.le_trans hl1 hl2⟩

def sumPow2Down : Nat → Nat
  | 0 => 0
  | n + 1 => 2 * sumPow2Down n + 1

/-- Finite-cutoff spectral mass witness for `T e_k = 2^k e_k`, `|psi_k|^2 = 2^{-k}`:
`sumPow2Down N = ∑_{k=1}^N 2^{N-k}` satisfies `sumPow2Down N + 1 = 2^N`, so finite-cutoff
probability `1 - 2^{-N}` approaches `1` despite divergent expectation. -/
theorem infinite_mean_finite_cutoff_mass (N : Nat) :
    sumPow2Down N + 1 = 2 ^ N := by
  induction N with
  | zero => simp [sumPow2Down]
  | succ n ih =>
    simp only [sumPow2Down]
    have hpow : 2 ^ (n + 1) = 2 * 2 ^ n := by
      rw [Nat.pow_succ, Nat.mul_comm]
    omega

/-! ### Finite `Fin n → Int` linear algebra and spectral Markov rank bound -/

def sumListInt {α : Type} (f : α → Int) (l : List α) : Int :=
  l.foldl (fun acc x => acc + f x) 0

def sumFinInt {m : Nat} (f : Fin m → Int) : Int :=
  sumListInt f (List.finRange m)

def dotInt {n : Nat} (u v : Fin n → Int) : Int :=
  sumFinInt (fun i => u i * v i)

def scaleVec {n : Nat} (c : Int) (v : Fin n → Int) : Fin n → Int :=
  fun i => c * v i

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← heq]
    exact Int.mul_nonneg hneg hneg

theorem foldl_add_acc {α : Type} (f : α → Int) : ∀ (l : List α) (a : Int),
    l.foldl (fun acc x => acc + f x) a = a + l.foldl (fun acc x => acc + f x) 0
  | [], a => by simp
  | x :: xs, a => by
    simp only [List.foldl_cons, Int.zero_add]
    rw [foldl_add_acc f xs (a + f x), foldl_add_acc f xs (f x)]
    omega

theorem sumListInt_nil {α : Type} (f : α → Int) : sumListInt f [] = 0 := rfl

theorem sumListInt_cons {α : Type} (f : α → Int) (x : α) (xs : List α) :
    sumListInt f (x :: xs) = f x + sumListInt f xs := by
  unfold sumListInt
  simp only [List.foldl_cons, Int.zero_add]
  exact foldl_add_acc f xs (f x)

theorem sumListInt_add {α : Type} (f g : α → Int) : ∀ (l : List α),
    sumListInt (fun x => f x + g x) l = sumListInt f l + sumListInt g l
  | [] => by simp [sumListInt_nil]
  | x :: xs => by
    rw [sumListInt_cons, sumListInt_cons, sumListInt_cons, sumListInt_add f g xs]
    omega

theorem sumFinInt_add {m : Nat} (f g : Fin m → Int) :
    sumFinInt (fun i => f i + g i) = sumFinInt f + sumFinInt g :=
  sumListInt_add f g (List.finRange m)

theorem sumListInt_sub {α : Type} (f g : α → Int) : ∀ (l : List α),
    sumListInt (fun x => f x - g x) l = sumListInt f l - sumListInt g l
  | [] => by simp [sumListInt_nil]
  | x :: xs => by
    rw [sumListInt_cons, sumListInt_cons, sumListInt_cons, sumListInt_sub f g xs]
    omega

theorem sumFinInt_sub {m : Nat} (f g : Fin m → Int) :
    sumFinInt (fun i => f i - g i) = sumFinInt f - sumFinInt g :=
  sumListInt_sub f g (List.finRange m)

theorem sumListInt_mul_left {α : Type} (c : Int) (f : α → Int) : ∀ (l : List α),
    sumListInt (fun x => c * f x) l = c * sumListInt f l
  | [] => by simp [sumListInt_nil]
  | x :: xs => by
    rw [sumListInt_cons, sumListInt_cons, sumListInt_mul_left c f xs, Int.mul_add]

theorem sumFinInt_mul_left {m : Nat} (c : Int) (f : Fin m → Int) :
    sumFinInt (fun i => c * f i) = c * sumFinInt f :=
  sumListInt_mul_left c f (List.finRange m)

theorem sumListInt_mul_right {α : Type} (c : Int) (f : α → Int) : ∀ (l : List α),
    sumListInt (fun x => f x * c) l = sumListInt f l * c
  | [] => by simp [sumListInt_nil]
  | x :: xs => by
    rw [sumListInt_cons, sumListInt_cons, sumListInt_mul_right c f xs, Int.add_mul]

theorem sumFinInt_mul_right {m : Nat} (c : Int) (f : Fin m → Int) :
    sumFinInt (fun i => f i * c) = sumFinInt f * c :=
  sumListInt_mul_right c f (List.finRange m)

theorem sumFinInt_congr {m : Nat} {f g : Fin m → Int} (h : ∀ i, f i = g i) :
    sumFinInt f = sumFinInt g := by
  have hfun : f = g := funext h
  rw [hfun]

theorem sumListInt_le {α : Type} {f g : α → Int} : ∀ (l : List α),
    (∀ x ∈ l, f x ≤ g x) → sumListInt f l ≤ sumListInt g l
  | [], _ => by simp [sumListInt_nil]
  | x :: xs, h => by
    rw [sumListInt_cons, sumListInt_cons]
    have hx : f x ≤ g x := h x (by simp)
    have ih := sumListInt_le xs (fun y hy => h y (by simp [hy]))
    omega

theorem sumFinInt_le {m : Nat} {f g : Fin m → Int} (h : ∀ i, f i ≤ g i) :
    sumFinInt f ≤ sumFinInt g :=
  sumListInt_le (List.finRange m) (fun i _ => h i)

theorem sumListInt_nonneg {α : Type} {f : α → Int} : ∀ (l : List α),
    (∀ x ∈ l, 0 ≤ f x) → 0 ≤ sumListInt f l
  | [], _ => by simp [sumListInt_nil]
  | x :: xs, h => by
    rw [sumListInt_cons]
    have hx : 0 ≤ f x := h x (by simp)
    have ih := sumListInt_nonneg xs (fun y hy => h y (by simp [hy]))
    omega

theorem sumFinInt_nonneg {m : Nat} {f : Fin m → Int} (h : ∀ i, 0 ≤ f i) :
    0 ≤ sumFinInt f :=
  sumListInt_nonneg (List.finRange m) (fun i _ => h i)

theorem sumListInt_const_zero {α : Type} : ∀ (l : List α),
    sumListInt (fun _ => (0 : Int)) l = 0
  | [] => by simp [sumListInt_nil]
  | _ :: xs => by
    rw [sumListInt_cons, sumListInt_const_zero xs]
    omega

theorem sumFinInt_zero {m : Nat} : sumFinInt (fun _ : Fin m => (0 : Int)) = 0 :=
  sumListInt_const_zero (List.finRange m)

theorem sumListInt_const {α : Type} (c : Int) : ∀ (l : List α),
    sumListInt (fun _ => c) l = (l.length : Int) * c
  | [] => by simp [sumListInt_nil]
  | _ :: xs => by
    have hone : ((1 : Nat) : Int) = 1 := rfl
    rw [sumListInt_cons, sumListInt_const c xs, List.length_cons, Int.natCast_add,
        hone, Int.add_mul, Int.one_mul]
    omega

theorem sumFinInt_const {m : Nat} (c : Int) :
    sumFinInt (fun _ : Fin m => c) = (m : Int) * c := by
  unfold sumFinInt
  rw [sumListInt_const c (List.finRange m), List.length_finRange]

theorem sumListInt_swap {α β : Type} (f : α → β → Int) : ∀ (la : List α) (lb : List β),
    sumListInt (fun a => sumListInt (fun b => f a b) lb) la =
      sumListInt (fun b => sumListInt (fun a => f a b) la) lb
  | [], lb => by
    rw [sumListInt_nil]
    have hz : sumListInt (fun b => sumListInt (fun a => f a b) []) lb =
        sumListInt (fun _ => (0 : Int)) lb := by
      congr 1
    rw [hz, sumListInt_const_zero]
  | a :: as, lb => by
    rw [sumListInt_cons, sumListInt_swap f as lb]
    have hsplit : sumListInt (fun b => sumListInt (fun x => f x b) (a :: as)) lb =
        sumListInt (fun b => f a b + sumListInt (fun x => f x b) as) lb := by
      congr 1
      funext b
      exact sumListInt_cons (fun x => f x b) a as
    rw [hsplit, sumListInt_add]

theorem sumFinInt_swap {m n : Nat} (f : Fin m → Fin n → Int) :
    sumFinInt (fun i => sumFinInt (fun j => f i j)) =
      sumFinInt (fun j => sumFinInt (fun i => f i j)) :=
  sumListInt_swap f (List.finRange m) (List.finRange n)

theorem sumListInt_eq_zero_of_forall {α : Type} (f : α → Int) : ∀ (l : List α),
    (∀ y ∈ l, f y = 0) → sumListInt f l = 0
  | [], _ => by simp [sumListInt_nil]
  | y :: ys, h => by
    rw [sumListInt_cons, h y (by simp), sumListInt_eq_zero_of_forall f ys (fun z hz => h z (by simp [hz]))]
    omega

theorem sumListInt_eq_single_nodup {α : Type} [DecidableEq α]
    (j : α) (f : α → Int) : ∀ (l : List α), l.Nodup → j ∈ l → (∀ i ∈ l, i ≠ j → f i = 0) →
    sumListInt f l = f j
  | [], _, hj, _ => by simp at hj
  | x :: xs, hnd, hj, hz => by
    rw [sumListInt_cons]
    have hnd_pair := List.nodup_cons.mp hnd
    have hnotmem : x ∉ xs := hnd_pair.1
    have hnd_xs : xs.Nodup := hnd_pair.2
    cases List.mem_cons.mp hj with
    | inl hxj =>
      have hrest : sumListInt f xs = 0 :=
        sumListInt_eq_zero_of_forall f xs (fun y hy => by
          have hyne : y ≠ j := fun heq => hnotmem (hxj ▸ heq ▸ hy)
          exact hz y (by simp [hy]) hyne)
      rw [hxj, hrest]
      omega
    | inr hjxs =>
      have hxj : x ≠ j := fun h => hnotmem (h ▸ hjxs)
      have hfx : f x = 0 := hz x (by simp) hxj
      have ih := sumListInt_eq_single_nodup j f xs hnd_xs hjxs (fun i hi => hz i (by simp [hi]))
      omega

theorem sumFinInt_eq_single {m : Nat} (j : Fin m) (f : Fin m → Int)
    (hz : ∀ i, i ≠ j → f i = 0) :
    sumFinInt f = f j :=
  sumListInt_eq_single_nodup j f (List.finRange m) (List.nodup_finRange m) (List.mem_finRange j)
    (fun i _ hi => hz i hi)

theorem dotInt_comm {n : Nat} (u v : Fin n → Int) : dotInt u v = dotInt v u := by
  unfold dotInt
  exact sumFinInt_congr (fun i => Int.mul_comm (u i) (v i))

theorem dotInt_add_left {n : Nat} (u1 u2 v : Fin n → Int) :
    dotInt (fun i => u1 i + u2 i) v = dotInt u1 v + dotInt u2 v := by
  unfold dotInt
  rw [← sumFinInt_add]
  exact sumFinInt_congr (fun i => Int.add_mul (u1 i) (u2 i) (v i))

theorem dotInt_add_right {n : Nat} (u v1 v2 : Fin n → Int) :
    dotInt u (fun i => v1 i + v2 i) = dotInt u v1 + dotInt u v2 := by
  unfold dotInt
  rw [← sumFinInt_add]
  exact sumFinInt_congr (fun i => Int.mul_add (u i) (v1 i) (v2 i))

theorem dotInt_sub_left {n : Nat} (u1 u2 v : Fin n → Int) :
    dotInt (fun i => u1 i - u2 i) v = dotInt u1 v - dotInt u2 v := by
  unfold dotInt
  rw [← sumFinInt_sub]
  exact sumFinInt_congr (fun i => Int.sub_mul (u1 i) (u2 i) (v i))

theorem dotInt_sub_right {n : Nat} (u v1 v2 : Fin n → Int) :
    dotInt u (fun i => v1 i - v2 i) = dotInt u v1 - dotInt u v2 := by
  unfold dotInt
  rw [← sumFinInt_sub]
  exact sumFinInt_congr (fun i => Int.mul_sub (u i) (v1 i) (v2 i))

theorem dotInt_scale_left {n : Nat} (c : Int) (u v : Fin n → Int) :
    dotInt (scaleVec c u) v = c * dotInt u v := by
  unfold dotInt scaleVec
  rw [← sumFinInt_mul_left]
  exact sumFinInt_congr (fun i => Int.mul_assoc c (u i) (v i))

theorem dotInt_scale_right {n : Nat} (c : Int) (u v : Fin n → Int) :
    dotInt u (scaleVec c v) = c * dotInt u v := by
  rw [dotInt_comm, dotInt_scale_left, dotInt_comm]

theorem dotInt_self_nonneg {n : Nat} (u : Fin n → Int) : 0 ≤ dotInt u u := by
  unfold dotInt
  exact sumFinInt_nonneg (fun i => int_sq_nonneg (u i))

theorem sumListInt_sq_eq_zero_iff {α : Type} (f : α → Int) : ∀ (l : List α),
    sumListInt (fun x => f x * f x) l = 0 ↔ ∀ x ∈ l, f x = 0
  | [] => by simp [sumListInt_nil]
  | x :: xs => by
    rw [sumListInt_cons]
    have h1 : 0 ≤ f x * f x := int_sq_nonneg (f x)
    have h2 : 0 ≤ sumListInt (fun y => f y * f y) xs :=
      sumListInt_nonneg xs (fun y _ => int_sq_nonneg (f y))
    have ih := sumListInt_sq_eq_zero_iff f xs
    constructor
    · intro hsum y hy
      have hx0 : f x * f x = 0 := by omega
      have hxs0 : sumListInt (fun y => f y * f y) xs = 0 := by omega
      cases List.mem_cons.mp hy with
      | inl hyx =>
        subst hyx
        exact Int.mul_eq_zero.mp hx0 |>.elim id id
      | inr hyxs =>
        exact ih.mp hxs0 y hyxs
    · intro hz
      have hfx : f x = 0 := hz x (by simp)
      have hxs0 : sumListInt (fun y => f y * f y) xs = 0 :=
        ih.mpr (fun y hy => hz y (by simp [hy]))
      rw [hfx, hxs0]
      simp

theorem dotInt_self_eq_zero_iff {n : Nat} (u : Fin n → Int) :
    dotInt u u = 0 ↔ ∀ i, u i = 0 := by
  unfold dotInt sumFinInt
  rw [sumListInt_sq_eq_zero_iff u (List.finRange n)]
  exact ⟨fun h i => h i (List.mem_finRange i), fun h i _ => h i⟩

theorem bessel_orth_ineq {n m : Nat} (D : Nat) (hD : 0 < D)
    (e : Fin m → Fin n → Int)
    (hnorm : ∀ i : Fin m, dotInt (e i) (e i) = (D : Int))
    (horth : ∀ i j : Fin m, i ≠ j → dotInt (e i) (e j) = 0)
    (r : Fin n) :
    sumFinInt (fun i : Fin m => e i r * e i r) ≤ (D : Int) := by
  let delta_r : Fin n → Int := fun k => if k = r then (D : Int) else 0
  let proj_r : Fin n → Int := fun k => sumFinInt (fun i : Fin m => e i r * e i k)
  let res : Fin n → Int := fun k => delta_r k - proj_r k
  have hres_nn : 0 ≤ dotInt res res := dotInt_self_nonneg res
  have hdd : dotInt delta_r delta_r = (D : Int) * (D : Int) := by
    unfold dotInt
    have hsingle : sumFinInt (fun k : Fin n => delta_r k * delta_r k) = delta_r r * delta_r r := by
      apply sumFinInt_eq_single r
      intro k hk
      simp [delta_r, hk]
    rw [hsingle]
    simp [delta_r]
  have hdp : dotInt delta_r proj_r = (D : Int) * sumFinInt (fun i : Fin m => e i r * e i r) := by
    unfold dotInt
    have hsingle : sumFinInt (fun k : Fin n => delta_r k * proj_r k) = delta_r r * proj_r r := by
      apply sumFinInt_eq_single r
      intro k hk
      simp [delta_r, hk]
    rw [hsingle]
    simp [delta_r, proj_r]
  have hpp : dotInt proj_r proj_r = (D : Int) * sumFinInt (fun i : Fin m => e i r * e i r) := by
    unfold dotInt
    have hstep1 : sumFinInt (fun k : Fin n => proj_r k * proj_r k) =
        sumFinInt (fun k : Fin n => sumFinInt (fun i : Fin m => (e i r * e i k) * proj_r k)) := by
      apply sumFinInt_congr
      intro k
      dsimp [proj_r]
      rw [sumFinInt_mul_right]
    rw [hstep1, sumFinInt_swap]
    have hstep2 : sumFinInt (fun i : Fin m => sumFinInt (fun k : Fin n => (e i r * e i k) * proj_r k)) =
        sumFinInt (fun i : Fin m => e i r * dotInt (e i) proj_r) := by
      apply sumFinInt_congr
      intro i
      unfold dotInt
      rw [← sumFinInt_mul_left]
      apply sumFinInt_congr
      intro k
      rw [Int.mul_assoc]
    rw [hstep2]
    have hdot : ∀ i : Fin m, dotInt (e i) proj_r = e i r * (D : Int) := by
      intro i
      unfold dotInt
      have hsub : sumFinInt (fun k : Fin n => e i k * proj_r k) =
          sumFinInt (fun k : Fin n => sumFinInt (fun j : Fin m => e i k * (e j r * e j k))) := by
        apply sumFinInt_congr
        intro k
        dsimp [proj_r]
        rw [← sumFinInt_mul_left]
      rw [hsub, sumFinInt_swap]
      have hterm : sumFinInt (fun j : Fin m => sumFinInt (fun k : Fin n => e i k * (e j r * e j k))) =
          sumFinInt (fun j : Fin m => e j r * dotInt (e i) (e j)) := by
        apply sumFinInt_congr
        intro j
        unfold dotInt
        rw [← sumFinInt_mul_left]
        apply sumFinInt_congr
        intro k
        rw [Int.mul_left_comm]
      rw [hterm]
      rw [sumFinInt_eq_single i (fun j => e j r * dotInt (e i) (e j)) (fun j hj => by
        rw [horth i j (Ne.symm hj), Int.mul_zero])]
      rw [hnorm i]
    have hstep3 : sumFinInt (fun i : Fin m => e i r * dotInt (e i) proj_r) =
        (D : Int) * sumFinInt (fun i : Fin m => e i r * e i r) := by
      rw [← sumFinInt_mul_left]
      apply sumFinInt_congr
      intro i
      rw [hdot i, Int.mul_comm (e i r) (D : Int), Int.mul_left_comm (e i r) (D : Int) (e i r)]
    exact hstep3
  have hexp : dotInt res res =
      (D : Int) * (D : Int) - (D : Int) * sumFinInt (fun i : Fin m => e i r * e i r) := by
    change dotInt (fun k => delta_r k - proj_r k) (fun k => delta_r k - proj_r k) = _
    rw [dotInt_sub_left, dotInt_sub_right, dotInt_sub_right, dotInt_comm proj_r delta_r]
    rw [hdd, hdp, hpp]
    omega
  have hdiff : (D : Int) * sumFinInt (fun i : Fin m => e i r * e i r) ≤ (D : Int) * (D : Int) := by
    omega
  have hD_pos : (0 : Int) < (D : Int) := by omega
  exact Int.le_of_mul_le_mul_left hdiff hD_pos

/-- Spectral Markov rank bound on a finite spectral basis `Fin n` with eigenvalues `lam : Fin n → Nat`,
cutoff rank `R ≤ n` (`R ≤ r.val → Λ ≤ lam r`), and `m` orthogonal vectors `e_i` of norm^2 `D > 0`
satisfying `⟨e_i, T e_i⟩ ≤ E * D`:
`m * Λ ≤ Λ * R + m * E` (cleared-denominator form of `R ≥ m * (1 - E / Λ)`). -/
theorem spectral_markov_rank_bound
    {n m : Nat} (R Λ E D : Nat) (hR : R ≤ n) (hD : 0 < D)
    (lam : Fin n → Nat) (hhigh : ∀ r : Fin n, R ≤ r.val → Λ ≤ lam r)
    (e : Fin m → Fin n → Int)
    (hnorm : ∀ i : Fin m, dotInt (e i) (e i) = (D : Int))
    (horth : ∀ i j : Fin m, i ≠ j → dotInt (e i) (e j) = 0)
    (hexp : ∀ i : Fin m,
      sumFinInt (fun r => (lam r : Int) * (e i r * e i r)) ≤ (E : Int) * (D : Int)) :
    m * Λ ≤ Λ * R + m * E := by
  let lowMask : Fin n → Int := fun r => if r.val < R then 1 else 0
  let highMask : Fin n → Int := fun r => if R ≤ r.val then 1 else 0
  have hpart : ∀ r : Fin n, lowMask r + highMask r = 1 := by
    intro r
    dsimp [lowMask, highMask]
    split <;> split <;> omega
  have hper_i : ∀ i : Fin m,
      (Λ : Int) * (D : Int) ≤
        (Λ : Int) * sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r)) +
        (E : Int) * (D : Int) := by
    intro i
    have hsplit : (D : Int) =
        sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r)) +
        sumFinInt (fun r : Fin n => highMask r * (e i r * e i r)) := by
      rw [← hnorm i]
      unfold dotInt
      rw [← sumFinInt_add]
      apply sumFinInt_congr
      intro r
      have hp := hpart r
      have h1 : lowMask r * (e i r * e i r) + highMask r * (e i r * e i r) =
          (lowMask r + highMask r) * (e i r * e i r) := by
        rw [Int.add_mul]
      rw [h1, hp, Int.one_mul]
    have hhigh_le : (Λ : Int) * sumFinInt (fun r : Fin n => highMask r * (e i r * e i r)) ≤
        (E : Int) * (D : Int) := by
      rw [← sumFinInt_mul_left]
      have h1 : sumFinInt (fun r : Fin n => (Λ : Int) * (highMask r * (e i r * e i r))) ≤
          sumFinInt (fun r : Fin n => (lam r : Int) * (e i r * e i r)) := by
        apply sumFinInt_le
        intro r
        have hsq_nn : 0 ≤ e i r * e i r := int_sq_nonneg (e i r)
        dsimp [highMask]
        split
        · rename_i hr
          have hlam := hhigh r hr
          have hlamZ : (Λ : Int) ≤ (lam r : Int) := Int.ofNat_le.mpr hlam
          rw [Int.one_mul]
          exact Int.mul_le_mul_of_nonneg_right hlamZ hsq_nn
        · have hlam_nn : (0 : Int) ≤ (lam r : Int) := Int.natCast_nonneg _
          have hm := Int.mul_nonneg hlam_nn hsq_nn
          simp [Int.zero_mul]
          exact hm
      exact Int.le_trans h1 (hexp i)
    have hmulL : (Λ : Int) * (D : Int) =
        (Λ : Int) * sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r)) +
        (Λ : Int) * sumFinInt (fun r : Fin n => highMask r * (e i r * e i r)) := by
      rw [← Int.mul_add, ← hsplit]
    omega
  have hsum_i :
      (m : Int) * ((Λ : Int) * (D : Int)) ≤
        (Λ : Int) * sumFinInt (fun i : Fin m => sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r))) +
        (m : Int) * ((E : Int) * (D : Int)) := by
    have hlhs : (m : Int) * ((Λ : Int) * (D : Int)) = sumFinInt (fun _ : Fin m => (Λ : Int) * (D : Int)) :=
      (sumFinInt_const _).symm
    have hrhs_e : (m : Int) * ((E : Int) * (D : Int)) = sumFinInt (fun _ : Fin m => (E : Int) * (D : Int)) :=
      (sumFinInt_const _).symm
    rw [hlhs, hrhs_e, ← sumFinInt_mul_left, ← sumFinInt_add]
    exact sumFinInt_le hper_i
  have hbessel_low :
      sumFinInt (fun i : Fin m => sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r))) ≤
        (R : Int) * (D : Int) := by
    rw [sumFinInt_swap]
    have hstep1 :
        sumFinInt (fun r : Fin n => sumFinInt (fun i : Fin m => lowMask r * (e i r * e i r))) ≤
          sumFinInt (fun r : Fin n => lowMask r * (D : Int)) := by
      apply sumFinInt_le
      intro r
      rw [sumFinInt_mul_left]
      dsimp [lowMask]
      split
      · simpa using bessel_orth_ineq D hD e hnorm horth r
      · simp
    have hlow_sum : sumFinInt (fun r : Fin n => lowMask r * (D : Int)) = (R : Int) * (D : Int) := by
      rw [sumFinInt_mul_right]
      have hcount : sumFinInt lowMask = (R : Int) := by
        have hsum_count : ∀ (k : Nat), k ≤ n →
            sumFinInt (fun r : Fin n => if r.val < k then (1 : Int) else 0) = (k : Int) := by
          intro k
          induction k with
          | zero =>
            intro _
            have hz : sumFinInt (fun r : Fin n => if r.val < 0 then (1 : Int) else 0) =
                sumFinInt (fun _ : Fin n => (0 : Int)) := by
              apply sumFinInt_congr
              intro r
              simp
            rw [hz, sumFinInt_zero]
            rfl
          | succ k ih =>
            intro hkn
            have hk_lt : k < n := hkn
            have ihk := ih (Nat.le_of_lt hk_lt)
            let kFin : Fin n := ⟨k, hk_lt⟩
            have hind : sumFinInt (fun r : Fin n => if r.val = k then (1 : Int) else 0) = 1 := by
              have hsing := sumFinInt_eq_single kFin (fun r => if r.val = k then (1 : Int) else 0) (fun r hr => by
                have hne : r.val ≠ k := fun h => hr (Fin.ext h)
                simp [hne])
              simpa [kFin] using hsing
            have hadd : sumFinInt (fun r : Fin n => if r.val < k + 1 then (1 : Int) else 0) =
                sumFinInt (fun r : Fin n => (if r.val < k then (1 : Int) else 0) + (if r.val = k then 1 else 0)) := by
              apply sumFinInt_congr
              intro r
              by_cases h1 : r.val < k
              · have h2 : r.val < k + 1 := Nat.lt_succ_of_lt h1
                have h3 : r.val ≠ k := Nat.ne_of_lt h1
                simp only [if_pos h1, if_pos h2, if_neg h3]; rfl
              · by_cases h3 : r.val = k
                · have h2 : r.val < k + 1 := by omega
                  simp only [if_neg h1, if_pos h2, if_pos h3]; rfl
                · have h2 : ¬ (r.val < k + 1) := by omega
                  simp only [if_neg h1, if_neg h2, if_neg h3]; rfl
            rw [hadd, sumFinInt_add, ihk, hind]
            omega
        exact hsum_count R hR
      rw [hcount]
    rw [← hlow_sum]
    exact hstep1
  have hmul_bessel :
      (Λ : Int) * sumFinInt (fun i : Fin m => sumFinInt (fun r : Fin n => lowMask r * (e i r * e i r))) ≤
        (Λ : Int) * ((R : Int) * (D : Int)) :=
    Int.mul_le_mul_of_nonneg_left hbessel_low (Int.natCast_nonneg Λ)
  have hcomb :
      (m : Int) * ((Λ : Int) * (D : Int)) ≤
        (Λ : Int) * ((R : Int) * (D : Int)) + (m : Int) * ((E : Int) * (D : Int)) :=
    Int.le_trans hsum_i (by omega)
  have hfac :
      ((m * Λ : Nat) : Int) * (D : Int) ≤ ((Λ * R + m * E : Nat) : Int) * (D : Int) := by
    have hL : ((m * Λ : Nat) : Int) * (D : Int) = (m : Int) * ((Λ : Int) * (D : Int)) := by
      rw [Int.natCast_mul, Int.mul_assoc]
    have hR : ((Λ * R + m * E : Nat) : Int) * (D : Int) =
        (Λ : Int) * ((R : Int) * (D : Int)) + (m : Int) * ((E : Int) * (D : Int)) := by
      rw [Int.natCast_add, Int.natCast_mul, Int.natCast_mul, Int.add_mul, Int.mul_assoc, Int.mul_assoc]
    rw [hL, hR]
    exact hcomb
  have hD_pos : (0 : Int) < (D : Int) := by omega
  have hnatZ : ((m * Λ : Nat) : Int) ≤ ((Λ * R + m * E : Nat) : Int) :=
    Int.le_of_mul_le_mul_right hfac hD_pos
  exact Int.ofNat_le.mp hnatZ

/-- Corollary of `spectral_markov_rank_bound` when `E ≤ Λ`: `m * (Λ - E) ≤ Λ * R`. -/
theorem spectral_markov_rank_bound_le
    {n m : Nat} (R Λ E D : Nat) (hR : R ≤ n) (hD : 0 < D) (hE : E ≤ Λ)
    (lam : Fin n → Nat) (hhigh : ∀ r : Fin n, R ≤ r.val → Λ ≤ lam r)
    (e : Fin m → Fin n → Int)
    (hnorm : ∀ i : Fin m, dotInt (e i) (e i) = (D : Int))
    (horth : ∀ i j : Fin m, i ≠ j → dotInt (e i) (e j) = 0)
    (hexp : ∀ i : Fin m,
      sumFinInt (fun r => (lam r : Int) * (e i r * e i r)) ≤ (E : Int) * (D : Int)) :
    m * (Λ - E) ≤ Λ * R := by
  have h := spectral_markov_rank_bound R Λ E D hR hD lam hhigh e hnorm horth hexp
  have hsub : m * (Λ - E) + m * E = m * Λ := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hE]
  omega

/-! ## 6. Rank-one projector sandwich and idempotence on Fin n -> Int -/

/-- Conditional rank-one sandwich identity: assuming `P0 x = ⟨v0, x⟩ v0`, `Ai v0 = vi`,
linearity of `Ai`, and `⟨v0, AjT x⟩ = ⟨vj, x⟩`, deduces `Ai (P0 (AjT x)) = ⟨vj, x⟩ vi`.
Does not formalize cyclicity or derive that an arbitrary minimal projection has rank one. -/
theorem given_rank_one_projector_sandwich {n : Nat}
    (v0 : Fin n → Int) (P0 : (Fin n → Int) → (Fin n → Int))
    (hP0 : ∀ x, P0 x = scaleVec (dotInt v0 x) v0)
    (Ai AjT : (Fin n → Int) → (Fin n → Int))
    (vi : Fin n → Int) (hvi : Ai v0 = vi)
    (hlin_i : ∀ c x, Ai (scaleVec c x) = scaleVec c (Ai x))
    (vj : Fin n → Int) (hadj : ∀ x, dotInt v0 (AjT x) = dotInt vj x) :
    ∀ x, Ai (P0 (AjT x)) = scaleVec (dotInt vj x) vi := by
  intro x
  rw [hP0 (AjT x), hlin_i, hadj x, hvi]

/-- Idempotence `P0 (P0 x) = P0 x` for a rank-one projector along unit vector `dotInt v0 v0 = 1`. -/
theorem rank_one_projector_idempotent_of_unit {n : Nat}
    (v0 : Fin n → Int) (hunit : dotInt v0 v0 = 1)
    (P0 : (Fin n → Int) → (Fin n → Int))
    (hP0 : ∀ x, P0 x = scaleVec (dotInt v0 x) v0) :
    ∀ x, P0 (P0 x) = P0 x := by
  intro x
  rw [hP0 x, hP0 (scaleVec (dotInt v0 x) v0), dotInt_scale_right, hunit, Int.mul_one]

/-! ## 7. Disjoint-cut prefix-sum equivalence, L1 factorization, and paired-zero vs -N witness -/

def prefixSum (w : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => prefixSum w n + w n

/-- True `iff` between unbounded `Nat` prefix sums and unboundedness below of `(prefixSum w N : Int) * p_neg`
for a negative integer `p_neg < 0`. -/
theorem nat_prefix_sum_unbounded_iff_neg_mul_unbounded_below
    (w : Nat → Nat) (p_neg : Int) (hp : p_neg < 0) :
    (∀ B : Nat, ∃ N : Nat, B < prefixSum w N) ↔
    (∀ M : Int, ∃ N : Nat, (prefixSum w N : Int) * p_neg < M) := by
  constructor
  · intro hdiv M
    have htarget : ∃ B : Nat, (-M + 1 : Int) ≤ (B : Int) := by
      refine ⟨(-M + 1).toNat, ?_⟩
      omega
    obtain ⟨B, hB⟩ := htarget
    obtain ⟨N, hN⟩ := hdiv B
    refine ⟨N, ?_⟩
    have hp1 : p_neg ≤ -1 := by omega
    have hmul : (prefixSum w N : Int) * p_neg ≤ (prefixSum w N : Int) * (-1) :=
      Int.mul_le_mul_of_nonneg_left hp1 (by omega)
    omega
  · intro hneg B
    obtain ⟨N, hN⟩ := hneg ((B : Int) * p_neg)
    refine ⟨N, ?_⟩
    have hpos : 0 < -p_neg := by omega
    have h1 : -((prefixSum w N : Int) * p_neg) = (prefixSum w N : Int) * (-p_neg) := by
      rw [Int.mul_neg]
    have h2 : -((B : Int) * p_neg) = (B : Int) * (-p_neg) := by
      rw [Int.mul_neg]
    have hlt : (B : Int) * (-p_neg) < (prefixSum w N : Int) * (-p_neg) := by
      rw [← h1, ← h2]
      omega
    cases Nat.lt_or_ge B (prefixSum w N) with
    | inl hltB => exact hltB
    | inr hleB =>
      have hleZ : (prefixSum w N : Int) ≤ (B : Int) := Int.ofNat_le.mpr hleB
      have hmul := Int.mul_le_mul_of_nonneg_right hleZ (Int.le_of_lt hpos)
      omega

def sumNatList : List Nat → Nat
  | [] => 0
  | w :: ws => w + sumNatList ws

def sumAbsIntList : List Int → Nat
  | [] => 0
  | c :: cs => Int.natAbs c + sumAbsIntList cs

def sumAbsRow (w : Nat) : List Int → Nat
  | [] => 0
  | c :: cs => w * Int.natAbs c + sumAbsRow w cs

def sumAbsProd : List Nat → List Int → Nat
  | [], _ => 0
  | w :: ws, cs => sumAbsRow w cs + sumAbsProd ws cs

theorem sumAbsRow_eq (w : Nat) : ∀ cs : List Int,
    sumAbsRow w cs = w * sumAbsIntList cs
  | [] => by simp [sumAbsRow, sumAbsIntList]
  | c :: cs => by
    simp only [sumAbsRow, sumAbsIntList, Nat.mul_add]
    rw [sumAbsRow_eq w cs]

/-- Exact finite `L1` factorization `∑_{i,a} |w_i * c_a| = (∑_i w_i) * (∑_a |c_a|)` over nonnegative weights. -/
theorem disjoint_product_l1_sum_factorizes : ∀ (ws : List Nat) (cs : List Int),
    sumAbsProd ws cs = sumNatList ws * sumAbsIntList cs
  | [], _ => by simp [sumAbsProd, sumNatList]
  | w :: ws, cs => by
    simp only [sumAbsProd, sumNatList, Nat.add_mul]
    rw [sumAbsRow_eq w cs, disjoint_product_l1_sum_factorizes ws cs]

def pairedRowSum : Nat → Int
  | 0 => 0
  | n + 1 => pairedRowSum n + (1 + (-1))

def negSubsetSum : Nat → Int
  | 0 => 0
  | n + 1 => negSubsetSum n + (-1)

/-- Scaled `(+1, -1)` witness (matching `w_i = 1`, `v = (1/2, 1/2)`, `p = 1/2` multiplied by `4`):
paired rows sum to `0` for every `N`, while the negative-only finite subset sums to `-N`. -/
theorem disjoint_cut_paired_zero_vs_neg_subset (N : Nat) :
    pairedRowSum N = 0 ∧ negSubsetSum N = -(N : Int) := by
  induction N with
  | zero =>
    refine ⟨rfl, ?_⟩
    rw [Int.natCast_zero]
    exact Int.neg_zero.symm
  | succ n ih =>
    obtain ⟨h0, hneg⟩ := ih
    refine ⟨?_, ?_⟩
    · rw [pairedRowSum, h0, Int.zero_add, Int.add_right_neg]
    · rw [negSubsetSum, hneg, Int.natCast_add, Int.natCast_one, ← Int.neg_add]

/-! ## 8. Additive defect, finite Gram orthogonal residual, and exact Schur witness -/

/-- Elementary integer equivalence: `(sum_prod + delta_bu) - sum_prod = 0 ↔ delta_bu = 0`. -/
theorem int_additive_defect_vanishes_iff_zero (sum_prod delta_bu : Int) :
    (sum_prod + delta_bu) - sum_prod = 0 ↔ delta_bu = 0 := by
  constructor
  · intro h
    have heq : sum_prod + delta_bu = sum_prod := Int.sub_eq_zero.mp h
    have : sum_prod + delta_bu = sum_prod + 0 := by
      rw [Int.add_zero]
      exact heq
    exact Int.add_left_cancel this
  · intro h
    rw [h, Int.add_zero, Int.sub_self]

def linComb {p d : Nat} (P : Fin p → Fin d → Int) (α : Fin p → Int) : Fin d → Int :=
  fun k => sumFinInt (fun i => α i * P i k)

/-- Finite Gram orthogonal residual theorem over `Fin d → Int`:
when `r = scale • v - v_P` with `v_P = ∑_i α_i P_i` is orthogonal to every `P_i`:
(1) `scale • v` and `v_P` have identical overlaps with every `P_i`;
(2) `‖scale • v‖^2 - ‖v_P‖^2 = ‖r‖^2` (the Schur complement norm-squared residual);
(3) `0 ≤ ‖r‖^2`; and
(4) `‖r‖^2 = 0 ↔ ∀ k, r k = 0` (`scale • v` lies in the span of `P`). -/
theorem gram_orthogonal_residual_iff_in_span {p d : Nat}
    (P : Fin p → Fin d → Int) (v : Fin d → Int)
    (α : Fin p → Int) (scale : Int)
    (v_P : Fin d → Int) (hvP : v_P = linComb P α)
    (r : Fin d → Int) (hr : ∀ k, r k = scale * v k - v_P k)
    (horth : ∀ i : Fin p, dotInt (P i) r = 0) :
    (∀ i : Fin p, scale * dotInt (P i) v = dotInt (P i) v_P) ∧
    dotInt (scaleVec scale v) (scaleVec scale v) - dotInt v_P v_P = dotInt r r ∧
    0 ≤ dotInt r r ∧
    (dotInt r r = 0 ↔ ∀ k, r k = 0) := by
  have h1 : ∀ i : Fin p, scale * dotInt (P i) v = dotInt (P i) v_P := by
    intro i
    have hri : r = fun k => scaleVec scale v k - v_P k := funext hr
    have hzero := horth i
    rw [hri, dotInt_sub_right, dotInt_scale_right] at hzero
    omega
  have hvPr : dotInt v_P r = 0 := by
    subst hvP
    unfold dotInt linComb
    have hstep : sumFinInt (fun k : Fin d => sumFinInt (fun i : Fin p => α i * P i k) * r k) =
        sumFinInt (fun k : Fin d => sumFinInt (fun i : Fin p => (α i * P i k) * r k)) := by
      apply sumFinInt_congr
      intro k
      rw [sumFinInt_mul_right]
    rw [hstep, sumFinInt_swap]
    have hzero : sumFinInt (fun i : Fin p => sumFinInt (fun k : Fin d => (α i * P i k) * r k)) =
        sumFinInt (fun i : Fin p => α i * dotInt (P i) r) := by
      apply sumFinInt_congr
      intro i
      unfold dotInt
      rw [← sumFinInt_mul_left]
      apply sumFinInt_congr
      intro k
      rw [Int.mul_assoc]
    rw [hzero]
    have hall : sumFinInt (fun i : Fin p => α i * dotInt (P i) r) =
        sumFinInt (fun _ : Fin p => (0 : Int)) := by
      apply sumFinInt_congr
      intro i
      rw [horth i, Int.mul_zero]
    rw [hall, sumFinInt_zero]
  have hsv : scaleVec scale v = fun k => v_P k + r k := by
    funext k
    have hk := hr k
    dsimp [scaleVec]
    omega
  have hpyth : dotInt (scaleVec scale v) (scaleVec scale v) - dotInt v_P v_P = dotInt r r := by
    rw [hsv, dotInt_add_left, dotInt_add_right, dotInt_add_right, dotInt_comm r v_P, hvPr]
    omega
  exact ⟨h1, hpyth, dotInt_self_nonneg r, dotInt_self_eq_zero_iff r⟩

def vec3 (a b c : Int) : Fin 3 → Int
  | 0 => a
  | 1 => b
  | 2 => c

def mat3 {α : Type} (r0 r1 r2 : α) : Fin 3 → α
  | 0 => r0
  | 1 => r1
  | 2 => r2

/-- Exact `6×6` integer Gram matrix witness from `records/gram_example.json`
(`P = (e1, e2, e1 + e2)`, `C = ((2,1,0), (2,1,1), (0,0,2))`):
(1) `G_PP` is singular with null vector `(-1, -1, 1)`;
(2) projecting `C` onto the independent product columns `(e1, e2)` yields exact Schur residual
`S = [[0,0,0],[0,1,2],[0,2,4]] = u u^T` with `u = (0, 1, 2)` (zero on `C0` alone, nonzero rank-1 on `(C0, C1, C2)`). -/
theorem gram_example_schur_witness :
    let v0 : Fin 3 → Int := vec3 1 0 0
    let v1 : Fin 3 → Int := vec3 0 1 0
    let v2 : Fin 3 → Int := vec3 1 1 0
    let c0 : Fin 3 → Int := vec3 2 1 0
    let c1 : Fin 3 → Int := vec3 2 1 1
    let c2 : Fin 3 → Int := vec3 0 0 2
    let P : Fin 3 → Fin 3 → Int := mat3 v0 v1 v2
    let C : Fin 3 → Fin 3 → Int := mat3 c0 c1 c2
    let u : Fin 3 → Int := vec3 0 1 2
    (∀ i : Fin 3, (-1 : Int) * dotInt (P i) v0 + (-1 : Int) * dotInt (P i) v1 + dotInt (P i) v2 = 0) ∧
    (∀ a b : Fin 3,
      dotInt (C a) (C b) - (dotInt (C a) v0 * dotInt v0 (C b) + dotInt (C a) v1 * dotInt v1 (C b)) = u a * u b) ∧
    (u 0 * u 0 = 0 ∧ u 1 * u 1 = 1 ∧ u 2 * u 2 = 4) := by
  decide

end NullConeAudit

#print axioms NullConeAudit.weighted_cauchy_schwarz
#print axioms NullConeAudit.cauchy_schwarz_area_clock_bound
#print axioms NullConeAudit.sen_log_coefficient_and_fn23_consistency
#print axioms NullConeAudit.cycle_variance_bound_and_sign_obstruction
#print axioms NullConeAudit.zero_point_angular_sum_diverges
#print axioms NullConeAudit.second_arg_invariant_pred_unbounded_and_penalty_bound
#print axioms NullConeAudit.two_cutoff_mode_cost_bounds
#print axioms NullConeAudit.infinite_mean_finite_cutoff_mass
#print axioms NullConeAudit.spectral_markov_rank_bound
#print axioms NullConeAudit.spectral_markov_rank_bound_le
#print axioms NullConeAudit.given_rank_one_projector_sandwich
#print axioms NullConeAudit.rank_one_projector_idempotent_of_unit
#print axioms NullConeAudit.nat_prefix_sum_unbounded_iff_neg_mul_unbounded_below
#print axioms NullConeAudit.disjoint_product_l1_sum_factorizes
#print axioms NullConeAudit.disjoint_cut_paired_zero_vs_neg_subset
#print axioms NullConeAudit.int_additive_defect_vanishes_iff_zero
#print axioms NullConeAudit.gram_orthogonal_residual_iff_in_span
#print axioms NullConeAudit.gram_example_schur_witness
