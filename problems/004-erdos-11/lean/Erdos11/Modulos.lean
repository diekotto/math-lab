module

public import Std

@[expose] public section
namespace Erdos11

def Primo (q : Nat) := 2 ≤ q ∧ ∀ d, d ∣ q → d = 1 ∨ d = q

private theorem factor (n : Nat) (hn : 1 < n) : ∃ q, Primo q ∧ q ∣ n := by
  by_cases h : Primo n
  · exact ⟨n, h, Nat.dvd_refl _⟩
  simp only [Primo, (show 2 ≤ n from hn), true_and, Classical.not_forall, not_or] at h
  obtain ⟨d, hd, ne, lt⟩ := h
  have pos := Nat.pos_of_dvd_of_pos hd (by omega)
  have := Nat.lt_of_le_of_ne (Nat.le_of_dvd (by omega) hd) lt
  obtain ⟨q, hq, dvd⟩ := factor d (by omega)
  exact ⟨q, hq, Nat.dvd_trans dvd hd⟩
termination_by n

private theorem extraer {q : Nat} (hq : 1 < q) (n : Nat) (hn : 0 < n) :
    ∃ t r, n = q^t * r ∧ ¬q ∣ r := by
  by_cases h : q ∣ n
  · have := Nat.div_lt_self hn hq
    have eq := Nat.mul_div_cancel' h
    obtain ⟨t, r, e, cop⟩ := extraer hq (n/q) (by
      exact Nat.pos_of_ne_zero (fun e => by rw [e, Nat.mul_zero] at eq; omega))
    exact ⟨t+1, r, by rw [Nat.pow_succ', Nat.mul_assoc, ← e, eq], cop⟩
  · exact ⟨0, n, by simp, h⟩
termination_by n

theorem baja {x y m n : Nat} (d : m ∣ n) (eq : x % n = y % n) : x % m = y % m := by
  rw [← Nat.mod_mod_of_dvd x d, ← Nat.mod_mod_of_dvd y d, eq]

private theorem juntar {m n x y : Nat} (cop : Nat.gcd m n = 1)
    (a : x % m = y % m) (b : x % n = y % n) : x % (m*n) = y % (m*n) := by
  have aux {x y : Nat} (h : x ≤ y) (a : y % m = x % m) (b : y % n = x % n) :
      y % (m*n) = x % (m*n) := by
    obtain ⟨r, hr⟩ := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq a)
    have dvd := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq b)
    rw [hr, ← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_comm, cop, Nat.one_mul] at dvd
    obtain ⟨z, rfl⟩ := dvd
    rw [← Nat.mul_assoc] at hr
    rw [← Nat.sub_add_cancel h, hr, Nat.add_comm, Nat.add_mul_mod_self_left]
  rcases Nat.le_total x y with h | h
  · exact (aux h a.symm b.symm).symm
  · exact aux h a b

theorem porPotencias {n : Nat} (hn : 0 < n) (x y : Nat) :
    x % n = y % n ↔ ∀ q t, Primo q → q^t ∣ n → x % q^t = y % q^t := by
  refine ⟨fun eq _ _ _ d => baja d eq, ?_⟩
  intro h
  by_cases h1 : n = 1
  · simp [h1, Nat.mod_one]
  obtain ⟨q, hq, dv⟩ := factor n (by omega)
  obtain ⟨t, r, eq, libre⟩ := extraer hq.1 n hn
  have pr : 0 < r := Nat.pos_of_ne_zero (fun e => by rw [e, Nat.mul_zero] at eq; omega)
  have lt : r < n := by
    have hd : r ∣ n := by rw [eq]; exact Nat.dvd_mul_left _ _
    apply Nat.lt_of_le_of_ne (Nat.le_of_dvd hn hd)
    exact fun e => libre (e ▸ dv)
  have cop : Nat.gcd q r = 1 := Nat.gcd_eq_one_iff.mpr fun d a b =>
    (hq.2 d a).resolve_right (fun e => libre (e ▸ b))
  have small := (porPotencias pr x y).mpr fun p e hp divides =>
    h p e hp (Nat.dvd_trans divides (by rw [eq]; exact Nat.dvd_mul_left _ _))
  have big := h q t hq (by rw [eq]; exact Nat.dvd_mul_right _ _)
  rw [eq]
  exact juntar (Nat.gcd_pow_left_of_gcd_eq_one cop) big small
termination_by n

private theorem inverso {m n : Nat} (hn : 0 < n) (cop : Nat.gcd m n = 1) :
    ∃ a : Nat, (m*a)%n = 1%n := by
  let z := (m.extendedGcd n).coeffA
  have h := Nat.extendedGcd_bezout m n
  rw [cop, Int.natCast_one] at h
  have ha := congrArg (· % (n : Int)) h
  rw [Int.add_mul_emod_self_left] at ha
  refine ⟨(z % (n : Int)).toNat, Int.ofNat_inj.mp ?_⟩
  have pos := Int.emod_nonneg z (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt hn))
  rw [Int.natCast_emod, Int.natCast_emod, Int.natCast_mul, Int.natCast_one,
    Int.toNat_of_nonneg pos, Int.mul_emod, Int.emod_emod, ← Int.mul_emod]
  exact ha.symm

private theorem cruce {m n : Nat} (hm : 0 < m) (hn : 0 < n)
    (cop : Nat.gcd m n = 1) (x y : Nat) :
    ∃ z, z%m = x%m ∧ z%n = y%n := by
  obtain ⟨a, ha⟩ := inverso hn cop
  obtain ⟨b, hb⟩ := inverso hm (by rw [Nat.gcd_comm]; exact cop)
  refine ⟨n*b*x + m*a*y, ?_, ?_⟩
  · rw [Nat.mul_assoc m, Nat.add_mul_mod_self_left, Nat.mul_mod, hb]
    simp
  · rw [Nat.add_comm, Nat.mul_assoc n, Nat.add_mul_mod_self_left, Nat.mul_mod, ha]
    simp

-- El mismo módulo T sirve para todas las etiquetas.
private theorem chino (B h : Nat) :
    ∃ T, 0 < T ∧ (∀ q > B, Primo q → Nat.gcd q T = 1) ∧
      (∀ q ≤ B, Primo q → q^h ∣ T) ∧
      ∀ r : Nat → Nat, ∃ x, ∀ q ≤ B, Primo q → x % q^h = r q % q^h := by
  induction B with
  | zero =>
    exact ⟨1, Nat.zero_lt_one, by simp, fun q hq p => by have := p.1; omega,
      fun r => ⟨0, fun q hq p => by have := p.1; omega⟩⟩
  | succ B ih =>
    obtain ⟨T, ht, mayor, dvd, res⟩ := ih
    by_cases primo : Primo (B+1)
    · have hp : 0 < (B+1)^h := Nat.pow_pos (by omega)
      refine ⟨(B+1)^h * T, Nat.mul_pos hp ht, ?_, ?_, ?_⟩
      · intro q hq p
        have cop : Nat.gcd q (B+1) = 1 := by
          apply Nat.gcd_eq_one_iff.mpr
          intro d hd dd
          exact (p.2 d hd).resolve_right (fun e => by
            have := Nat.le_of_dvd (by omega) dd
            omega)
        rw [Nat.gcd_mul_right_right_of_gcd_eq_one (Nat.gcd_pow_right_of_gcd_eq_one cop)]
        exact mayor q (by omega) p
      · intro q hq p
        rcases Nat.eq_or_lt_of_le hq with e | lt
        · rw [e]; exact Nat.dvd_mul_right _ _
        · exact Nat.dvd_mul_left_of_dvd (dvd q (by omega) p) _
      · intro r
        obtain ⟨x, hx⟩ := res r
        obtain ⟨z, iz, de⟩ := cruce hp ht
          (Nat.gcd_pow_left_of_gcd_eq_one (mayor (B+1) (by omega) primo)) (r (B+1)) x
        refine ⟨z, ?_⟩
        intro q hq p
        rcases Nat.eq_or_lt_of_le hq with e | lt
        · rw [e]; exact iz
        · exact (baja (dvd q (by omega) p) de).trans (hx q (by omega) p)
    · have menor (q : Nat) (le : q ≤ B+1) (p : Primo q) : q ≤ B :=
        Nat.le_of_lt_succ (Nat.lt_of_le_of_ne le fun e => primo (by rw [show B+1 = q from e.symm]; exact p))
      exact ⟨T, ht, fun q hq => mayor q (by omega), fun q hq p => dvd q (menor q hq p) p,
        fun r => (res r).elim fun x hx => ⟨x, fun q hq p => hx q (menor q hq p) p⟩⟩

def Coinciden (c : Nat → Nat → Nat) (d i j : Nat) : Prop :=
  ∀ q t, Primo q → q^t ∣ d → c q i % q^t = c q j % q^t

/-- Se realizan con exponentes distintos todos los módulos de un corte finito. -/
theorem realizacion (c : Nat → Nat → Nat) (B : Nat) :
    ∃ a : Nat → Nat, (∀ i, 0 < a i) ∧ (∀ i j, a i = a j → i = j) ∧
    ∀ d, 0 < d → d ≤ B → ∀ i j, (a i % d = a j % d ↔ Coinciden c d i j) := by
  obtain ⟨T, ht, _, dvd, res⟩ := chino B B
  obtain ⟨x, hx⟩ := Classical.axiomOfChoice (fun i => res (fun q => c q i))
  let a i := x i % T + T * (i+1)
  have div (i : Nat) : a i / T = i+1 := by
    rw [show a i = _ from rfl, Nat.add_mul_div_left _ _ ht,
      Nat.div_eq_of_lt (Nat.mod_lt _ ht), Nat.zero_add]
  refine ⟨a, fun i => Nat.add_pos_right _ (Nat.mul_pos ht (Nat.succ_pos i)), ?_, ?_⟩
  · intro i j e
    simpa only [div, Nat.succ.injEq] using congrArg (· / T) e
  · intro d hd le i j
    have copia (q t : Nat) (p : Primo q) (h : q^t ∣ d) (i : Nat) :
        a i % q^t = c q i % q^t := by
      cases t with
      | zero => simp [Nat.mod_one]
      | succ t =>
        have acota := Nat.le_trans (Nat.le_of_dvd hd h) le
        have hq : q ≤ B := Nat.le_trans
          (by simpa using Nat.pow_le_pow_right (by have := p.1; omega : q > 0) (Nat.succ_pos t)) acota
        have et : t+1 ≤ B := Nat.le_of_lt (Nat.lt_of_lt_of_le (Nat.lt_pow_self p.1) acota)
        apply baja (Nat.pow_dvd_pow q et)
        have eq : a i % T = x i % T := by simp [a]
        exact (baja (dvd q hq p) eq).trans (hx i q hq p)
    rw [porPotencias hd]
    exact ⟨fun h q t p v => by rw [← copia q t p v, ← copia q t p v j, h q t p v],
      fun h q t p v => by rw [copia q t p v, copia q t p v j, h q t p v]⟩

#print axioms porPotencias
#print axioms realizacion
end Erdos11
