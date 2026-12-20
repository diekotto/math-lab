module

public import Erdos160.Ausencias
public import Erdos160.Solitarias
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

private theorem quitar {N l u n t m z p q : Nat} {c : Nat → Nat}
    (a : Agotada l u n t m) (h : Colorea N 7 c) (hz : z < 7)
    (e : Exactas N c z p q) (hl : p+l ≤ q) (hu : q ≤ p+u)
    (ht : t ≤ p) (hr : p+n ≤ N+t) (hn : n ≤ m) (hm : m ≤ N) : False := by
  let b := min (p-t) (N-m)
  have hb : b ≤ p-t ∧ b+m ≤ N ∧ p-t+n ≤ b+m := by unfold b; omega
  apply a _ (tramo h hb.2.1) (p-t-b) (q-p) z (by omega) (by omega) (by omega) hz
  intro i hi hj
  change c (b+i) = z ↔ _
  rw [e (b+i) (by omega) (by omega)]
  omega

private theorem invertir {N : Nat} {c : Nat → Nat} (h : Colorea N 7 c) :
    Colorea N 7 (fun i => c (N+1-i)) := by
  refine ⟨fun i a b => h.1 _ (by omega) (by omega), ?_⟩
  intro i d hi hd hb
  have r := h.2 (N+1-(i+3*d)) d (by omega) hd (by omega)
  rw [show N+1-(i+3*d)+d = N+1-(i+2*d) by omega,
    show N+1-(i+3*d)+2*d = N+1-(i+d) by omega, show N+1-(i+3*d)+3*d = N+1-i by omega] at r
  have ok (j : Nat) (a : 1 ≤ j) (b : j ≤ N) : c (N+1-j) ∈ List.range 7 :=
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

private theorem universal {N L : Nat} (hn : L ≤ N)
    (dos : ∀ {s : Nat} {c : Nat → Nat}, Colorea N 7 c → s+L ≤ N → ∀ z, z < 7 →
      ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ L ∧ c (s+i) = z ∧ c (s+j) = z)
    (excluir : ∀ {z p q} {v : Nat → Nat}, Colorea N 7 v → z < 7 → Exactas N v z p q →
      N+1-L ≤ p → p < q → q ≤ L → N+1 ≤ p+q → False)
    {c : Nat → Nat} (h : Colorea N 7 c) (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ N ∧ c i = z ∧ c j = z ∧ c k = z := by
  obtain ⟨p,q,hp,hpq,hq,ep,eq⟩ := dos h (s := 0) (by omega) z hz
  simp only [Nat.zero_add] at ep eq
  apply Classical.byContradiction
  intro neg
  have e : Exactas N c z p q := by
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
  obtain ⟨i,j,hi,hij,hj,ei,ej⟩ := dos h (s := N-L) (by omega) z hz
  have a := (e (N-L+i) (by omega) (by omega)).mp ei
  have b := (e (N-L+j) (by omega) (by omega)).mp ej
  have h₁ : N+1-L ≤ p := by omega
  by_cases o : N+1 ≤ p+q
  · exact excluir h hz e h₁ hpq hq o
  apply excluir (p := N+1-q) (q := N+1-p) (invertir h) hz _ (by omega) (by omega)
    (by omega) (by omega)
  intro k hk hk'
  change c (N+1-k) = z ↔ _
  rw [e _ (by omega) (by omega)]
  omega

theorem tres (hc : Cubre 60 datos) (ha : CubreAisladas) (r : Recortes)
    {c : Nat → Nat} (h : Colorea 79 7 c) (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 79 ∧ c i = z ∧ c j = z ∧ c k = z :=
  universal (L := 59) (by decide) (fun h => dosEn59 hc ha h (by decide))
    (orientado r) h z hz

theorem tresEn79 (hc : Cubre 60 datos) (ha : CubreAisladas) (r : Recortes)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hs : s+79 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 79 ∧ c (s+i) = z ∧ c (s+j) = z ∧ c (s+k) = z :=
  tres hc ha r (tramo h hs) z hz

def Recortes73 : Prop :=
  Agotada 1 14 60 45 60 ∧ Agotada 4 8 60 33 62 ∧
  Agotada 14 24 61 28 63 ∧ Agotada 22 32 65 24 65 ∧ Agotada 34 44 67 15 67

private theorem orientado73 {z p q : Nat} {c : Nat → Nat} (r : Recortes) (r' : Recortes73)
    (h : Colorea 73 7 c) (hz : z < 7) (e : Exactas 73 c z p q)
    (hp : 15 ≤ p) (hpq : p < q) (hq : q ≤ 59) (o : 74 ≤ p+q) : False := by
  obtain ⟨a,b,c₁,d⟩ := r
  obtain ⟨e₁,f,g,i,j⟩ := r'
  have fuera {l u n t m : Nat} (a : Agotada l u n t m) (hm : n ≤ m ∧ m ≤ 73) :
      ¬ (p+l ≤ q ∧ q ≤ p+u ∧ t ≤ p ∧ p+n ≤ 73+t) :=
    fun v => quitar a h hz e v.1 v.2.1 v.2.2.1 v.2.2.2 hm.1 hm.2
  have ha := fuera a (by decide)
  have hb := fuera b (by decide)
  have hc := fuera c₁ (by decide)
  have hd := fuera d (by decide)
  have he := fuera e₁ (by decide)
  have hf := fuera f (by decide)
  have hg := fuera g (by decide)
  have hi := fuera i (by decide)
  have hj := fuera j (by decide)
  omega

theorem tresEn73 (hc : Cubre 60 datos) (ha : CubreAisladas) (r : Recortes) (r' : Recortes73)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hs : s+73 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 73 ∧ c (s+i) = z ∧ c (s+j) = z ∧ c (s+k) = z :=
  universal (L := 59) (by decide) (fun h => dosEn59 hc ha h (by decide))
    (orientado73 r r') (tramo h hs) z hz

abbrev Corte := Nat × Nat × Nat × Nat × Nat

def agotado (v : Corte) := Agotada v.1 v.2.1 v.2.2.1 v.2.2.2.1 v.2.2.2.2

private def previos : List Corte :=
  [(1,8,57,36,62), (9,18,60,31,62), (19,26,66,27,66), (27,38,68,21,68),
   (1,14,60,45,60), (4,8,60,33,62), (14,24,61,28,63), (22,32,65,24,65), (34,44,67,15,67)]

def nuevos : List Corte :=
  [(32,33,71,20,71), (26,26,71,23,71), (20,21,71,26,71), (18,18,71,27,71),
   (12,13,71,30,71), (8,8,71,32,71), (2,3,71,35,71), (9,10,70,43,70)]

def Recortes71 : Prop := ∀ v ∈ nuevos, agotado v

private theorem cobertura :
    ∀ p ∈ List.range 54, ∀ q ∈ List.range 54, 19 ≤ p → p < q → 72 ≤ p+q →
    ∃ v ∈ previos ++ nuevos, p+v.1 ≤ q ∧ q ≤ p+v.2.1 ∧ v.2.2.2.1 ≤ p ∧
        p+v.2.2.1 ≤ 71+v.2.2.2.1 ∧ v.2.2.1 ≤ v.2.2.2.2 ∧ v.2.2.2.2 ≤ 71 := by
  decide +kernel

private theorem orientado71 {z p q : Nat} {c : Nat → Nat} (r : Recortes) (r' : Recortes73)
    (r'' : Recortes71) (h : Colorea 71 7 c) (hz : z < 7) (e : Exactas 71 c z p q)
    (hp : 19 ≤ p) (hpq : p < q) (hq : q ≤ 53) (o : 72 ≤ p+q) : False := by
  have ant : ∀ v ∈ previos, agotado v := by
    obtain ⟨a,b,c₁,d⟩ := r
    obtain ⟨e₁,f,g,i,j⟩ := r'
    simp only [previos, List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
    exact ⟨a,b,c₁,d,e₁,f,g,i,j⟩
  obtain ⟨v,hv,hl,hu,ht,hr,hn,hm⟩ := cobertura p (List.mem_range.mpr (by omega))
    q (List.mem_range.mpr (by omega)) hp hpq o
  have ha : agotado v := (List.mem_append.mp hv).elim (ant v) (r'' v)
  exact quitar ha h hz e hl hu ht hr hn hm

theorem tresEn71 (ha : Solitarias.Catalogo)
    (r : Recortes) (r' : Recortes73) (r'' : Recortes71)
    {n s : Nat} {c : Nat → Nat} (h : Colorea n 7 c) (hs : s+71 ≤ n)
    (z : Nat) (hz : z < 7) :
    ∃ i j k, 1 ≤ i ∧ i < j ∧ j < k ∧ k ≤ 71 ∧ c (s+i) = z ∧ c (s+j) = z ∧ c (s+k) = z :=
  universal (L := 53) (by decide) (fun h => Solitarias.dosEn53 ha h (by decide))
    (orientado71 r r' r'') (tramo h hs) z hz

#print axioms tresEn71
#print axioms tres
#print axioms tresEn79
#print axioms tresEn73
end Erdos160.DosMarcas
