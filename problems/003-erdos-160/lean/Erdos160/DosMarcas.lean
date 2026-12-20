module

public import Erdos160.Ausencias
public import Erdos160.Pesos

@[expose] public section
namespace Erdos160.DosMarcas
open Ausencias

def Exactas (m : Nat) (c : Nat → Nat) (z p q : Nat) : Prop :=
  ∀ i, 1 ≤ i → i ≤ m → (c i = z ↔ i = p ∨ i = q)

/-- El recorte desde s+1 tiene longitud n y las dos marcas están en t y t+d.
    m es la primera longitud agotada al ampliarlo por los dos extremos. -/
def Agotada (l u n t m : Nat) : Prop :=
  ∀ c, Colorea m 7 c → ∀ s d z, s+n ≤ m → l ≤ d → d ≤ u → z < 7 →
    ¬ Exactas m c z (s+t) (s+t+d)

private theorem tramo {n m s : Nat} {c : Nat → Nat} (h : Colorea n 7 c)
    (hs : s+m ≤ n) : Colorea m 7 (fun i => c (s+i)) := by
  refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
  intro i d hi hd hb
  simpa only [Nat.add_assoc] using h.2 (s+i) d (by omega) hd (by omega)

private theorem quitar {l u n t m z p q : Nat} {c : Nat → Nat}
    (a : Agotada l u n t m) (h : Colorea 79 7 c) (hz : z < 7)
    (e : Exactas 79 c z p q) (hl : p+l ≤ q) (hu : q ≤ p+u)
    (ht : t ≤ p) (hr : p+n ≤ 79+t) (hn : n ≤ m) (hm : m ≤ 79) : False := by
  let b := min (p-t) (79-m)
  have hb : b ≤ p-t ∧ b+m ≤ 79 ∧ p-t+n ≤ b+m := by unfold b; omega
  apply a _ (tramo h hb.2.1) (p-t-b) (q-p) z (by omega) (by omega) (by omega) hz
  intro i hi hj
  change c (b+i) = z ↔ _
  rw [e (b+i) (by omega) (by omega)]
  omega

private theorem invertir {c : Nat → Nat} (h : Colorea 79 7 c) :
    Colorea 79 7 (fun i => c (80-i)) := by
  refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
  intro i d hi hd hb
  have r := h.2 (80-(i+3*d)) d (by omega) hd (by omega)
  rw [show 80-(i+3*d)+d = 80-(i+2*d) by omega,
    show 80-(i+3*d)+2*d = 80-(i+d) by omega, show 80-(i+3*d)+3*d = 80-i by omega] at r
  have ok (j : Nat) (a : 1 ≤ j) (b : j ≤ 79) : c (80-j) ∈ List.range 7 :=
    List.mem_range.mpr (h.1 _ (by omega) (by omega))
  exact Pesos.invertir _ (ok _ (by omega) hb) _ (ok _ (by omega) (by omega))
    _ (ok _ (by omega) (by omega)) _ (ok i hi (by omega)) r

def Recortes : Prop :=
  Agotada 1 8 57 36 62 ∧ Agotada 9 18 60 31 62 ∧
  Agotada 19 26 66 27 66 ∧ Agotada 27 38 68 21 68

private theorem orientado {z p q : Nat} {c : Nat → Nat} (r : Recortes)
    (h : Colorea 79 7 c) (hz : z < 7) (e : Exactas 79 c z p q)
    (hp : 21 ≤ p) (hpq : p < q) (hq : q ≤ 59) (o : 80 ≤ p+q) : False := by
  obtain ⟨a,b,c₁,d⟩ := r
  by_cases u : q ≤ p+8
  · exact quitar a h hz e (by omega) u (by omega) (by omega) (by decide) (by decide)
  by_cases v : q ≤ p+18
  · exact quitar b h hz e (by omega) v (by omega) (by omega) (by decide) (by decide)
  by_cases w : q ≤ p+26
  · exact quitar c₁ h hz e (by omega) w (by omega) (by omega) (by decide) (by decide)
  exact quitar d h hz e (by omega) (by omega) hp (by omega) (by decide) (by decide)

theorem tres (hc : Cubre 60 datos) (ha : CubreAisladas) (r : Recortes)
    {c : Nat → Nat} (h : Colorea 79 7 c) (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 79 ∧ c i = z ∧ c j = z ∧ c k = z := by
  obtain ⟨p,q,hp,hpq,hq,ep,eq⟩ := dosEn59 hc ha h (by decide) (s := 0) (by decide) z hz
  simp only [Nat.zero_add] at ep eq
  apply Classical.byContradiction
  intro neg
  have e : Exactas 79 c z p q := by
    intro i hi hj
    constructor
    · intro ei
      by_cases a : i < p
      · exact False.elim (neg ⟨i,p,q,hi,a,hpq,by omega,ei,ep,eq⟩)
      by_cases b : q < i
      · exact False.elim (neg ⟨p,q,i,hp,hpq,b,hj,ep,eq,ei⟩)
      by_cases f : p < i ∧ i < q
      · exact False.elim (neg ⟨p,i,q,hp,f.1,f.2,by omega,ep,ei,eq⟩)
      omega
    · rintro (rfl | rfl) <;> assumption
  obtain ⟨i,j,hi,hij,hj,ei,ej⟩ := dosEn59 hc ha h (by decide) (s := 20) (by decide) z hz
  have a := (e (20+i) (by omega) (by omega)).mp ei
  have b := (e (20+j) (by omega) (by omega)).mp ej
  have h₁ : 21 ≤ p := by omega
  by_cases o : 80 ≤ p+q
  · exact orientado r h hz e h₁ hpq hq o
  apply orientado (p := 80-q) (q := 80-p) r (invertir h) hz _ (by omega) (by omega)
    (by omega) (by omega)
  intro k hk hk'
  change c (80-k) = z ↔ _
  rw [e _ (by omega) (by omega)]
  omega

theorem tresEn79 (hc : Cubre 60 datos) (ha : CubreAisladas) (r : Recortes)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hs : s+79 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 79 ∧ c (s+i) = z ∧ c (s+j) = z ∧ c (s+k) = z :=
  tres hc ha r (tramo h hs) z hz

#print axioms tres
#print axioms tresEn79
end Erdos160.DosMarcas
