module

public import Std

@[expose] public section
namespace Erdos11

/-- F significa que todas las fijas se eliminan. H, A y T indican supervivencia
    del hueco y de las posiciones alternativa y elegida. -/
theorem ventajaHueco {Ω : Type} (w : List Ω) (F H A T : Ω → Bool) (giro : Ω → Ω)
    (perm : (w.map giro).Perm w)
    (sim : ∀ i, (F i && !H i && A i) = (F (giro i) && !H (giro i) && T (giro i)))
    (cubre : ∀ i, H i → A i → T i) :
    w.countP (fun i => F i && T i) =
      w.countP (fun i => F i && A i) + w.countP (fun i => F i && H i && T i && !A i) := by
  have eq := List.Perm.countP_eq (fun i => F i && !H i && T i) perm
  rw [List.countP_map, show ((fun i => F i && !H i && T i) ∘ giro) =
      (fun i => F i && !H i && A i) from funext (fun i => (sim i).symm)] at eq
  have cuenta (v : List Ω) :
      v.countP (fun i => F i && T i) + v.countP (fun i => F i && !H i && A i) =
      v.countP (fun i => F i && A i) + v.countP (fun i => F i && !H i && T i) +
      v.countP (fun i => F i && H i && T i && !A i) := by
    induction v with
    | nil => rfl
    | cons x v ih =>
      have h := cubre x
      simp only [List.countP_cons]
      generalize F x = f, H x = o, A x = a, T x = t at h ⊢
      cases f <;> cases o <;> cases a <;> cases t <;> simp at h ⊢ <;> omega
  have := cuenta w
  omega

/-- Si la diferencia g*u solo admite periodos que dividen D y su mcd con D
    es g, el producto m*u no introduce ningún periodo nuevo respecto de m. -/
theorem extraeForma {d m g u D : Nat} (escala : m ∣ g) (cop : g.gcd u = 1)
    (clase : D.gcd (g*u) = g) (evita : d ∣ g*u → d ∣ D) :
    d ∣ m*u ↔ d ∣ m := by
  refine ⟨fun h => ?_, fun h => Nat.dvd_mul_right_of_dvd h u⟩
  have dvd := Nat.dvd_trans h (Nat.mul_dvd_mul_right escala u)
  have dg := Nat.dvd_gcd (evita dvd) dvd
  rw [clase] at dg
  have uno := Nat.gcd_dvd_gcd_of_dvd_left u dg
  rw [cop, Nat.dvd_one] at uno
  rw [Nat.mul_comm, ← Nat.dvd_gcd_mul_iff_dvd_mul, uno, Nat.one_mul] at h
  exact h

#print axioms ventajaHueco
#print axioms extraeForma
end Erdos11
