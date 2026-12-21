module

public import Erdos11.Modulos

@[expose] public section
namespace Erdos11

-- Producto de 2^k enteros consecutivos, en árbol para la evaluación en el núcleo.
def tramo26 (k a : Nat) : Nat :=
  match k with
  | 0 => a
  | t+1 => tramo26 t a * tramo26 t (a+2^t)

private theorem contiene (k a n : Nat) (lo : a ≤ n) (hi : n < a + 2^k) : n ∣ tramo26 k a := by
  induction k generalizing a with
  | zero =>
    rw [Nat.pow_zero] at hi
    rw [tramo26, show a = n by omega]
    exact Nat.dvd_refl _
  | succ k ih =>
    rw [tramo26]
    rw [Nat.pow_succ] at hi
    by_cases h : n < a + 2^k
    · exact Nat.dvd_mul_right_of_dvd (ih a lo h) _
    · exact Nat.dvd_mul_left_of_dvd (ih _ (by omega) (by omega)) _

-- Basta un testigo entre dos cuadrados. Las desigualdades se comprueban en pieza.
private def raiz (f : Nat) :=
  (List.range 30).foldl (fun x _ => min x ((x+f/x)/2)) 4194304

private def pieza (k f : Nat) : Prop :=
  f < (2^k+1)^3 ∧ Nat.gcd f (tramo26 k 2) = 1 ∧
  raiz f * raiz f < f ∧ f < (raiz f+1)*(raiz f+1)

private instance (k f : Nat) : Decidable (pieza k f) := by unfold pieza; infer_instance

private theorem sinCuadrado {k f p : Nat} (ok : pieza k f) (hp : 2 ≤ p) : ¬p^2 ∣ f := by
  obtain ⟨tope, cop, lo, hi⟩ := ok
  have grande (d : Nat) (hd : 2 ≤ d) (dvd : d ∣ f) : 2^k+1 ≤ d := by
    apply Classical.byContradiction
    intro h
    have := Nat.gcd_eq_one_iff.mp cop d dvd (contiene k 2 d hd (by omega))
    omega
  rintro ⟨r, hr⟩
  have hg := grande p hp (by rw [hr, Nat.pow_two, Nat.mul_assoc]; exact Nat.dvd_mul_right ..)
  have rg : 2 ≤ r := by
    rcases (show r = 0 ∨ r = 1 ∨ 2 ≤ r by omega) with z|z|z
    · rw [z, Nat.mul_zero] at hr; omega
    · rw [z, Nat.mul_one, Nat.pow_two] at hr
      rcases Nat.lt_or_ge (raiz f) p with h|h
      · have a := Nat.mul_self_le_mul_self (show raiz f + 1 ≤ p from h)
        rw [← hr] at a
        exact ((Nat.not_le_of_lt hi) a).elim
      · have := Nat.mul_self_le_mul_self h; omega
    · exact z
  have h := grande r rg (by rw [hr]; exact Nat.dvd_mul_left ..)
  exact (Nat.not_le_of_lt tope) (by
    rw [hr, Nat.pow_succ (2^k+1)]
    exact Nat.mul_le_mul (Nat.pow_le_pow_left hg 2) h)

private def total (l : List (Nat × Nat)) := (l.map Prod.snd).prod

private def valido : List (Nat × Nat) → Bool
  | [] => true
  | (k,f)::l => decide (pieza k f ∧ Nat.gcd f (total l) = 1) && valido l

private theorem coprimo {p n : Nat} (hp : Primo p) (h : ¬p ∣ n) : Nat.gcd p n = 1 :=
  Nat.gcd_eq_one_iff.mpr fun d a b => (hp.2 d a).resolve_right (fun e => h (e ▸ b))

private theorem limpio {p : Nat} (hp : Primo p) (l : List (Nat × Nat)) (ok : valido l) :
    ¬p^2 ∣ total l := by
  induction l with
  | nil =>
    exact Nat.not_dvd_of_pos_of_lt (by decide)
      (Nat.lt_of_lt_of_le (by decide : 1 < 2^2) (Nat.pow_le_pow_left hp.1 _))
  | cons a l ih =>
    obtain ⟨k,f⟩ := a
    simp only [valido, Bool.and_eq_true, decide_eq_true_eq] at ok
    obtain ⟨⟨piezaF, cop⟩, resto⟩ := ok
    intro dvd
    change p^2 ∣ f * total l at dvd
    by_cases h : p ∣ f
    · have h' : ¬p ∣ total l := fun e => (Nat.ne_of_gt hp.1) (Nat.gcd_eq_one_iff.mp cop p h e)
      rw [Nat.mul_comm, ← Nat.dvd_gcd_mul_iff_dvd_mul,
        Nat.gcd_pow_left_of_gcd_eq_one (coprimo hp h'), Nat.one_mul] at dvd
      exact sinCuadrado piezaF hp.1 dvd
    · rw [← Nat.dvd_gcd_mul_iff_dvd_mul,
        Nat.gcd_pow_left_of_gcd_eq_one (coprimo hp h), Nat.one_mul] at dvd
      exact ih resto dvd

private def piezas : List (Nat × Nat) :=
  [(3, [11,13,17,19,23,29,31,37,41,43,47,53,59,71,73,79,89,97,103,109,113,127,151,
        157,223,233,241,251,257,331,337,397,431,601,631,673,683]),
   (6, [881,1103,1613,1801,2089,2113,2143,2351,2731,3191,4051,4513,5419,6361,8191,
        9719,11119,13367,23311,32377,43691,61681,65537,69431,87211,121369,122921,
        131071,174763,178481,179951,201961,262657]),
   (11,[524287,599479,1212847,2099863,2796203,3033169,13264529,15790321,20394401,164511353,
        616318177,2147483647]),
   (15,[3203431780337,4432676798593])].flatMap fun (k,l) => l.map (k,·)

set_option maxHeartbeats 1500000 in
private theorem datos : valido piezas ∧
    ((List.range 59).all (fun i => (105^4 * total piezas) % (2^(i+1)-1) == 0)) := by
  decide +kernel

/-- La criba de B hasta 7 es exacta en cuanto a todas las colisiones. -/
theorem cola26 {p d : Nat} (hp : Primo p) (grande : 11 ≤ p) (lo : 0 < d) (hi : d ≤ 59) :
    ¬p^2 ∣ 2^d-1 := by
  have h := List.all_eq_true.mp datos.2 (d-1) (List.mem_range.mpr (by omega))
  simp only [beq_iff_eq, Nat.sub_add_cancel lo] at h
  have cop : Nat.gcd p 105 = 1 := by
    rw [show 105 = 3*(5*7) by decide,
        Nat.gcd_mul_right_right_of_gcd_eq_one (coprimo hp (Nat.not_dvd_of_pos_of_lt
          (by decide : 0 < 3) (by omega))),
        Nat.gcd_mul_right_right_of_gcd_eq_one (coprimo hp (Nat.not_dvd_of_pos_of_lt
          (by decide : 0 < 5) (by omega)))]
    exact coprimo hp (Nat.not_dvd_of_pos_of_lt (by decide) (by omega))
  intro e
  have dv := Nat.dvd_trans e (Nat.dvd_of_mod_eq_zero h)
  rw [← Nat.dvd_gcd_mul_iff_dvd_mul, Nat.gcd_pow_left_of_gcd_eq_one
    (Nat.gcd_pow_right_of_gcd_eq_one cop), Nat.one_mul] at dv
  exact limpio hp piezas datos.1 dv

private theorem coprimoTramo {p : Nat} (hp : Primo p) (k a : Nat) (pos : 0 < a)
    (hi : a + 2^k ≤ p) : Nat.gcd p (tramo26 k a) = 1 := by
  induction k generalizing a with
  | zero =>
    rw [tramo26]
    rw [Nat.pow_zero] at hi
    exact coprimo hp (Nat.not_dvd_of_pos_of_lt pos hi)
  | succ k ih =>
    rw [Nat.pow_succ] at hi
    rw [tramo26, Nat.gcd_mul_right_right_of_gcd_eq_one (ih a pos (by omega))]
    exact ih _ (by omega) (by omega)

/-- Para una cota superior basta incluir todos los primos en la suma. -/
def candidatos26 := (List.range' 11 3990).filter fun n =>
  n.gcd (tramo26 (if n ≤ 65 then 3 else 6) 2) == 1

theorem incluye26 {p : Nat} (hp : Primo p) (lo : 11 ≤ p) (hi : p ≤ 4000) :
    p ∈ candidatos26 := by
  apply List.mem_filter.mpr
  refine ⟨List.mem_range'_1.mpr ⟨lo, by omega⟩, ?_⟩
  apply beq_iff_eq.mpr
  apply coprimoTramo hp _ _ (by decide)
  split <;> simp <;> omega

/-- Redondeo al alza a milmillonésimas. 250000 corresponde a 1/4000. -/
def cotaConResto (resto : Nat) : Nat → Nat
  | 0 => 10^9
  | i+1 =>
    let q := cotaConResto resto i
    candidatos26.foldl (fun w p =>
      let d := p*p*q+i*(10^9-q)
      w+(10^9*q+d-1)/d) resto

def cota26 := cotaConResto 250000

set_option maxHeartbeats 1500000 in
theorem cocientes26 (m : Nat) (hm : m ≤ 26) :
    0 < cota26 m ∧ cota26 m ≤ 10^9 ∧
    (17 ≤ m → 140*cota26 m < 10^9) ∧ (18 ≤ m → 149*cota26 m < 10^9) := by
  have tabla : ((List.range 27).all fun i => decide (0 < cota26 i ∧ cota26 i ≤ 10^9 ∧
      (17 ≤ i → 140*cota26 i < 10^9) ∧ (18 ≤ i → 149*cota26 i < 10^9))) = true := by
    decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp tabla m (List.mem_range.mpr (by omega)))

#print axioms incluye26
#print axioms cocientes26
#print axioms cola26
end Erdos11
