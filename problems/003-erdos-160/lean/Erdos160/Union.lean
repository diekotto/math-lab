module

public import Erdos160.Copias

@[expose] public section
namespace Erdos160.Geometria

open Erdos160.Subconjuntos

variable {G : Grafo.Simple} {T : Nat → Prop} {x y i j k l r s q : Nat} {f : Punto → Nat}
  {F : List Punto} {a b c d : Punto}

private theorem interseccion (lt : x < y) (h : i < j) (g : k < l)
    (e : copia x y i j r = copia x y k l s) :
    (i=k ∧ j=l ∧ r=s) ∨ (i=k ∧ r=x ∧ s=x) ∨ (i=l ∧ r=x ∧ s=y) ∨
    (j=k ∧ r=y ∧ s=x) ∨ (j=l ∧ r=y ∧ s=y) := by
  have a := congrFun e i
  have b := congrFun e j
  have c := congrFun e k
  have d := congrFun e l
  simp only [copia,ite_true,ite_false,Nat.ne_of_gt h,Nat.ne_of_gt g] at a b c d
  grind

structure Union (G : Grafo.Simple) (T : Nat → Prop) (x y : Nat) (F : List Punto) (f : Punto → Nat) :
    Prop where
  puntos : ∀ a, a ∈ F ↔ En G T x y a
  proy : Proyeccion F f

def Imagen (F : List Punto) (f : Punto → Nat) (z : Nat) : Prop := ∃ a ∈ F, f a = z

variable (e : Pieza T q x y) (h : Union G T x y F f)

private theorem pertenece (h : Union G T x y F f) (g : Arco G i j) (t : T r) :
    copia x y i j r ∈ F := (h.puntos _).mpr ⟨i,j,r,g,t,rfl⟩

private theorem restringir (h : Union G T x y F f) (g : Arco G i j)
    {w : Nat → Nat} (v : Valida (Imagen F f) k w) :
    Valida T k (fun t => w (f (copia x y i j t))) := by
  refine ⟨fun _ => v.1 _,?_⟩
  intro r s t u hr hs ht hu ne l m
  have a := pertenece h g hr
  have b := pertenece h g hs
  have c := pertenece h g ht
  have d := pertenece h g hu
  exact v.2 _ _ _ _ ⟨_,a,rfl⟩ ⟨_,b,rfl⟩ ⟨_,c,rfl⟩ ⟨_,d,rfl⟩
    (fun eq => ne (par.mp (h.proy.separa a d eq)))
    ((h.proy.conserva a b c).mpr ((medio ..).mpr l)) ((h.proy.conserva b c d).mpr ((medio ..).mpr m))

include h e in
theorem propia {w : Nat → Nat} (v : Valida (Imagen F f) q w) : Grafo.Propia G q := by
  let col i := w (f (vertice x y i))
  have ok (i j : Nat) (g : Arco G i j) : col i ≠ col j := by
    have := e.exige _ (restringir h g v)
    simpa [izq,der x y g.1,col] using this
  refine ⟨col,fun _ _ => v.1 _,?_⟩
  intro i j ij
  rcases Nat.lt_or_gt_of_ne (G.lados _ _ ij).2.2 with l|l
  · exact ok i j ⟨l,ij⟩
  · exact (ok j i ⟨l,G.simetria _ _ ij⟩).symm

include h e in
private theorem unir (pos : 0 < k) (p : Nat → Nat)
    (asig : ∀ i j, Arco G i j → ∃ w, Valida T k w ∧ w x = p i ∧ w y = p j) :
    ∃ c, Valida (Imagen F f) k c := by
  classical
  let v (i j : Nat) := if g : Arco G i j then Classical.choose (asig i j g) else fun _ => 0
  have ok (i j : Nat) (g : Arco G i j) :
      Valida T k (v i j) ∧ v i j x = p i ∧ v i j y = p j := by
    unfold v
    rw [dite_eq_left g]
    exact Classical.choose_spec (asig i j g)
  let R (z i j t : Nat) := Arco G i j ∧ T t ∧ f (copia x y i j t) = z
  have elige (z : Nat) : ∃ r : Nat, r < k ∧ ∀ i j t, R z i j t → r = v i j t := by
    by_cases hz : ∃ i j t, R z i j t
    · obtain ⟨i,j,t,g,l,u⟩ := hz
      have inicio := ok i j g
      refine ⟨v i j t,inicio.1.1 _,?_⟩
      rintro a b r ⟨d,w,m⟩
      have otro := ok a b d
      have eq := h.proy.separa (pertenece h g l) (pertenece h d w) (u.trans m.symm)
      have := interseccion e.orden g.1 d.1 eq
      grind
    · exact ⟨0,pos,fun i j t r => (hz ⟨i,j,t,r⟩).elim⟩
  let c z := Classical.choose (elige z)
  have lee (i j t : Nat) (g : Arco G i j) (l : T t) :
      c (f (copia x y i j t)) = v i j t :=
    (Classical.choose_spec (elige _)).2 i j t ⟨g,l,rfl⟩
  refine ⟨c,fun z => (Classical.choose_spec (elige z)).1,?_⟩
  rintro _ _ _ _ ⟨a,ha,rfl⟩ ⟨b,hb,rfl⟩ ⟨r,hr,rfl⟩ ⟨s,hs,rfl⟩ ne g t
  have l := (h.proy.conserva ha hb hr).mp g
  have m := (h.proy.conserva hb hr hs).mp t
  obtain ⟨i,j,u,⟨a',a0,rfl⟩,⟨b',b0,rfl⟩,⟨r',r0,rfl⟩,⟨s',s0,rfl⟩⟩ :=
    mismaArista e ((h.puntos _).mp ha) ((h.puntos _).mp hb)
      ((h.puntos _).mp hr) ((h.puntos _).mp hs) l m (fun eq => ne (congrArg f eq))
  rw [lee _ _ _ u a0,lee _ _ _ u b0,lee _ _ _ u r0,lee _ _ _ u s0]
  exact (ok i j u).1.2 a' b' r' s' a0 b0 r0 s0 (fun z => ne (congrArg f (par.mpr z)))
    ((medio ..).mp l) ((medio ..).mp m)

include h e in
theorem equivale (pos : 0 < q) :
    (∃ c, Valida (Imagen F f) q c) ↔ Grafo.Propia G q := by
  constructor
  · rintro ⟨c,hc⟩
    exact propia e h hc
  · rintro ⟨p,hp,g⟩
    refine unir e h pos p ?_
    intro i j ij
    have := G.lados _ _ ij.2
    exact e.permite _ _ (hp _ this.1) (hp _ this.2.1) (g _ _ ij.2)

include h e in
theorem adicional : ∃ c, Valida (Imagen F f) (q+1) c :=
  unir e h (by omega) (fun _ => 0) fun _ _ _ => e.sobra

include h e in
theorem inferior (arista : ∃ i j, Arco G i j) (hk : k < q) (w : Nat → Nat) :
    ¬Valida (Imagen F f) k w := by
  obtain ⟨i,j,g⟩ := arista
  exact fun v => e.falta _ hk _ (restringir h g v)

/-- t puntos por copia, M la última posición de la pieza, r aristas y grado máximo L. -/
def limite (t M r L : Nat) := 2*((L*t)*((r*t)*((r*t)*3)) * (2*M))+1

def Traduce (G : Grafo.Simple) (q : Nat) (S : Nat → Prop) : Prop :=
  ((∃ c, Valida S q c) ↔ Grafo.Propia G q) ∧ (∃ c, Valida S (q+1) c) ∧
  (∀ k, k < q → ∀ c, ¬Valida S k c)

theorem reduccion (q : Nat) (hq : 3 ≤ q) :
    ∃ t M : Nat, ∀ (G : Grafo.Simple) (E : List (Nat × Nat)) (L : Nat),
      (∀ i j, (i,j) ∈ E ↔ Arco G i j) → (∃ i j, Arco G i j) →
      (∀ b, (incidencias E b).length ≤ L) →
      ∃ S, Traduce G q S ∧ ∀ i, S i → 1 ≤ i ∧ i ≤ limite t M E.length L := by
  classical
  obtain ⟨T,x,y,z⟩ := pieza hq
  obtain ⟨M,fin⟩ := z.acotada
  let v := (List.range (M+1)).filter (fun t => decide (T t))
  have hv (t : Nat) : t ∈ v ↔ T t := by
    simp [v]
    exact fun h => Nat.lt_succ_of_le (fin t h).2
  refine ⟨v.length,M,?_⟩
  intro G E L g arco hl
  let s := puntos x y E v
  have hs (p : Punto) : p ∈ s ↔ En G T x y p := lista g hv
  obtain ⟨f,proy,cota⟩ := proyectar s G.n (L*v.length) (2*M)
    (fun b => Nat.le_trans (grado x y E v b) (Nat.mul_le_mul_right _ (hl b)))
    (fun p t => peso ((hs p).mp t) z (fun t ht => (fin t ht).2))
    (fun p t _ => final ((hs p).mp t))
  have unido : Union G T x y s f := ⟨hs,proy⟩
  refine ⟨Imagen s f,⟨equivale z unido (by omega),adicional z unido,
    fun _ lt => inferior z unido arco lt⟩,?_⟩
  rintro _ ⟨p,hp,rfl⟩
  simpa only [s,Maximo,cantidad,limite] using cota p hp

theorem representar (q : Nat) (hq : 3 ≤ q) (G : Grafo.Simple) (ar : ∃ i j, G.arista i j) :
    ∃ S, Acotado S ∧ Traduce G q S := by
  classical
  let pares := (List.range G.n).flatMap fun i => (List.range G.n).map fun j => (i,j)
  let E := pares.filter (fun p => decide (Arco G p.1 p.2))
  have datos (i j : Nat) : (i,j) ∈ E ↔ Arco G i j := by
    constructor
    · exact fun h => of_decide_eq_true (List.mem_filter.mp h).2
    · intro a
      have l := G.lados _ _ a.2
      exact List.mem_filter.mpr ⟨List.mem_flatMap.mpr ⟨i,List.mem_range.mpr l.1,
        List.mem_map.mpr ⟨j,List.mem_range.mpr l.2.1,rfl⟩⟩,decide_eq_true a⟩
  have ex : ∃ i j, Arco G i j := by
    obtain ⟨i,j,h⟩ := ar
    rcases Nat.lt_or_gt_of_ne (G.lados _ _ h).2.2 with l|l
    · exact ⟨i,j,l,h⟩
    · exact ⟨j,i,l,G.simetria _ _ h⟩
  obtain ⟨t,M,b⟩ := reduccion q hq
  obtain ⟨S,hS,cota⟩ := b G E E.length datos ex (fun _ => List.length_filter_le _ _)
  exact ⟨S,⟨_,cota⟩,hS⟩


/-- Formulación con paso positivo y paleta restringida al conjunto. -/
def Admite (S : Nat → Prop) (q : Nat) : Prop :=
  ∃ c : Nat → Nat, (∀ i, S i → c i < q) ∧ ∀ a d, 1 ≤ a → 1 ≤ d →
    S a → S (a+d) → S (a+2*d) → S (a+3*d) →
    3 ≤ [c a,c (a+d),c (a+2*d),c (a+3*d)].eraseDups.length

theorem dominio {S : Nat → Prop} (hu : ∀ i, S i → 1 ≤ i) (hq : 0 < q) :
    (∃ c, Valida S q c) ↔ Admite S q := by
  classical
  constructor
  · rintro ⟨c,hc⟩
    exact ⟨c,fun i _ => hc.1 i,fun _ _ _ hd => positiva hc hd⟩
  · rintro ⟨c,col,fil⟩
    let f i := if S i then c i else 0
    have derecha (i j k l : Nat) (a : S i) (b : S j) (r : S k) (s : S l) (d : i < l)
        (e : i+k = j+j) (w : j+l = k+k) : Tres (f i) (f j) (f k) (f l) := by
      have u : i+(j-i) = j := by omega
      have v : i+2*(j-i) = k := by omega
      have t : i+3*(j-i) = l := by omega
      have h := fil i (j-i) (hu _ a) (by omega) a (by rwa [u]) (by rwa [v]) (by rwa [t])
      rw [u,v,t] at h
      simpa only [f,ite_eq_left a,ite_eq_left b,ite_eq_left r,ite_eq_left s] using (contar ..).mpr h
    refine ⟨f,?_,?_⟩
    · intro i
      unfold f
      split
      · exact col _ (by assumption)
      · exact hq
    · intro i j k l a b r s d e w
      rcases Nat.lt_or_gt_of_ne d with lt|lt
      · exact derecha _ _ _ _ a b r s lt e w
      · exact invertir (derecha _ _ _ _ s r b a lt (by omega) (by omega))

theorem intervalos (q : Nat) (hq : 3 ≤ q) :
    ∃ t M : Nat, ∀ (G : Grafo.Simple) (E : List (Nat × Nat)) (L : Nat),
      (∀ i j, (i,j) ∈ E ↔ Arco G i j) → (∃ i j, Arco G i j) →
      (∀ b, (incidencias E b).length ≤ L) →
      ∃ S, (∀ i, S i → 1 ≤ i ∧ i ≤ limite t M E.length L) ∧
        (Admite S q ↔ Grafo.Propia G q) ∧ Admite S (q+1) ∧
        ∀ k, k < q → ¬Admite S k := by
  obtain ⟨t,M,b⟩ := reduccion q hq
  refine ⟨t,M,?_⟩
  intro G E L h a l
  obtain ⟨S,⟨eq,ok,no⟩,fin⟩ := b G E L h a l
  have pos := fun i hi => (fin i hi).1
  refine ⟨S,fin,(dominio pos (by omega : 0 < q)).symm.trans eq,
    (dominio pos (by omega)).mp ok,?_⟩
  rintro k hk ⟨c,col,fil⟩
  have h' : Admite S (q-1) := ⟨c,fun i hi => by have := col i hi; omega,fil⟩
  obtain ⟨f,g⟩ := (dominio pos (by omega : 0 < q-1)).mpr h'
  exact no _ (by omega) f g

#print axioms propia
#print axioms equivale
#print axioms adicional
#print axioms inferior
#print axioms reduccion
#print axioms representar
#print axioms dominio
#print axioms intervalos

end Erdos160.Geometria
