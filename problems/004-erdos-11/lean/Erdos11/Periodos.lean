module

public import Std

@[expose] public section
namespace Erdos11

private theorem distintos {m b : Nat} (hb : 0 < b) (cop : Nat.gcd b m = 1) (d : Nat)
    (h : ∀ t, 0 < t → t < d → b^t % m ≠ 1 % m) {x y : Nat}
    (hx : x < d) (hy : y < d) (e : b^x % m = b^y % m) : x = y := by
  have aux {a c : Nat} (lt : a < c) (hc : c < d) (eq : b^a % m = b^c % m) : False := by
    have r := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq eq.symm)
    have dif : b^c - b^a = b^a * (b^(c-a)-1) := by
      rw [Nat.mul_sub, ← Nat.pow_add, Nat.add_sub_of_le (Nat.le_of_lt lt), Nat.mul_one]
    rw [dif, ← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_comm,
        Nat.gcd_pow_left_of_gcd_eq_one cop, Nat.one_mul] at r
    obtain ⟨z, hz⟩ := r
    apply h (c-a) (by omega) (by omega)
    have := (Nat.pow_pos hb : 0 < b^(c-a))
    rw [show b^(c-a) = 1 + m*z by omega, Nat.add_mul_mod_self_left]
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

theorem periodoBase {m b : Nat} (hb : 0 < b) (hm : 0 < m) (cop : Nat.gcd b m = 1) :
    ∃ d, 0 < d ∧ d ≤ m ∧ ∀ x y : Nat, (b^x % m = b^y % m ↔ x % d = y % d) := by
  have vuelve : ∃ n, n ≤ m ∧ 0 < n ∧ b^n % m = 1 % m := by
    apply Classical.byContradiction
    intro no
    have inj := @distintos m b hb cop (m+1) (fun t pos lt eq => no ⟨t, by omega, pos, eq⟩)
    let l := (List.range (m+1)).map fun i => b^i % m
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
  obtain ⟨d, dn, ⟨pos, eq⟩, menor⟩ := minimo (P := fun t => 0 < t ∧ b^t % m = 1 % m) n hn
  have inj := @distintos m b hb cop d (fun t ht lt e => menor t lt ⟨ht,e⟩)
  have reduce (x : Nat) : b^x % m = b^(x%d) % m := by
    calc
      _ = b^(x%d + d*(x/d)) % m := by rw [Nat.mod_add_div]
      _ = _ := by
        rw [Nat.pow_add, Nat.pow_mul, Nat.mul_mod, Nat.pow_mod (b^d), eq,
          ← Nat.pow_mod, Nat.one_pow, ← Nat.mul_mod, Nat.mul_one]
  refine ⟨d, pos, Nat.le_trans dn le, ?_⟩
  intro x y
  rw [reduce x, reduce y]
  exact ⟨inj (Nat.mod_lt _ pos) (Nat.mod_lt _ pos), fun h => by rw [h]⟩

/-- El periodo de las potencias de dos basta para decidir colisiones módulo p². -/
theorem periodo {m : Nat} (hm : 0 < m) (cop : Nat.gcd 2 m = 1) :
    ∃ d, 0 < d ∧ d ≤ m ∧ ∀ x y : Nat, (2^x % m = 2^y % m ↔ x % d = y % d) :=
  periodoBase (by decide : 0 < 2) hm cop

theorem periodoCuadrado (p : Nat) (impar : p % 2 = 1) :
    ∃ d, 0 < d ∧ d ≤ p^2 ∧ ∀ x y : Nat, (2^x % p^2 = 2^y % p^2 ↔ x % d = y % d) := by
  have cop : Nat.gcd 2 p = 1 := by rw [Nat.gcd_rec, impar, Nat.gcd_one_left]
  exact periodo (Nat.pow_pos (by omega : 0 < p)) (Nat.gcd_pow_right_of_gcd_eq_one cop)

#print axioms periodoCuadrado
end Erdos11
