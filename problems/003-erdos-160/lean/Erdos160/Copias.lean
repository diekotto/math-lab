module

public import Erdos160.Grafo
public import Erdos160.Proyeccion

@[expose] public section
namespace Erdos160.Geometria

open Erdos160.Subconjuntos

def Arco (G : Grafo.Simple) (i j : Nat) := i < j ∧ G.arista i j

def copia (x y i j t : Nat) : Punto :=
  fun l => if l=i then (y : Int) - t else if l=j then (t : Int) - x else 0

def vertice (x y i : Nat) : Punto := fun l => if l=i then (y : Int) - x else 0

def En (G : Grafo.Simple) (T : Nat → Prop) (x y : Nat) (p : Punto) :=
  ∃ i j t, Arco G i j ∧ T t ∧ p = copia x y i j t

variable {G : Grafo.Simple} {T : Nat → Prop} {x y i j b t m n q : Nat} {p a u c d : Punto}

theorem izq (x y i j : Nat) : copia x y i j x = vertice x y i := by
  funext l
  simp [copia,vertice]

theorem der (x y : Nat) (lt : i < j) : copia x y i j y = vertice x y j := by
  funext l
  grind [copia,vertice]

theorem par : copia x y i j m = copia x y i j n ↔ m=n := by
  constructor
  · intro h
    have := congrFun h i
    simp [copia] at this
    omega
  · exact fun h => h ▸ rfl

theorem medio (i j : Nat) : Medio (copia x y i j m) (copia x y i j t) (copia x y i j n) ↔
    m+n = t+t := by
  constructor
  · intro h
    have z := h i
    simp [copia] at z
    omega
  · intro h l
    unfold copia
    split
    · omega
    · split <;> omega

private theorem indices (h : copia x y i j t b ≠ 0) : b=i ∨ b=j := by
  grind [copia]

private theorem dos (h : En G T x y p) (e : p i ≠ 0) (f : p j ≠ 0) (lt : i < j) :
    Arco G i j ∧ ∃ t, T t ∧ p = copia x y i j t := by
  obtain ⟨r,s,t,g,k,rfl⟩ := h
  have := g.1
  have := indices e
  have := indices f
  have : r=i := by omega
  have : s=j := by omega
  subst r s
  exact ⟨g,t,k,rfl⟩

private theorem uno (h : En G T x y p) (ord : x < y) (l : ∀ b, p b ≠ 0 → b=i) :
    p = vertice x y i := by
  obtain ⟨r,s,t,g,k,rfl⟩ := h
  have e := g.1
  have a := l r
  have b := l s
  simp [copia,Nat.ne_of_gt e] at a b
  rcases (show t=x ∧ r=i ∨ t=y ∧ s=i by omega) with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact izq ..
  · exact der _ _ e

private def cuenta (p : Punto) (i : Nat) := if p i = 0 then 0 else 1

private theorem tres (h : En G T x y p) (l : i ≠ j) (r : i ≠ b) (s : j ≠ b) :
    cuenta p i + cuenta p j + cuenta p b ≤ 2 := by
  obtain ⟨z,w,t,_,_,rfl⟩ := h
  have aux (a : Nat) : cuenta (copia x y z w t) a ≤ 1 ∧
      (cuenta (copia x y z w t) a ≠ 0 → a=z ∨ a=w) := by
    unfold cuenta
    split
    · simp
    · exact ⟨by decide,fun _ => indices (by assumption)⟩
  have := aux i
  have := aux j
  have := aux b
  omega

private def Activa (a u c d : Punto) (i : Nat) :=
  a i ≠ 0 ∨ u i ≠ 0 ∨ c i ≠ 0 ∨ d i ≠ 0

private theorem veces (h : Medio a u c) (k : Medio u c d) (l : Activa a u c d i) :
    3 ≤ cuenta a i + cuenta u i + cuenta c i + cuenta d i := by
  have := h i
  have := k i
  unfold Activa at l
  grind [cuenta]

private theorem unico (h : En G T x y p) (e : x < y) (l : i < j)
    (tx : T x) (ty : T y) (s : ∀ b, p b ≠ 0 → b=i ∨ b=j) :
    ∃ t, T t ∧ p = copia x y i j t := by
  by_cases a : p i = 0
  · have f := uno (i:=j) h e (fun b hb => (s b hb).resolve_left (fun k => hb <| k.symm ▸ a))
    exact ⟨_,ty,f.trans (der _ _ l).symm⟩
  by_cases b : p j = 0
  · have f := uno (i:=i) h e (fun k hk => (s k hk).resolve_right (fun k' => hk <| k'.symm ▸ b))
    exact ⟨_,tx,f.trans (izq ..).symm⟩
  exact (dos h a b l).2

private theorem pareja (e : x < y) (ha : En G T x y a) (hd : En G T x y d) (ne : a ≠ d) :
    ∃ i j, i < j ∧ Activa a u c d i ∧ Activa a u c d j := by
  have ex : ∃ i, a i ≠ d i := Classical.byContradiction fun z => ne
    (funext fun i => Classical.byContradiction fun r => z ⟨i,r⟩)
  obtain ⟨i,hi⟩ := ex
  have t : Activa a u c d i := by unfold Activa; omega
  have ex' : ∃ j, j ≠ i ∧ Activa a u c d j := by
    apply Classical.byContradiction
    intro no
    have la : ∀ b, a b ≠ 0 → b=i := fun b h => Classical.byContradiction
      fun l => no ⟨b,l,.inl h⟩
    have ld : ∀ b, d b ≠ 0 → b=i := fun b h => Classical.byContradiction
      fun l => no ⟨b,l,.inr (.inr (.inr h))⟩
    exact ne ((uno ha e la).trans (uno hd e ld).symm)
  obtain ⟨j,hj,s⟩ := ex'
  rcases Nat.lt_or_gt_of_ne hj with l|l
  · exact ⟨j,i,l,s,t⟩
  · exact ⟨i,j,l,t,s⟩

theorem mismaArista (e : Pieza T q x y)
    (ha : En G T x y a) (hu : En G T x y u) (hc : En G T x y c) (hd : En G T x y d)
    (h : Medio a u c) (k : Medio u c d) (ne : a ≠ d) :
    ∃ i j, Arco G i j ∧ (∃ t, T t ∧ a = copia x y i j t) ∧ (∃ t, T t ∧ u = copia x y i j t) ∧
      (∃ t, T t ∧ c = copia x y i j t) ∧ (∃ t, T t ∧ d = copia x y i j t) := by
  obtain ⟨i,j,l,r,s⟩ := pareja (u:=u) (c:=c) e.orden ha hd ne
  have f := veces h k r
  have g := veces h k s
  have ar : Arco G i j := by
    apply Classical.byContradiction
    intro no
    have aux (p : Punto) (hp : En G T x y p) : cuenta p i + cuenta p j ≤ 1 := by
      unfold cuenta
      split <;> split <;> first | decide | exact (no (dos hp (by assumption) (by assumption) l).1).elim
    have := aux a ha
    have := aux u hu
    have := aux c hc
    have := aux d hd
    omega
  have cut (b : Nat) (ab : Activa a u c d b) : b=i ∨ b=j := by
    apply Classical.byContradiction
    intro no
    have ij : i ≠ j := by omega
    have ib : i ≠ b := by omega
    have jb : j ≠ b := by omega
    have := veces h k ab
    have := tres ha ij ib jb
    have := tres hu ij ib jb
    have := tres hc ij ib jb
    have := tres hd ij ib jb
    omega
  exact ⟨i,j,ar,
    unico ha e.orden l e.izq e.der (fun b hb => cut b (.inl hb)),
    unico hu e.orden l e.izq e.der (fun b hb => cut b (.inr (.inl hb))),
    unico hc e.orden l e.izq e.der (fun b hb => cut b (.inr (.inr (.inl hb)))),
    unico hd e.orden l e.izq e.der (fun b hb => cut b (.inr (.inr (.inr hb))))⟩

#print axioms mismaArista

def incidencias (E : List (Nat × Nat)) (b : Nat) :=
  E.filter fun e => decide (e.1 = b ∨ e.2 = b)

def puntos (x y : Nat) (E : List (Nat × Nat)) (v : List Nat) :=
  E.flatMap fun e => v.map (copia x y e.1 e.2)

variable {E : List (Nat × Nat)} {v : List Nat}

theorem lista (e : ∀ i j, (i,j) ∈ E ↔ Arco G i j) (h : ∀ t, t ∈ v ↔ T t) :
    p ∈ puntos x y E v ↔ En G T x y p := by
  constructor
  · intro l
    obtain ⟨⟨i,j⟩,r,s⟩ := List.mem_flatMap.mp l
    obtain ⟨t,tv,eq⟩ := List.mem_map.mp s
    exact ⟨i,j,t,(e i j).mp r,(h t).mp tv,eq.symm⟩
  · rintro ⟨i,j,t,r,s,rfl⟩
    exact List.mem_flatMap.mpr ⟨(i,j),(e i j).mpr r,List.mem_map.mpr ⟨t,(h t).mpr s,rfl⟩⟩

theorem cantidad (x y : Nat) (E : List (Nat × Nat)) (v : List Nat) :
    (puntos x y E v).length = E.length * v.length := by
  simp [puntos,List.length_flatMap,List.map_const']

theorem grado (x y : Nat) (E : List (Nat × Nat)) (v : List Nat) (b : Nat) :
    (Toca (puntos x y E v) b).length ≤ (incidencias E b).length * v.length := by
  induction E with
  | nil => simp [puntos,Toca,incidencias]
  | cons e l ih =>
    have g : puntos x y (e::l) v = v.map (copia x y e.1 e.2) ++ puntos x y l v := rfl
    rw [g,Toca,List.filter_append,List.length_append]
    by_cases h : e.1=b ∨ e.2=b
    · have eq : incidencias (e::l) b = e::incidencias l b := by simp [incidencias,h]
      rw [eq,List.length_cons,Nat.succ_mul,Nat.add_comm]
      apply Nat.add_le_add ih
      exact Nat.le_trans (List.length_filter_le _ _) (by simp)
    · have eq : incidencias (e::l) b = incidencias l b := by simp [incidencias,h]
      rw [eq]
      have f : (v.map (copia x y e.1 e.2)).filter (fun p => decide (p b ≠ 0)) = [] := by
        apply List.eq_nil_iff_forall_not_mem.mpr
        intro p hp
        obtain ⟨k,t⟩ := List.mem_filter.mp hp
        obtain ⟨r,_,rfl⟩ := List.mem_map.mp k
        have := indices (of_decide_eq_true t)
        omega
      rw [f,List.length_nil,Nat.zero_add]
      exact ih

theorem final (h : En G T x y p) (e : G.n ≤ b) : p b = 0 := by
  obtain ⟨i,j,t,s,_,rfl⟩ := h
  have lu := G.lados _ _ s.2
  exact Classical.byContradiction fun g => by have := indices g; omega

private theorem cuantia (n j : Nat) (v : Int) :
    Peso n (fun t => if t=j then v else 0) ≤ v.natAbs := by
  induction n with
  | zero => simp [Peso]
  | succ n ih =>
    rw [Peso]
    by_cases e : n = j
    · have cero (k : Nat) (w : k ≤ j) :
          Peso k (fun t => if t=j then v else 0) = 0 := by
        induction k with
        | zero => rfl
        | succ k h => simp [Peso,h (by omega),show k ≠ j by omega]
      rw [cero n (by omega)]
      simp [e]
    · simpa [e] using ih

theorem peso (h : En G T x y p) (e : Pieza T q x y) (l : ∀ t, T t → t ≤ m) :
    Peso n p ≤ 2*m := by
  obtain ⟨i,j,t,s,k,rfl⟩ := h
  let f (z : Nat) : Int := if z=i then (y : Int)-t else 0
  let g (z : Nat) : Int := if z=j then (t : Int)-x else 0
  have u : Peso n (copia x y i j t) ≤ Peso n f + Peso n g := by
    induction n with
    | zero => simp [Peso]
    | succ n ih =>
      have d : copia x y i j t n = f n + g n := by
        have := s.1
        unfold copia f g
        grind
      simp only [Peso,d]
      have := Int.natAbs_add_le (f n) (g n)
      omega
  have := l x e.izq
  have := l y e.der
  have := l t k
  have a : Peso n f ≤ ((y : Int)-t).natAbs := cuantia _ _ _
  have b : Peso n g ≤ ((t : Int)-x).natAbs := cuantia _ _ _
  omega

end Erdos160.Geometria
