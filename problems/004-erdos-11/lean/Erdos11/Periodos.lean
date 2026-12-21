module

public import Std

@[expose] public section
namespace Erdos11

private theorem distintos {m : Nat} (cop : Nat.gcd 2 m = 1) (d : Nat)
    (h : ∀ t, 0 < t → t < d → 2^t % m ≠ 1 % m) {x y : Nat}
    (hx : x < d) (hy : y < d) (e : 2^x % m = 2^y % m) : x = y := by
  have aux {a b : Nat} (lt : a < b) (hb : b < d) (eq : 2^a % m = 2^b % m) : False := by
    have r := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq eq.symm)
    have dif : 2^b - 2^a = 2^a * (2^(b-a)-1) := by
      rw [Nat.mul_sub, ← Nat.pow_add, Nat.add_sub_of_le (Nat.le_of_lt lt), Nat.mul_one]
    rw [dif, ← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_comm,
        Nat.gcd_pow_left_of_gcd_eq_one cop, Nat.one_mul] at r
    obtain ⟨z, hz⟩ := r
    apply h (b-a) (by omega) (by omega)
    have := Nat.two_pow_pos (b-a)
    rw [show 2^(b-a) = 1 + m*z by omega, Nat.add_mul_mod_self_left]
  rcases Nat.lt_trichotomy x y with lt|eq|lt
  · exact (aux lt hy e).elim
  · exact eq
  · exact (aux lt hx e.symm).elim

private theorem minimo {P : Nat → Prop} (n : Nat) (h : P n) :
    ∃ d, d ≤ n ∧ P d ∧ ∀ t < d, ¬P t := by
  by_cases hay : ∃ t, t < n ∧ P t
  · obtain ⟨t, lt, ok⟩ := hay
    obtain ⟨d, le, hd⟩ := minimo t ok
    exact ⟨d, by omega, hd⟩
  · exact ⟨n, Nat.le_refl _, h, fun t lt ok => hay ⟨t, lt, ok⟩⟩
termination_by n

private theorem periodo {m : Nat} (hm : 0 < m) (cop : Nat.gcd 2 m = 1) :
    ∃ d, 0 < d ∧ d ≤ m ∧ ∀ x y : Nat, (2^x % m = 2^y % m ↔ x % d = y % d) := by
  have vuelve : ∃ n, n ≤ m ∧ 0 < n ∧ 2^n % m = 1 % m := by
    apply Classical.byContradiction
    intro no
    have inj := @distintos m cop (m+1) (fun t pos lt eq => no ⟨t, by omega, pos, eq⟩)
    let l := (List.range (m+1)).map fun i => 2^i % m
    have h : l.Nodup := List.pairwise_map.mpr (List.nodup_range.imp_of_mem
      (fun hi hj ne eq => ne (inj (List.mem_range.mp hi) (List.mem_range.mp hj) eq)))
    have sub : l ⊆ List.range m := by
      intro r hr
      obtain ⟨i, _, rfl⟩ := List.mem_map.mp hr
      exact List.mem_range.mpr (Nat.mod_lt _ hm)
    have := h.length_le_of_subset sub
    simp [l] at this
    omega
  obtain ⟨n, le, hn⟩ := vuelve
  obtain ⟨d, dn, ⟨pos, eq⟩, menor⟩ := minimo (P := fun t => 0 < t ∧ 2^t % m = 1 % m) n hn
  have inj := @distintos m cop d (fun t ht lt e => menor t lt ⟨ht,e⟩)
  have reduce (x : Nat) : 2^x % m = 2^(x%d) % m := by
    calc
      _ = 2^(x%d + d*(x/d)) % m := by rw [Nat.mod_add_div]
      _ = _ := by
        rw [Nat.pow_add, Nat.pow_mul, Nat.mul_mod, Nat.pow_mod (2^d), eq,
          ← Nat.pow_mod, Nat.one_pow, ← Nat.mul_mod, Nat.mul_one]
  refine ⟨d, pos, Nat.le_trans dn le, ?_⟩
  intro x y
  rw [reduce x, reduce y]
  exact ⟨inj (Nat.mod_lt _ pos) (Nat.mod_lt _ pos), fun h => by rw [h]⟩

/-- El periodo de las potencias de dos basta para decidir colisiones módulo p². -/
theorem periodoCuadrado (p : Nat) (impar : p % 2 = 1) :
    ∃ d, 0 < d ∧ d ≤ p^2 ∧ ∀ x y : Nat, (2^x % p^2 = 2^y % p^2 ↔ x % d = y % d) := by
  have cop : Nat.gcd 2 p = 1 := by rw [Nat.gcd_rec, impar, Nat.gcd_one_left]
  exact periodo (Nat.pow_pos (by omega : 0 < p)) (Nat.gcd_pow_right_of_gcd_eq_one cop)

#print axioms periodoCuadrado
end Erdos11
