module

public import Erdos11.Modulos
public import Erdos11.Periodos

@[expose] public section
namespace Erdos11

private def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

private theorem copFac {p : Nat} (hp : Primo p) (n : Nat) (lt : n < p) :
    Nat.gcd p (fac n) = 1 := by
  induction n with
  | zero => simp [fac]
  | succ n ih =>
    have cop : Nat.gcd p (n+1) = 1 := Nat.gcd_eq_one_iff.mpr fun d a b =>
      (hp.2 d a).resolve_right (fun e => Nat.not_dvd_of_pos_of_lt (by omega) lt (e ▸ b))
    rw [fac, Nat.gcd_mul_right_right_of_gcd_eq_one cop]
    exact ih (by omega)

-- Los pares de residuos 2(i+1), 2(s+i+1) son 2i+2, 2i+1 módulo 2s+1.
private theorem pares (s i : Nat) :
    (2^(2*i)*(fac i*fac (s+i))) % (2*s+1) = (fac s*fac (2*i)) % (2*s+1) := by
  induction i with
  | zero => simp [fac]
  | succ i ih =>
    have h : (2*(s+(i+1))) % (2*s+1) = (2*i+1) % (2*s+1) := by
      rw [show 2*(s+(i+1)) = (2*i+1) + (2*s+1) * 1 by omega, Nat.add_mul_mod_self_left]
    rw [show 2*(i+1) = 2*i+2 by omega, Nat.pow_add, ← Nat.add_assoc s i 1,
        fac.eq_2 i, fac.eq_2 (s+i), fac.eq_2 (2*i+1), fac.eq_2 (2*i)]
    calc
      _ = ((2*i+2)*((2*(s+(i+1)))*(2^(2*i)*(fac i*fac (s+i))))) % (2*s+1) := by
        congr 1
        grind
      _ = ((2*i+2)*((2*i+1)*(fac s*fac (2*i)))) % (2*s+1) := by
        rw [← Nat.mul_mod_mod, Nat.mul_mod (2*(s+(i+1))) _ (2*s+1), ih, h, ← Nat.mul_mod, Nat.mul_mod_mod]
      _ = _ := by congr 1; grind

theorem fermatDos {p : Nat} (hp : Primo p) (impar : p%2 = 1) : p ∣ 2^(p-1)-1 := by
  let s := p/2
  have eq : p = 2*s+1 := by dsimp [s]; omega
  have h := pares s s
  rw [← eq, show s+s = 2*s by omega] at h
  have dv := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq h)
  rw [Nat.mul_comm (2^(2*s)), ← Nat.mul_sub_one,
    ← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_mul_right_right_of_gcd_eq_one
      (copFac hp s (by omega)), copFac hp (2*s) (by omega), Nat.one_mul] at dv
  rwa [show p-1 = 2*s by omega]

private theorem periodoDvd {m d : Nat} (h : ∀ i j : Nat, 2^i % m = 2^j % m ↔ i%d = j%d)
    (n : Nat) : m ∣ 2^n-1 ↔ d ∣ n := by
  rw [Nat.dvd_iff_mod_eq_zero (m := d), ← Nat.zero_mod d, ← h, Nat.pow_zero]
  constructor
  · rintro ⟨z, hz⟩
    have := Nat.two_pow_pos n
    rw [show 2^n = 1 + m*z by omega, Nat.add_mul_mod_self_left]
  · exact fun eq => Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq eq)

private theorem elevar (p z n : Nat) :
    ∃ r, (1+p*z)^n = 1 + p*z*n + p^2*r := by
  induction n with
  | zero => exact ⟨0, by simp⟩
  | succ n ih =>
    obtain ⟨r, hr⟩ := ih
    refine ⟨z*z*n + r*(1+p*z), ?_⟩
    rw [Nat.pow_succ, hr]
    grind

theorem ordenes {p : Nat} (hp : Primo p) (impar : p%2 = 1) :
    ∃ t d : Nat, 0 < t ∧ 0 < d ∧ t ∣ p-1 ∧
      (∀ n, p ∣ 2^n-1 ↔ t ∣ n) ∧ (∀ n, p^2 ∣ 2^n-1 ↔ d ∣ n) ∧
      (d = t ∨ d = t*p) ∧ (d = t ↔ p^2 ∣ 2^(p-1)-1) := by
  have cop : Nat.gcd 2 p = 1 := by rw [Nat.gcd_rec, impar, Nat.gcd_one_left]
  obtain ⟨t, ht, _, rt⟩ := periodo (by omega : 0 < p) cop
  obtain ⟨d, hd, _, rd⟩ := periodoCuadrado p impar
  have h := periodoDvd rt
  have f := periodoDvd rd
  have t1 := (h (p-1)).mp (fermatDos hp impar)
  have td : t ∣ d := (h d).mp (Nat.dvd_trans (by rw [Nat.pow_two]; exact Nat.dvd_mul_right ..) ((f d).mpr (Nat.dvd_refl _)))
  have dtp : d ∣ t*p := by
    obtain ⟨z, hz⟩ := (h t).mpr (Nat.dvd_refl _)
    have := Nat.two_pow_pos t
    obtain ⟨r, hr⟩ := elevar p z p
    apply (f _).mp
    rw [Nat.pow_mul, show 2^t = 1+p*z by omega, hr]
    refine ⟨z+r, ?_⟩
    rw [show 1+p*z*p+p^2*r = p^2*(z+r)+1 by grind]
    omega
  have opciones : d = t ∨ d = t*p := by
    obtain ⟨u, rfl⟩ := td
    rcases hp.2 u (Nat.dvd_of_mul_dvd_mul_left ht dtp) with uno|todo
    · exact .inl (by simp [uno])
    · exact .inr (by rw [todo])
  refine ⟨t,d,ht,hd,t1,h,f,opciones, ?_⟩
  rw [f]
  refine ⟨fun eq => eq ▸ t1, fun dv => opciones.resolve_right (fun eq => ?_)⟩
  have pp := Nat.dvd_trans (show p ∣ d by rw [eq]; exact Nat.dvd_mul_left _ _) dv
  have := hp.1
  exact Nat.not_dvd_of_pos_of_lt (by omega) (by omega) pp

#print axioms fermatDos
#print axioms ordenes
end Erdos11
