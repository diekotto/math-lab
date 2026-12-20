module

public import Erdos160.Iguales

@[expose] public section
namespace Erdos160.Subconjuntos

variable {S : Nat → Prop} {u v q k a b : Nat} {c : Nat → Nat}

theorem retroceder {f : Nat → Nat} (h : Valida S q c)
    (col : ∀ i, f i < k) (g : Nat → Nat) (inv : ∀ i, g (f i) = c i) : Valida S k f := by
  refine ⟨col,?_⟩
  intro i j r s hi hj hr hs ne l m x y t w z p
  have aux (i : Nat) (e : f i = x ∨ f i = y) : c i = g x ∨ c i = g y := by
    rw [← inv]
    rcases e with e|e <;> simp [e]
  exact h.2 _ _ _ _ hi hj hr hs ne l m (g x) (g y) (aux _ t) (aux _ w) (aux _ z) (aux _ p)

private def perm (x y i : Nat) := if i=x then y else if i=y then x else i

private theorem cambiar (h : Valida S q c) (ha : a < q) (hb : b < q) :
    Valida S q (fun i => perm a b (c i)) := by
  refine retroceder h ?_ (perm a b) ?_
  · intro j
    have := h.1 j
    unfold perm
    split <;> first | assumption | split <;> assumption
  · intro j
    grind [perm]

private theorem separar (h : Valida S q c) (u : Nat) :
    ∃ f, Valida S (q+1) f ∧ f u = q ∧ ∀ i, i ≠ u → f i = c i := by
  let f (i : Nat) := if i=u then q else c i
  refine ⟨f,retroceder h ?_ (fun x => if x=q then c u else x) ?_,by simp [f],?_⟩
  · intro j
    have := h.1 j
    unfold f
    split <;> omega
  · intro j
    have := h.1 j
    by_cases t : j = u
    · simp [f,t]
    · simp [f,t,Nat.ne_of_lt this]
  · exact fun i hi => by simp [f,hi]

private def anadir (S : Nat → Prop) (u v i : Nat) : Prop :=
  (∃ a, S a ∧ i = 3*a) ∨ i = 2*u+v ∨ i = u+2*v

private theorem vieja (hi : anadir S u v a) (hu : u%3 ≠ v%3) (m : a%3=0) :
    ∃ j, S j ∧ a=3*j := by
  rcases hi with h|h|h
  · exact h
  · omega
  · omega

private theorem unir (hu : u < v) (hv : u%3 ≠ v%3) (h : Valida S q c)
    {f : Nat → Nat} (col : ∀ i, f i < q) (old : ∀ i, f (3*i) = c i)
    (nueva : Tres (c u) (f (2*u+v)) (f (u+2*v)) (c v)) :
    Valida (anadir S u v) q f := by
  have resto (i : Nat) (hi : anadir S u v i) : i%3=0 ∨ i = 2*u+v ∨ i = u+2*v := by
    rcases hi with ⟨j,_,rfl⟩|t
    · omega
    · exact .inr t
  refine ⟨col,?_⟩
  intro i j r s hi hj hr hs ne l m
  have ii := resto i hi
  have ss := resto s hs
  have ims : i % 3 = 0 ∧ s % 3 = 0 := by omega
  have jj := resto j hj
  have rr := resto r hr
  by_cases t : j%3 = 0
  · obtain ⟨a,z,rfl⟩ := vieja hi hv ims.1
    obtain ⟨b,w,rfl⟩ := vieja hj hv t
    obtain ⟨e,g,rfl⟩ := vieja hr hv (by omega)
    obtain ⟨d,y,rfl⟩ := vieja hs hv ims.2
    rw [old,old,old,old]
    exact h.2 a b e d z w g y (by omega) (by omega) (by omega)
  rcases (show j = 2*u+v ∨ j = u+2*v by omega) with e|e
  · rw [show i=3*u by omega,e,show r=u+2*v by omega,show s=3*v by omega,old,old]
    exact nueva
  · rw [show i=3*v by omega,e,show r=2*u+v by omega,show s=3*u by omega,old,old]
    exact invertir nueva

private theorem insertar (hu : u < v) (hv : u%3 ≠ v%3) (h : Valida S q c)
    (ha : a < q) (hb : b < q) (t : Tres (c u) a b (c v)) :
    ∃ f, Valida (anadir S u v) q f ∧ f (2*u+v) = a ∧ f (u+2*v) = b := by
  let f (i : Nat) := if i=2*u+v then a else if i=u+2*v then b else c (i/3)
  have x : f (2*u+v) = a := by simp [f]
  have y : f (u+2*v) = b := by simp [f,show u+2*v ≠ 2*u+v by omega]
  refine ⟨f,unir hu hv h ?_ ?_ (by rw [x,y]; exact t),x,y⟩
  · intro j
    have := h.1 (j/3)
    unfold f
    split <;> first | assumption | split <;> assumption
  · intro j
    unfold f
    rw [ite_eq_right (by omega),ite_eq_right (by omega),show 3*j/3 = j by omega]

private theorem extraer (h : Valida (anadir S u v) q c) : Valida S q (fun i => c (3*i)) :=
  ⟨fun _ => h.1 _,fun i j r s hi hj hr hs ne l m =>
    h.2 _ _ _ _ (.inl ⟨i,hi,rfl⟩) (.inl ⟨j,hj,rfl⟩)
      (.inl ⟨r,hr,rfl⟩) (.inl ⟨s,hs,rfl⟩) (by omega) (by omega) (by omega)⟩

structure Pieza (T : Nat → Prop) (q x y : Nat) : Prop where
  acotada : Acotado T
  izq : T x
  der : T y
  orden : x < y
  exige : ∀ c, Valida T q c → c x ≠ c y
  permite : ∀ a b, a < q → b < q → a ≠ b → ∃ c, Valida T q c ∧ c x = a ∧ c y = b
  sobra : ∃ c, Valida T (q+1) c ∧ c x = 0 ∧ c y = 0
  falta : ∀ k, k < q → ∀ c, ¬Valida T k c

theorem pieza (hq : 3 ≤ q) : ∃ T x y, Pieza T q x y := by
  obtain ⟨S,u,v,⟨M,fin⟩,s,t,r,m,⟨c,h⟩,eq⟩ := iguales hq
  refine ⟨anadir S u v,2*u+v,u+2*v,⟨?_,.inr (.inl rfl),.inr (.inr rfl),by omega,?_,?_,?_,?_⟩⟩
  · have := fin u s
    have := fin v t
    refine ⟨3*M,?_⟩
    rintro j (⟨a,p,rfl⟩|p|p)
    · have := fin _ p
      omega
    · omega
    · omega
  · intro f g ne
    have e : f (3*u) = f (3*v) := eq _ (extraer g)
    have z := g.2 _ _ _ _ (.inl ⟨_,s,rfl⟩) (.inr (.inl rfl)) (.inr (.inr rfl)) (.inl ⟨_,t,rfl⟩)
      (by omega) (by omega) (by omega)
    exact z (f (3*u)) (f (2*u+v)) (.inl rfl) (.inr rfl) (.inr ne.symm) (.inl e.symm)
  · intro a b ha hb ne
    obtain ⟨d,hD,da,db⟩ := disponible (a:=a) (b:=b) hq
    have g := cambiar h (h.1 u) hD
    refine insertar r m g ha hb ?_
    have e := eq c h
    simp only [perm,ite_true]
    grind [Tres]
  · obtain ⟨f,g,p,l⟩ := separar h u
    have vq : f v ≠ q := by rw [l v (by omega)]; exact Nat.ne_of_lt (h.1 v)
    obtain ⟨d,hd,da,db⟩ := disponible (q:=q+1) (a:=f u) (b:=f v) (by omega)
    obtain ⟨w,z,iz,de⟩ := insertar r m g hd hd (by grind [Tres])
    exact ⟨_,cambiar z hd (show 0 < q+1 by omega),by simp [perm,iz],by simp [perm,de]⟩
  · intro k hk g hg
    obtain ⟨f,ok,l,a⟩ := separar (extraer hg) u
    have fk : Valida S q f := ⟨fun i => by have := ok.1 i; omega,ok.2⟩
    have e := eq _ fk
    have av : f v = g (3*v) := a _ (by omega)
    have := hg.1 (3*v)
    omega

#print axioms pieza

end Erdos160.Subconjuntos
