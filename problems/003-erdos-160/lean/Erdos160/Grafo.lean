module

@[expose] public section
namespace Erdos160.Grafo

abbrev Punto := Nat × Nat

def sitio (p : Punto) := 2*7^p.1 + 7^p.2

private def resto (i t : Nat) := if t ≤ i then 7^(i-t) else 0
private def digito (i t : Nat) : Nat := if i = t then 1 else 0
private def cola (p : Punto) (t : Nat) := 2*resto p.1 t + resto p.2 t
private def cifra (p : Punto) (t : Nat) := 2*digito p.1 t + digito p.2 t

private theorem paso (i t : Nat) : resto i t = digito i t + 7*resto i (t+1) := by
  rcases Nat.lt_trichotomy i t with h|rfl|h
  · simp [resto, digito, Nat.ne_of_lt h, Nat.not_le.mpr h,
      Nat.not_le.mpr (show i < t+1 by omega)]
  · simp [resto, digito, Nat.not_le.mpr (show i < i+1 by omega)]
  · simp only [resto, digito, ite_eq_left (show t ≤ i by omega), ite_eq_right (show i ≠ t by omega),
      ite_eq_left (show t+1 ≤ i by omega), Nat.zero_add]
    rw [show i-t = (i-(t+1))+1 by omega, Nat.pow_succ, Nat.mul_comm]

private theorem partir (p : Punto) (t : Nat) : cola p t = cifra p t + 7*cola p (t+1) := by
  unfold cola cifra
  rw [paso p.1 t, paso p.2 t]
  omega

private theorem tope (p : Punto) (t : Nat) : cifra p t ≤ 3 := by
  unfold cifra digito
  split <;> split <;> omega

/-- Al sumar dos posiciones en base siete nunca hay acarreo. -/
private theorem suma {p q r s : Punto} (h : sitio p + sitio q = sitio r + sitio s) (t : Nat) :
    cifra p t + cifra q t = cifra r t + cifra s t := by
  have hc : cola p t + cola q t = cola r t + cola s t := by
    induction t with
    | zero => simpa [cola, resto, sitio] using h
    | succ t ih =>
      rw [partir p t, partir q t, partir r t, partir s t] at ih
      have := tope p t
      have := tope q t
      have := tope r t
      have := tope s t
      omega
  rw [partir p t, partir q t, partir r t, partir s t] at hc
  have := tope p t
  have := tope q t
  have := tope r t
  have := tope s t
  omega

private theorem mayor {p q : Punto} (h : p ≠ q) : ∃ t, cifra q t < cifra p t := by
  by_cases hu : p.1 = q.1
  · have ne : q.2 ≠ p.2 := fun hx => h (Prod.ext hu hx.symm)
    exact ⟨p.2, by simp [cifra, digito, hu, ne]⟩
  · refine ⟨p.1, ?_⟩
    simp [cifra, digito, Ne.symm hu]
    split <;> split <;> omega

theorem inyectiva {p q : Punto} (h : sitio p = sitio q) : p = q := by
  apply Classical.byContradiction
  intro ne
  obtain ⟨t,ht⟩ := mayor ne
  have := suma (p:=p) (q:=p) (r:=q) (s:=q) (by rw [h]) t
  omega

private theorem extremo {p q r s : Punto} (ha : sitio p + sitio r = sitio q + sitio q)
    (hb : sitio q + sitio s = sitio r + sitio r) (ne : p ≠ s) : p.1 = p.2 := by
  obtain ⟨t,ht⟩ := mayor ne
  have := suma ha t
  have := suma hb t
  have := tope p t
  have grande : cifra p t = 3 := by omega
  unfold cifra digito at grande
  split at grande <;> split at grande <;> omega

theorem recta {p q r s : Punto} (ha : sitio p + sitio r = sitio q + sitio q)
    (hb : sitio q + sitio s = sitio r + sitio r) (ne : sitio p < sitio s) :
    p.1 = p.2 ∧ s.1 = s.2 ∧ q = (p.1,s.1) ∧ r = (s.1,p.1) ∧ p.1 ≠ s.1 := by
  have dif : p ≠ s := fun eq => (Nat.ne_of_lt ne) (congrArg sitio eq)
  have f := extremo ha hb dif
  have g := extremo (p:=s) (q:=r) (r:=q) (s:=p)
    (by rw [Nat.add_comm]; exact hb) (by rw [Nat.add_comm]; exact ha) dif.symm
  refine ⟨f,g,inyectiva ?_,inyectiva ?_,fun eq => dif (Prod.ext eq (by omega))⟩
  all_goals
    simp only [sitio, ← f, ← g] at ha hb ⊢
    omega

/-- Grafo simple sobre los índices desde 0 hasta n - 1. -/
structure Simple where
  n : Nat
  arista : Nat → Nat → Prop
  lados : ∀ i j, arista i j → i < n ∧ j < n ∧ i ≠ j
  simetria : ∀ i j, arista i j → arista j i

def Usado (G : Simple) (p : Punto) := (p.1 = p.2 ∧ p.1 < G.n) ∨ G.arista p.1 p.2

def Conjunto (G : Simple) (a : Nat) : Prop := ∃ p, Usado G p ∧ sitio p = a

def Propia (G : Simple) (k : Nat) : Prop :=
  ∃ x : Nat → Nat, (∀ i, i < G.n → x i < k) ∧ ∀ i j, G.arista i j → x i ≠ x j

def Valida (G : Simple) (k : Nat) (c : Nat → Nat) : Prop :=
  (∀ a, Conjunto G a → c a < k) ∧
  ∀ a d, 1 ≤ a → 1 ≤ d →
    Conjunto G a → Conjunto G (a+d) → Conjunto G (a+2*d) → Conjunto G (a+3*d) →
    3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length

def Extension (G : Simple) (k : Nat) : Prop :=
  ∃ c, Valida G k c ∧ ∀ i j, G.arista i j → c (sitio (i,j)) = 0

theorem intervalo {G : Simple} {a : Nat} (h : Conjunto G a) :
    1 ≤ a ∧ a ≤ 3 * 7^(G.n-1) := by
  obtain ⟨⟨i,j⟩,hp,rfl⟩ := h
  have t : i < G.n ∧ j < G.n := by
    rcases hp with ⟨e,u⟩ | he
    · change i = j at e
      exact ⟨u, e ▸ u⟩
    · have h := G.lados _ _ he
      exact ⟨h.1,h.2.1⟩
  have : 7^i ≤ 7^(G.n-1) := Nat.pow_le_pow_right (by decide) (by omega)
  have : 7^j ≤ 7^(G.n-1) := Nat.pow_le_pow_right (by decide) (by omega)
  have : 0 < 7^i := Nat.pow_pos (by decide)
  have : 0 < 7^j := Nat.pow_pos (by decide)
  simp only [sitio]
  omega

variable {G : Simple} {k : Nat} {c : Nat → Nat}

theorem soloAristas {a d : Nat} (hd : 1 ≤ d)
    (u : Conjunto G a) (v : Conjunto G (a+d))
    (w : Conjunto G (a+2*d)) (z : Conjunto G (a+3*d)) :
    ∃ i j, G.arista i j ∧ sitio (i,i) = a ∧ sitio (i,j) = a+d ∧
        sitio (j,i) = a+2*d ∧ sitio (j,j) = a+3*d := by
  obtain ⟨p,_,hp⟩ := u
  obtain ⟨q,hq,hq'⟩ := v
  obtain ⟨r,_,hr⟩ := w
  obtain ⟨s,_,hs⟩ := z
  obtain ⟨e,f,g,h,ne⟩ := recta (p:=p) (q:=q) (r:=r) (s:=s)
    (by omega) (by omega) (by omega)
  rw [g] at hq hq'
  rw [h] at hr
  have ar : G.arista p.1 s.1 := hq.resolve_left (fun t => ne t.1)
  exact ⟨p.1,s.1,ar,by rw [e]; rw [← hp]; exact congrArg sitio (Prod.ext e.symm rfl),hq',hr,by rw [f]; rw [← hs]; exact congrArg sitio (Prod.ext f.symm rfl)⟩

private theorem punto {i : Nat} (h : i < G.n) : Conjunto G (sitio (i,i)) :=
  ⟨(i,i),Or.inl ⟨rfl,h⟩,rfl⟩

private theorem medio {i j : Nat} (h : G.arista i j) : Conjunto G (sitio (i,j)) :=
  ⟨(i,j),Or.inr h,rfl⟩

theorem deArista {i j : Nat} (h : G.arista i j) (orden : sitio (i,i) < sitio (j,j))
    (ok : Valida G k c) :
    3 ≤ [c (sitio (i,i)),c (sitio (i,j)),c (sitio (j,i)),c (sitio (j,j))].eraseDups.length := by
  let a := sitio (i,i)
  let d := 7^j - 7^i
  have t : 1 ≤ d ∧ a+d = sitio (i,j) ∧ a+2*d = sitio (j,i) ∧ a+3*d = sitio (j,j) := by
    simp only [a,d,sitio] at *
    omega
  have l := punto (G.lados i j h).1
  have m := medio h
  have r := medio (G.simetria _ _ h)
  have o := punto (G.lados i j h).2.1
  rw [← t.2.1] at m
  rw [← t.2.2.1] at r
  rw [← t.2.2.2] at o
  have fila := ok.2 a d (intervalo l).1 t.1 l m r o
  rw [t.2.1,t.2.2.1,t.2.2.2] at fila
  exact fila

private noncomputable def trasladar (x : Punto → Nat) (a : Nat) : Nat := by
  classical
  exact if h : ∃ p, sitio p = a then x (Classical.choose h) else 0

private theorem valor (x : Punto → Nat) (p : Punto) : trasladar x (sitio p) = x p := by
  have h : ∃ q, sitio q = sitio p := ⟨p,rfl⟩
  rw [trasladar, dite_eq_left h, inyectiva (Classical.choose_spec h)]

private theorem construir {x : Punto → Nat} (col : ∀ p, Usado G p → x p < k)
    (fil : ∀ i j, G.arista i j →
      3 ≤ [x (i,i),x (i,j),x (j,i),x (j,j)].eraseDups.length) :
    Valida G k (trasladar x) := by
  constructor
  · rintro a ⟨p,hp,rfl⟩
    rw [valor]
    exact col p hp
  · intro a d _ hd h₁ h₂ h₃ h₄
    obtain ⟨i,j,e,l,m,r,s⟩ := soloAristas hd h₁ h₂ h₃ h₄
    rw [← s, ← r, ← m, ← l, valor, valor, valor, valor]
    exact fil i j e

theorem tres (G : Simple) : ∃ c, Valida G 3 c := by
  let x (p : Punto) : Nat := if p.1=p.2 then 0 else if p.1<p.2 then 1 else 2
  refine ⟨trasladar x,construir ?_ ?_⟩
  · intro p _
    unfold x
    split <;> first | decide | split <;> decide
  · intro i j h
    have d := (G.lados i j h).2.2
    rcases Nat.lt_or_gt_of_ne d with lt|lt
    · simp [x,d,d.symm,lt,Nat.not_lt.mpr (Nat.le_of_lt lt)]
      decide
    · simp [x,d,d.symm,lt,Nat.not_lt.mpr (Nat.le_of_lt lt)]
      decide

private theorem condicion (x y : Nat) :
    3 ≤ [x,0,0,y].eraseDups.length ↔ x ≠ 0 ∧ y ≠ 0 ∧ x ≠ y := by
  by_cases a : x = 0
  · subst x
    simp [List.eraseDups,List.eraseDupsBy,List.eraseDupsBy.loop]
    split <;> simp
  have x0 : (0 == x) = false := by simp [Ne.symm a]
  by_cases b : y = 0
  · subst y
    simp [a,x0,List.eraseDups,List.eraseDupsBy,List.eraseDupsBy.loop]
  by_cases e : x = y
  · subst y
    simp [a,x0,List.eraseDups,List.eraseDupsBy,List.eraseDupsBy.loop]
  have yx : (y == x) = false := by simp [Ne.symm e]
  have y0 : (y == 0) = false := by simp [b]
  simp [a,b,e,x0,y0,yx,List.eraseDups,List.eraseDupsBy,List.eraseDupsBy.loop]

theorem extender (h : Propia G k) : Extension G (k+1) := by
  obtain ⟨v,hv,he⟩ := h
  let x (p : Punto) := if p.1 = p.2 then v p.1 + 1 else 0
  refine ⟨trasladar x,construir ?_ ?_,?_⟩
  · intro p hp
    rcases hp with ⟨eq,hi⟩ | e
    · simp [x,eq,hv _ (eq ▸ hi)]
    · simp [x,(G.lados _ _ e).2.2]
  · intro i j h
    have d := (G.lados i j h).2.2
    simp [x,d,d.symm,condicion,he i j h]
  · intro i j h
    rw [valor]
    simp [x,(G.lados _ _ h).2.2]

theorem recuperar (hk : 0 < k) (h : Extension G (k+1)) : Propia G k := by
  obtain ⟨c,ok,marcas⟩ := h
  let v (i : Nat) := c (sitio (i,i)) - 1
  have ordenada (i j : Nat) (e : G.arista i j) (lt : sitio (i,i) < sitio (j,j)) : v i ≠ v j := by
    have f := deArista e lt ok
    rw [marcas i j e, marcas j i (G.simetria _ _ e), condicion] at f
    unfold v
    omega
  refine ⟨v,?_,?_⟩
  · intro i hi
    have := ok.1 _ (punto hi)
    unfold v
    omega
  · intro i j e
    have ne : sitio (i,i) ≠ sitio (j,j) :=
      fun h => (G.lados _ _ e).2.2 (congrArg Prod.fst (inyectiva h))
    rcases Nat.lt_or_gt_of_ne ne with lt|lt
    · exact ordenada i j e lt
    · exact (ordenada j i (G.simetria _ _ e) lt).symm

theorem equivale (G : Simple) (k : Nat) (hk : 0 < k) : Extension G (k+1) ↔ Propia G k :=
  ⟨recuperar hk,extender⟩

private theorem minimoTres (ok : Valida G k c) {i j : Nat} (e : G.arista i j)
    (lt : sitio (i,i) < sitio (j,j)) : 3 ≤ k := by
  apply Nat.le_of_not_gt
  intro hk
  have lejos : ∀ a ∈ [0,1], ∀ b ∈ [0,1], ∀ f ∈ [0,1], ∀ g ∈ [0,1],
      [a,b,f,g].eraseDups.length < 3 := by decide +kernel
  have poco (a : Nat) (h : Conjunto G a) : c a ∈ [0,1] := by
    have := ok.1 a h
    simp
    omega
  exact Nat.not_lt.mpr (deArista e lt ok) (lejos _ (poco _ (punto (G.lados _ _ e).1))
    _ (poco _ (medio e)) _ (poco _ (medio (G.simetria _ _ e)))
    _ (poco _ (punto (G.lados _ _ e).2.1)))

theorem tresNecesarios (e : ∃ i j, G.arista i j) (ok : Valida G k c) : 3 ≤ k := by
  obtain ⟨i,j,h⟩ := e
  have ne : sitio (i,i) ≠ sitio (j,j) :=
    fun u => (G.lados _ _ h).2.2 (congrArg Prod.fst (inyectiva u))
  rcases Nat.lt_or_gt_of_ne ne with lt|lt
  · exact minimoTres ok h lt
  · exact minimoTres ok (G.simetria _ _ h) lt

def completo (r : Nat) : Simple where
  n := r
  arista i j := i < r ∧ j < r ∧ i ≠ j
  lados := fun _ _ h => h
  simetria := fun _ _ h => ⟨h.2.1,h.1,h.2.2.symm⟩

theorem salto (r k : Nat) (hr : 2 ≤ r) : Extension (completo r) k ↔ r+1 ≤ k := by
  constructor
  · intro h
    have grande := tresNecesarios (G:=completo r)
      ⟨0,1,by exact ⟨by omega,by omega,by decide⟩⟩ h.choose_spec.1
    cases k with
    | zero => omega
    | succ k =>
      obtain ⟨x,hx,he⟩ := recuperar (by omega) h
      have dis : ((List.range r).map x).Nodup := by
        rw [List.nodup_iff_pairwise_ne,List.pairwise_map]
        apply (List.nodup_iff_pairwise_ne.mp List.nodup_range).imp_of_mem
        intro i j hi hj d
        exact he i j ⟨List.mem_range.mp hi,List.mem_range.mp hj,d⟩
      have sub : (List.range r).map x ⊆ List.range k := by
        intro y hy
        obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hy
        exact List.mem_range.mpr (hx _ (List.mem_range.mp hi))
      have := dis.length_le_of_subset sub
      simp only [List.length_map,List.length_range] at this
      omega
  · intro h
    cases k with
    | zero => omega
    | succ k =>
      apply extender
      refine ⟨id,?_,fun _ _ e => e.2.2⟩
      intro i hi
      change i < r at hi
      exact Nat.lt_of_lt_of_le hi (by omega)

#print axioms inyectiva
#print axioms intervalo
#print axioms soloAristas
#print axioms deArista
#print axioms tres
#print axioms tresNecesarios
#print axioms equivale
#print axioms salto

end Erdos160.Grafo
