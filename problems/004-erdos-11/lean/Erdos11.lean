module

public import Erdos11.Amplitud
public import Erdos11.Cola26
public import Erdos11.Cola109
public import Erdos11.Lucas
public import Erdos11.Comparador
public import Erdos11.Cruces
public import Erdos11.Decision
public import Erdos11.Digitos
public import Erdos11.Elevacion
public import Erdos11.Equilibrio
public import Erdos11.Fallos
public import Erdos11.Hueco
public import Erdos11.Modulos
public import Erdos11.Optimo26
public import Erdos11.Periodos
public import Erdos11.Puntos
public import Erdos11.Realizacion

@[expose] public section
namespace Erdos11

-- Por debajo de k solo se leen las filas de bases primas.
abbrev Tabla (k : Nat) :=
  (q : Fin k) → Fin k → Fin (max 1 (q.val ^ altura k q.val))

def leer {k : Nat} (f : Tabla k) (q i : Nat) : Nat :=
  if hq : q < k then
    if hi : i < k then (f ⟨q,hq⟩ ⟨i,hi⟩).val else 0
  else i

def Patron (k : Nat) := { f : Tabla k // Perfil k (leer f) }

def Juntos {k : Nat} (P : Patron k) := Coinciden (leer P.val)

private theorem tabla {k : Nat} {c : Nat → Nat → Nat} (h : Perfil k c) :
    ∃ P : Patron k, ∀ q, 2 ≤ q → ∀ i < k, leer P.val q i = c q i := by
  let f : Tabla k := fun q i =>
    if hq : 2 ≤ q.val then
      ⟨c q.val i.val, Nat.lt_of_lt_of_le ((h q.val hq).1 i.val i.isLt) (Nat.le_max_right ..)⟩
    else ⟨0, Nat.lt_of_lt_of_le (by decide : 0 < 1) (Nat.le_max_left ..)⟩
  have eq (q : Nat) (hq : 2 ≤ q) (i : Nat) (hi : i < k) : leer f q i = c q i := by
    by_cases small : q < k
    · simp [leer, small, hi, f, hq]
    · simp [leer, small, (h q hq).2.2 (by omega : q ≥ k) i hi]
  have ok : Perfil k (leer f) := by
    intro q hq
    refine ⟨fun i hi => ?_, fun i hi j hj e => ?_, fun g i hi => ?_⟩
    · rw [eq q hq i hi]; exact (h q hq).1 i hi
    · rw [eq q hq i hi, eq q hq j hj] at e; exact (h q hq).2.1 i hi j hj e
    · rw [eq q hq i hi]; exact (h q hq).2.2 g i hi
  exact ⟨⟨f,ok⟩, eq⟩

theorem refina (k : Nat) (a : Nat → Nat) :
    ∃ P : Patron k, ∀ d, 0 < d → ∀ i < k, ∀ j < k, Juntos P d i j → a i % d = a j % d := by
  obtain ⟨c, hc, h⟩ := reduccion k a
  obtain ⟨P, eq⟩ := tabla hc
  refine ⟨P, ?_⟩
  intro d hd i hi j hj juntos
  apply (porPotencias hd ..).mpr
  intro q t pq dvd
  have e := juntos q t pq dvd
  rw [eq q pq.1 i hi, eq q pq.1 j hj] at e
  exact h q pq.1 i hi j hj t e

theorem realiza {k : Nat} (P : Patron k) (B : Nat) :
    ∃ a : Nat → Nat, (∀ i, 0 < a i) ∧ (∀ i j, a i = a j → i = j) ∧
    ∀ d, 0 < d → d ≤ B → ∀ i j, (a i % d = a j % d ↔ Juntos P d i j) :=
  realizacion (leer P.val) B

open Classical in
noncomputable def limite (k : Nat) :=
  (((List.range k).filter (fun q => decide (Primo q))).map fun q => q^((k-2)/(q-1))).prod

private theorem incluye {x : Nat} {l : List Nat} (h : x ∈ l) : x ∣ l.prod := by
  induction l with
  | nil => simp at h
  | cons y l ih =>
    rw [List.prod_cons]
    rcases List.mem_cons.mp h with e|m
    · rw [e]; exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_mul_left_of_dvd (ih m) y

/-- La coincidencia de dos etiquetas distintas obliga a d a dividir el límite. -/
theorem soporte {k d i j : Nat} (P : Patron k) (hd : 0 < d)
    (hi : i < k) (hj : j < k) (ne : i ≠ j) (e : Juntos P d i j) : d ∣ limite k := by
  classical
  have h (q t : Nat) (p : Primo q) (dvd : q^t ∣ d) : q^t ∣ limite k := by
    cases t with
    | zero => simp
    | succ t =>
      obtain ⟨cota, inj, _⟩ := P.property q p.1
      have eq := e q (t+1) p dvd
      have lt : t+1 < altura k q := by
        apply Nat.lt_of_not_ge
        intro ge
        have le := Nat.pow_le_pow_right (by have := p.1; omega : q > 0) ge
        rw [Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le (cota i hi) le),
            Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le (cota j hj) le)] at eq
        exact ne (inj i hi j hj eq)
      rw [altura, ite_eq_right (by omega : ¬k ≤ 1)] at lt
      have le := Nat.le_of_lt_succ lt
      have small : q < k := by
        have := (Nat.le_div_iff_mul_le (by have := p.1; omega : 0 < q-1)).mp
          (Nat.le_trans (Nat.succ_pos t) le)
        rw [Nat.one_mul] at this
        omega
      apply Nat.dvd_trans (Nat.pow_dvd_pow q le)
      apply incluye
      exact List.mem_map.mpr ⟨q, List.mem_filter.mpr
        ⟨List.mem_range.mpr small, decide_eq_true p⟩, rfl⟩
  apply Nat.dvd_of_mod_eq_zero
  have eq := (porPotencias hd (limite k) 0).mpr (fun q t p dvd => by
    rw [Nat.zero_mod, Nat.mod_eq_zero_of_dvd (h q t p dvd)])
  exact eq.trans (Nat.zero_mod d)

def potencias (a : Nat → Nat) (p i : Nat) := 2^(a i) % p^2

noncomputable def orden (p : Nat) :=
  if h : p % 2 = 1 then Classical.choose (periodoCuadrado p h) else 1

theorem datosOrden (p : Nat) (h : p % 2 = 1) :
    0 < orden p ∧ orden p ≤ p^2 ∧
      ∀ x y : Nat, (2^x % p^2 = 2^y % p^2 ↔ x % orden p = y % orden p) := by
  simp only [orden, dite_eq_left h]
  exact Classical.choose_spec (periodoCuadrado p h)

/-- Un mismo patrón para todos los cortes. La lista que lo realiza puede variar. -/
theorem cribaA2 (k : Nat) (a : Nat → Nat) :
    ∃ P : Patron k, ∀ Y : Nat, ∃ b : Nat → Nat, (∀ i, 0 < b i) ∧ Function.Injective b ∧
      (∀ p ≤ Y, p % 2 = 1 → ∀ i j, (potencias b p i = potencias b p j ↔ Juntos P (orden p) i j)) ∧
      ∀ s : List Nat, (∀ p ∈ s, p ≤ Y ∧ p % 2 = 1) →
        ∃ F : Fallos k s (potencias b) → Fallos k s (potencias a), Function.Injective F := by
  obtain ⟨P, hp⟩ := refina k a
  refine ⟨P, fun Y => ?_⟩
  obtain ⟨b, pos, inj, copy⟩ := realiza P (Y^2)
  have exacto (p : Nat) (le : p ≤ Y) (odd : p % 2 = 1) (i j : Nat) :
      potencias b p i = potencias b p j ↔ Juntos P (orden p) i j := by
    obtain ⟨hd, cota, eq⟩ := datosOrden p odd
    exact (eq (b i) (b j)).trans (copy _ hd (Nat.le_trans cota (Nat.pow_le_pow_left le 2)) i j)
  refine ⟨b, pos, fun {_ _} e => inj _ _ e, exacto, ?_⟩
  intro s hs
  apply menosFallos
  · intro p h i _
    have := (hs p h).2
    exact Nat.mod_lt _ (Nat.pow_pos (by omega : 0 < p))
  · intro p h i hi j hj e
    obtain ⟨le, odd⟩ := hs p h
    obtain ⟨hd, _, eq⟩ := datosOrden p odd
    exact (eq (a i) (a j)).mpr (hp _ hd i hi j hj ((exacto p le odd i j).mp e))

#print axioms refina
#print axioms realiza
#print axioms soporte
#print axioms datosOrden
#print axioms cribaA2
end Erdos11
