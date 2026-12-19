module

public import Erdos160.Problema

@[expose] public section
namespace Erdos160

def Refleja (n k : Nat) (c : Nat → Nat) : Prop :=
  ∃ σ : Nat → Nat, (∀ x, x < k → σ x < k ∧ σ (σ x) = x) ∧
    ∀ i, 1 ≤ i → i ≤ n → c (n+1-i) = σ (c i)

def Simetrica (n k : Nat) : Prop := ∃ c, Colorea n k c ∧ Refleja n k c

def permutar (p x : Nat) : Nat :=
  if x = 0 ∨ 2*p < x then x else if x % 2 = 1 then x+1 else x-1

abbrev Testigo (n k p : Nat) (w : List Nat) : Prop :=
  Prueba n k w ∧
  (∀ x ∈ List.range k, permutar p x < k ∧ permutar p (permutar p x) = x) ∧
  ∀ i ∈ List.range n, pintar w (n-i) = permutar p (pintar w (i+1))

theorem testigoSimetrico {n k p : Nat} {w : List Nat} (h : Testigo n k p w) :
    Colorea n k (pintar w) ∧ Refleja n k (pintar w) := by
  refine ⟨desdeLista h.1, permutar p, fun x hx => h.2.1 x (List.mem_range.mpr hx), ?_⟩
  intro i hi hin
  have eq := h.2.2 (i-1) (List.mem_range.mpr (by omega))
  rwa [show n-(i-1) = n+1-i by omega, show i-1+1 = i by omega] at eq

def r1 : List Nat :=
  [2, 3, 6, 0, 5, 0, 2, 5, 6, 1, 2, 2, 0, 4, 5, 4, 0, 0, 1, 2, 1, 4, 4, 6,
   3, 2, 3, 6, 1, 3, 6, 3, 5, 5, 1, 0, 2, 5, 5, 4, 6, 4, 2, 6, 4, 1, 4, 6,
   3, 3, 2, 1, 2, 0, 0, 3, 5, 3, 0, 1, 1, 2, 6, 5, 1, 0, 5, 0, 6, 4, 1]

def r2 : List Nat :=
  [2, 3, 6, 0, 5, 0, 4, 5, 6, 1, 2, 2, 0, 4, 5, 4, 0, 0, 1, 2, 1, 4, 4, 6,
   3, 2, 3, 6, 1, 3, 6, 3, 5, 5, 1, 0, 2, 5, 5, 4, 6, 4, 2, 6, 4, 1, 4, 6,
   3, 3, 2, 1, 2, 0, 0, 3, 5, 3, 0, 1, 1, 2, 6, 5, 3, 0, 5, 0, 6, 4, 1]

def r3 : List Nat :=
  [4, 1, 1, 3, 0, 3, 5, 2, 2, 6, 1, 5, 5, 0, 2, 4, 0, 0, 6, 2, 3, 3, 6, 4,
   4, 1, 5, 3, 6, 5, 1, 5, 3, 1, 1, 0, 2, 2, 4, 6, 2, 6, 5, 4, 6, 2, 3, 3,
   5, 4, 4, 1, 5, 0, 0, 3, 1, 0, 6, 6, 2, 5, 1, 1, 6, 4, 0, 4, 2, 2, 3]

def r8 : List Nat :=
  [4, 3, 1, 1, 6, 0, 1, 6, 7, 3, 2, 0, 0, 1, 3, 0, 0, 7, 2, 2, 3, 5, 6, 6,
   7, 4, 6, 5, 5, 7, 1, 5, 4, 4, 3, 2, 3, 1, 1, 0, 2, 2, 4, 1, 4, 3, 3, 6,
   2, 7, 6, 6, 5, 3, 7, 5, 5, 6, 4, 1, 1, 7, 0, 0, 4, 2, 0, 0, 1, 4, 7, 5,
   2, 0, 5, 2, 2, 4, 3]


theorem ejemplos71 : Testigo 71 7 2 r1 ∧ Testigo 71 7 2 r2 ∧ Testigo 71 7 3 r3 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

theorem simetrica71 : Simetrica 71 7 :=
  ⟨pintar r1, testigoSimetrico ejemplos71.1⟩

theorem simetrica79 : Simetrica 79 8 :=
  ⟨pintar r8, testigoSimetrico (p:=3) (by decide +kernel)⟩

theorem recortar {n k t : Nat} {c : Nat → Nat} (h : Colorea (n+2*t) k c)
    (r : Refleja (n+2*t) k c) :
    Colorea n k (fun i => c (i+t)) ∧ Refleja n k (fun i => c (i+t)) := by
  obtain ⟨σ, hσ, hr⟩ := r
  refine ⟨⟨fun i hi hin => h.1 (i+t) (by omega) (by omega), ?_⟩, σ, hσ, ?_⟩
  · intro a d ha hd hl
    have e := h.2 (a+t) d (by omega) hd (by omega)
    rw [show a+t+d = a+d+t by omega, show a+t+2*d = a+2*d+t by omega,
        show a+t+3*d = a+3*d+t by omega] at e
    exact e
  · intro i hi hin
    have e := hr (i+t) (by omega) (by omega)
    rwa [show n+2*t+1-(i+t) = n+1-i+t by omega] at e

theorem dos (a b c d x y : Nat) (ha : a=x ∨ a=y) (hb : b=x ∨ b=y) (hc : c=x ∨ c=y)
    (hd : d=x ∨ d=y) : [a,b,c,d].eraseDups.length < 3 := by
  by_cases h : x = y
  · subst y
    simp at ha hb hc hd
    subst a b c d
    simp [List.eraseDups, List.eraseDupsBy, List.eraseDupsBy.loop]
  · have hx : (x == y) = false := by simp [h]
    have hy : (y == x) = false := by simp [Ne.symm h]
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
      rcases hc with rfl | rfl <;> rcases hd with rfl | rfl <;>
      simp [hx, hy, List.eraseDups, List.eraseDupsBy, List.eraseDupsBy.loop]

abbrev Bloqueada (w : List Nat) : Prop :=
  ∀ z ∈ List.range 7, ∃ d ∈ List.range 24, 1 ≤ d ∧ ∃ y ∈ List.range 7,
    (pintar w (72-3*d) = z ∨ pintar w (72-3*d) = y) ∧
    (pintar w (72-2*d) = z ∨ pintar w (72-2*d) = y) ∧
    (pintar w (72-d) = z ∨ pintar w (72-d) = y)

theorem bloqueadas : Bloqueada r1 ∧ Bloqueada r2 ∧ Bloqueada r3 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

def Renombra (w : List Nat) (c : Nat → Nat) : Prop :=
  ∃ f : Nat → Nat, (∀ x, x < 7 → ∃ z, z < 7 ∧ f z = x) ∧
    ∀ i, 1 ≤ i → i ≤ 71 → c i = f (pintar w i)

theorem noProlonga {w : List Nat} {c : Nat → Nat} (b : Bloqueada w)
    (r : Renombra w c) (h : Colorea 72 7 c) : False := by
  obtain ⟨f, sobre, hr⟩ := r
  obtain ⟨z, hz, eq⟩ := sobre (c 72) (h.1 72 (by decide) (by decide))
  obtain ⟨d, hd, hd1, y, _, h1, h2, h3⟩ := b z (List.mem_range.mpr hz)
  have hd24 := List.mem_range.mp hd
  have paso (i : Nat) (hi : 1 ≤ i) (hin : i ≤ 71)
      (ho : pintar w i = z ∨ pintar w i = y) : c i = f z ∨ c i = f y := by
    rw [hr i hi hin]
    exact ho.imp (congrArg f) (congrArg f)
  have fila := h.2 (72-3*d) d (by omega) hd1 (by omega)
  rw [show 72-3*d+d = 72-2*d by omega, show 72-3*d+2*d = 72-d by omega,
      show 72-3*d+3*d = 72 by omega] at fila
  exact Nat.not_lt.mpr fila (dos _ _ _ _ (f z) (f y)
    (paso _ (by omega) (by omega) h1) (paso _ (by omega) (by omega) h2)
    (paso _ (by omega) (by omega) h3) (Or.inl eq.symm))

/-- Hipótesis finita comprobada por las dos enumeraciones externas. -/
def Clasificacion71 : Prop :=
  ∀ c, Colorea 71 7 c → Refleja 71 7 c → Renombra r1 c ∨ Renombra r2 c ∨ Renombra r3 c

theorem limiteImpar (clasificacion : Clasificacion71) (t : Nat) :
    ¬ Simetrica (73+2*t) 7 := by
  rintro ⟨c, hc, hr⟩
  rw [show 73+2*t = 71+2*(t+1) by omega] at hc hr
  obtain ⟨h, r⟩ := recortar (n:=71) (t:=t+1) hc hr
  have ext : Colorea 72 7 (fun i => c (i+(t+1))) := by
    refine ⟨fun i hi hin => hc.1 _ (by omega) (by omega), ?_⟩
    intro a d ha hd had
    have e := hc.2 (a+(t+1)) d (by omega) hd (by omega)
    rw [show a+(t+1)+d = a+d+(t+1) by omega, show a+(t+1)+2*d = a+2*d+(t+1) by omega,
        show a+(t+1)+3*d = a+3*d+(t+1) by omega] at e
    exact e
  rcases clasificacion _ h r with h1 | h2 | h3
  · exact noProlonga bloqueadas.1 h1 ext
  · exact noProlonga bloqueadas.2.1 h2 ext
  · exact noProlonga bloqueadas.2.2 h3 ext

theorem minimoReflexion79 (clasificacion : Clasificacion71) :
    Simetrica 79 8 ∧ ¬ Simetrica 79 7 :=
  ⟨simetrica79, limiteImpar clasificacion 3⟩

#print axioms testigoSimetrico
#print axioms ejemplos71
#print axioms simetrica71
#print axioms simetrica79
#print axioms recortar
#print axioms dos
#print axioms bloqueadas
#print axioms noProlonga
#print axioms limiteImpar
#print axioms minimoReflexion79

end Erdos160
