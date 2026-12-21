module

public import Erdos11.Modulos
public import Erdos11.Periodos

@[expose] public section
namespace Erdos11

private theorem contenido {p : Nat} (hp : Primo p) {l : List Nat}
    (pr : ∀ q ∈ l, Primo q) (dv : p ∣ l.prod) : p ∈ l := by
  induction l with
  | nil => exact False.elim (Nat.ne_of_gt hp.1 (Nat.dvd_one.mp dv))
  | cons q l ih =>
    rw [List.prod_cons] at dv
    by_cases h : p ∣ q
    · exact List.mem_cons.mpr (.inl (((pr q (by simp)).2 p h).resolve_left (Nat.ne_of_gt hp.1)))
    · have cop := Nat.gcd_eq_one_iff.mpr (fun d a b =>
        (hp.2 d a).resolve_right (fun e => h (e ▸ b)) : ∀ d, d ∣ p → d ∣ q → d = 1)
      rw [← Nat.dvd_gcd_mul_iff_dvd_mul, cop, Nat.one_mul] at dv
      exact List.mem_cons.mpr (.inr (ih (fun r m => pr r (by simp [m])) dv))

-- Se exige el orden n-1 también al reducir módulo cualquier divisor mayor que 1.
def pruebaLucas (n b : Nat) (fs : List Nat) : Bool :=
  2 ≤ n && 0 < b && b.gcd n == 1 && fs.prod == n-1 && Nat.powMod b (n-1) n == 1 &&
  fs.all (fun q => n.gcd (Nat.powMod b ((n-1)/q) n - 1) == 1)

theorem lucas {n b : Nat} {fs : List Nat} (h : pruebaLucas n b fs)
    (pr : ∀ q ∈ fs, Primo q) : Primo n := by
  simp only [pruebaLucas, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq,
    List.all_eq_true, Nat.powMod_def] at h
  obtain ⟨⟨⟨⟨⟨hn, hb⟩, cop⟩, total⟩, vuelta⟩, control⟩ := h
  refine ⟨hn, ?_⟩
  intro p dv
  have pos := Nat.pos_of_dvd_of_pos dv (by omega : 0 < n)
  by_cases uno : p = 1
  · exact .inl uno
  right
  have hcop := Nat.gcd_dvd_gcd_of_dvd_right b dv
  rw [cop] at hcop
  obtain ⟨t, ht, le, eq⟩ := periodoBase hb pos (Nat.dvd_one.mp hcop)
  have orden (i) : t ∣ i ↔ b^i % p = 1 % p := by
    rw [Nat.dvd_iff_mod_eq_zero (m := t), ← Nat.zero_mod t, ← eq, Nat.pow_zero]
  have divide := (orden (n-1)).mpr (baja dv (by rw [vuelta, Nat.mod_eq_of_lt hn]))
  obtain ⟨m, hm⟩ := divide
  have unoM : m = 1 := by
    apply Classical.byContradiction
    intro no
    have mp : m ≠ 0 := by intro e; rw [e, Nat.mul_zero] at hm; omega
    obtain ⟨q, hq, d⟩ := factor m (by omega)
    have mem := contenido hq pr (by rw [total, hm]; exact Nat.dvd_mul_left_of_dvd d _)
    have h := (orden ((n-1)/q)).mp (by rw [hm, Nat.mul_div_assoc _ d]; exact Nat.dvd_mul_right ..)
    have r : p ∣ b^((n-1)/q) % n - 1 := by
      apply Nat.dvd_of_mod_eq_zero
      exact Nat.sub_mod_eq_zero_of_mod_eq (by rw [Nat.mod_mod_of_dvd _ dv, h])
    exact uno (Nat.gcd_eq_one_iff.mp (control q mem) p dv r)
  rw [unoM, Nat.mul_one] at hm
  have := Nat.le_of_dvd (by omega) dv
  by_cases same : p = n
  · exact same
  have one := Nat.dvd_sub dv (Nat.dvd_refl p)
  rw [show n-p = 1 by omega] at one
  exact False.elim (uno (Nat.dvd_one.mp one))

abbrev Certificados := List (Nat × Nat × List Nat)

def validarLucas : Certificados → Bool
  | [] => true
  | (n,b,fs)::l => pruebaLucas n b fs && fs.all (fun q => (l.map Prod.fst).contains q) &&
      validarLucas l

theorem primosLucas {l : Certificados} (ok : validarLucas l) :
    ∀ q ∈ l.map Prod.fst, Primo q := by
  induction l with
  | nil => simp
  | cons a l ih =>
    obtain ⟨n,b,fs⟩ := a
    simp only [validarLucas, Bool.and_eq_true, List.all_eq_true, List.contains_iff_mem] at ok
    simp only [List.map_cons, List.mem_cons]
    intro q h
    rcases h with rfl|m
    · exact lucas ok.1.1 (fun t m => ih ok.2 t (ok.1.2 t m))
    · exact ih ok.2 q m

theorem libreLucas {l : Certificados} (ok : validarLucas l) (nd : (l.map Prod.fst).Nodup)
    {p : Nat} (hp : Primo p) : ¬p^2 ∣ (l.map Prod.fst).prod := by
  have pr := primosLucas ok
  generalize l.map Prod.fst = xs at *
  induction xs with
  | nil => exact fun d => Nat.ne_of_gt (show 1 < p^2 from
      Nat.lt_of_lt_of_le (by decide : 1 < 2^2) (Nat.pow_le_pow_left hp.1 _)) (Nat.dvd_one.mp d)
  | cons x xs ih =>
    rw [List.nodup_cons] at nd
    rw [List.prod_cons, Nat.pow_two]
    have cola : ∀ q ∈ xs, Primo q := fun q h => pr q (List.mem_cons_of_mem _ h)
    intro dv
    by_cases h : p ∣ x
    · have e := ((pr x (by simp)).2 p h).resolve_left (Nat.ne_of_gt hp.1)
      subst x
      exact nd.1 (contenido hp cola (Nat.dvd_of_mul_dvd_mul_left (by have := hp.1; omega) dv))
    · have cop : p.gcd x = 1 := Nat.gcd_eq_one_iff.mpr fun d a b =>
        (hp.2 d a).resolve_right (fun e => h (e ▸ b))
      rw [← Nat.pow_two, ← Nat.dvd_gcd_mul_iff_dvd_mul,
        Nat.gcd_pow_left_of_gcd_eq_one cop, Nat.one_mul] at dv
      exact ih nd.2 cola dv

#print axioms lucas
#print axioms libreLucas
end Erdos11
