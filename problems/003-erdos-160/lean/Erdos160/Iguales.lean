module

public import Erdos160.Privadas

@[expose] public section
namespace Erdos160.Subconjuntos

def Tres (a b c d : Nat) : Prop :=
  ∀ x y, (a = x ∨ a = y) → (b = x ∨ b = y) →
    (c = x ∨ c = y) → (d = x ∨ d = y) → False

def Valida (S : Nat → Prop) (q : Nat) (c : Nat → Nat) : Prop :=
  (∀ i, c i < q) ∧ ∀ i j k l, S i → S j → S k → S l → i ≠ l →
    i+k = j+j → j+l = k+k → Tres (c i) (c j) (c k) (c l)

private theorem unicos (l : List Nat) : l.eraseDups.Nodup := by
  cases l with
  | nil => simp
  | cons a t =>
    rw [List.eraseDups_cons, List.nodup_cons]
    refine ⟨?_, unicos _⟩
    simp [List.mem_eraseDups]
termination_by l.length
decreasing_by exact Nat.lt_succ_of_le (List.length_filter_le _ _)

theorem contar (a b c d : Nat) : Tres a b c d ↔ 3 ≤ [a,b,c,d].eraseDups.length := by
  let l := [a,b,c,d]
  constructor
  · intro h
    have no (x y : Nat) (s : l.eraseDups ⊆ [x,y]) : False := by
      have f (i : Nat) (hi : i ∈ l) : i = x ∨ i = y := by simpa using s (List.mem_eraseDups.mpr hi)
      exact h x y (f a (by simp [l])) (f b (by simp [l])) (f c (by simp [l])) (f d (by simp [l]))
    change 3 ≤ l.eraseDups.length
    generalize l.eraseDups = t at *
    rcases t with _|⟨x,_|⟨y,_|⟨z,t⟩⟩⟩
    · exact (no 0 0 (by simp)).elim
    · exact (no x x (by simp)).elim
    · exact (no x y (by simp)).elim
    · simp
  · intro h x y ha hb hc hd
    have sub : l.eraseDups ⊆ [x,y] := by
      intro i hi
      simp [l,List.mem_eraseDups] at hi ⊢
      grind
    have := (unicos l).length_le_of_subset sub
    simp only [l,List.length_cons,List.length_nil] at this
    omega

theorem invertir {a b c d : Nat} (h : Tres a b c d) : Tres d c b a :=
  fun x y r s t u => h x y u t s r

theorem positiva {q : Nat} {S : Nat → Prop} {c : Nat → Nat} (h : Valida S q c)
    {a d : Nat} (hd : 0 < d) (u : S a) (v : S (a+d)) (w : S (a+2*d)) (x : S (a+3*d)) :
    3 ≤ [c a,c (a+d),c (a+2*d),c (a+3*d)].eraseDups.length :=
  (contar ..).mp (h.2 _ _ _ _ u v w x (by omega) (by omega) (by omega))

theorem dosLibres {q a : Nat} (hq : 3 ≤ q) :
    ∃ b c : Nat, b < q ∧ c < q ∧ b ≠ c ∧ b ≠ a ∧ c ≠ a := by
  by_cases h : a = 0
  · exact ⟨1,2,by omega⟩
  by_cases j : a = 1
  · exact ⟨0,2,by omega⟩
  exact ⟨0,1,by omega⟩

theorem disponible {q a b : Nat} (hq : 3 ≤ q) :
    ∃ c : Nat, c < q ∧ c ≠ a ∧ c ≠ b := by
  obtain ⟨x,y,h⟩ := dosLibres (a:=a) hq
  by_cases t : x = b
  · exact ⟨y,by omega⟩
  · exact ⟨x,by omega⟩

private theorem completar {q a b c : Nat} (hq : 3 ≤ q) (ne : ¬(a = b ∧ b = c)) :
    ∃ d : Nat, d < q ∧ Tres a b c d := by
  by_cases t : a = b
  · obtain ⟨d,h⟩ := disponible (a:=a) (b:=c) hq
    exact ⟨d,h.1,by grind [Tres]⟩
  · obtain ⟨d,h⟩ := disponible (a:=a) (b:=b) hq
    exact ⟨d,h.1,by grind [Tres]⟩

open Palabras

private def valor : Nat → Palabra → Nat
  | 0, _ => 0
  | n+1, a => a n + 9 * valor n a

variable {n q m i : Nat} {a b c d : Palabra}

private theorem cota (h : Cotas n 3 a) : valor n a < 9^n := by
  suffices ∀ j ≤ n, valor j a < 9^j from this _ (Nat.le_refl n)
  intro j u
  induction j with
  | zero => simp [valor]
  | succ j ih =>
    rw [valor,Nat.pow_succ]
    have := ih (by omega)
    have := (h j).1
    omega

private theorem sumas (ha : Cotas n 3 a) (hb : Cotas n 3 b)
    (hc : Cotas n 3 c) (hd : Cotas n 3 d) :
    valor n a + valor n c = valor n b + valor n d ↔ ∀ j, a j + c j = b j + d j := by
  have aux (l : Nat) (e : l ≤ n) :
      valor l a + valor l c = valor l b + valor l d ↔ ∀ j < l, a j + c j = b j + d j := by
    induction l with
    | zero => simp [valor]
    | succ l ih =>
      have t := ih (by omega)
      have := (ha l).1
      have := (hb l).1
      have := (hc l).1
      have := (hd l).1
      simp only [valor]
      constructor
      · intro h j hj
        by_cases r : j = l
        · subst j; omega
        · exact t.mp (by omega) _ (by omega)
      · intro h
        have := h l (by omega)
        have := t.mpr fun j hj => h j (by omega)
        omega
  rw [aux _ (Nat.le_refl _)]
  constructor
  · intro h j
    by_cases hj : j < n
    · exact h j hj
    have hj' : n ≤ j := by omega
    rw [(ha j).2 hj',(hb j).2 hj',(hc j).2 hj',(hd j).2 hj']
  · exact fun h j _ => h j

private theorem unica (ha : Cotas n 3 a) (hb : Cotas n 3 b) (h : valor n a = valor n b) :
    a = b := by
  have t := (sumas ha hb ha hb).mp (by rw [h])
  exact funext fun j => by have := t j; omega

private def Posible (n q m : Nat) : Prop :=
  ∃ p : Palabra → Nat, (∀ a, p a < q) ∧ ∀ z, Privada n z → valor n z < m →
    ¬(p (llenar z 0) = p (llenar z 1) ∧ p (llenar z 1) = p (llenar z 2))

private theorem antes (P : Nat → Prop) (h : P 0) {n : Nat} (fin : ¬P n) :
    ∃ m, P m ∧ ¬P (m+1) := by
  induction n with
  | zero => contradiction
  | succ n ih =>
    by_cases t : P n
    · exact ⟨n,t,fin⟩
    · exact ih t

private theorem corte (hq : 3 ≤ q) :
    ∃ n m z, Privada n z ∧ valor n z = m ∧ Posible n q m ∧ ¬Posible n q (m+1) := by
  obtain ⟨n,t⟩ := terna q
  have ini : Posible n q 0 := ⟨fun _ => 0,fun _ => show 0 < q by omega,fun _ _ h => by omega⟩
  have fin : ¬ Posible n q (9^n) := by
    rintro ⟨p,h,g⟩
    obtain ⟨z,u,hz⟩ := t p h
    exact g z u (cota u.1) hz
  obtain ⟨m,e,f⟩ := antes _ ini fin
  refine ⟨n,m,?_⟩
  have : ∃ z, Privada n z ∧ valor n z = m := by
    apply Classical.byContradiction
    intro no
    obtain ⟨p,h,g⟩ := e
    refine f ⟨p,h,fun z u k => g z u ?_⟩
    have ne : valor n z ≠ m := fun eq => no ⟨z,u,eq⟩
    omega
  obtain ⟨z,u,k⟩ := this
  exact ⟨z,u,k,e,f⟩

private def En (n m : Nat) (w : Palabra) : Prop :=
  Cotas n 2 w ∨ (Privada n w ∧ valor n w < m)

private theorem limites (h : En n m a) : Cotas n 3 a := by
  rcases h with t|t
  · intro j
    have := t j
    omega
  · exact t.1.1

private theorem dentro (h : En n m a) : Admitida n a := h.imp_right And.left

private theorem anterior (h : En n m a) (p : Privada n a) : valor n a < m := by
  rcases h with t|t
  · obtain ⟨i,u⟩ := p.2.1
    have := t i
    omega
  · exact t.2

private theorem pintar (hq : 3 ≤ q) (e : Posible n q m) :
    ∃ p : Palabra → Nat, (∀ w, p w < q) ∧ ∀ z, Privada n z → valor n z < m →
      Tres (p (llenar z 0)) (p (llenar z 1)) (p (llenar z 2)) (p z) := by
  classical
  obtain ⟨p,col,r⟩ := e
  have f (z : Palabra) : ∃ i, i < q ∧ (Privada n z → valor n z < m →
      Tres (p (llenar z 0)) (p (llenar z 1)) (p (llenar z 2)) i) ∧
      (Cotas n 2 z → i = p z) := by
    by_cases t : Privada n z ∧ valor n z < m
    · obtain ⟨i,h,g⟩ := completar hq (r z t.1 t.2)
      obtain ⟨j,u⟩ := t.1.2.1
      exact ⟨i,h,fun _ _ => g,fun l => by have := l j; omega⟩
    · exact ⟨p z,col z,fun h u => (t ⟨h,u⟩).elim,fun _ => rfl⟩
  let v z := Classical.choose (f z)
  have hv (z : Palabra) := Classical.choose_spec (f z)
  refine ⟨v,fun z => (hv z).1,?_⟩
  intro z h k
  have b (j : Nat) (hj : j ≤ 2) : v (llenar z j) = p (llenar z j) :=
    (hv _).2.2 (basica h hj)
  rw [b 0 (by decide), b 1 (by decide), b 2 (by decide)]
  exact (hv z).2.1 h k

private theorem obligar (he : ¬Posible n q (m+1)) (hz : Privada n d) (hd : valor n d = m)
    {p : Palabra → Nat} (col : ∀ w, p w < q)
    (fil : ∀ z, Privada n z → valor n z < m →
      Tres (p (llenar z 0)) (p (llenar z 1)) (p (llenar z 2)) (p z)) :
    p (llenar d 0) = p (llenar d 1) := by
  apply Classical.byContradiction
  intro ne
  refine he ⟨p,col,?_⟩
  intro z h u t
  by_cases k : valor n z < m
  · have := fil z h k
    exact this (p (llenar z 1)) (p z) (.inl t.1) (.inl rfl) (.inl t.2.symm) (.inr rfl)
  · have eq := unica h.1 hz.1 (by omega)
    exact ne (eq ▸ t.1)

-- Repetir una cifra en las unidades conserva las sumas y controla la diferencia módulo tres.
private def numero (n i : Nat) (w : Palabra) := 1 + w i + 9 * valor n w

private theorem refleja (i : Nat) (ha : En n m a) (hb : En n m b)
    (hc : En n m c) (hd : En n m d) :
    numero n i a + numero n i c = numero n i b + numero n i d ↔
      ∀ j, a j + c j = b j + d j := by
  have t := sumas (limites ha) (limites hb) (limites hc) (limites hd)
  have := (limites ha i).1
  have := (limites hb i).1
  have := (limites hc i).1
  have := (limites hd i).1
  unfold numero
  constructor
  · intro h
    exact t.mp (by omega)
  · intro h
    have := t.mpr h
    have := h i
    omega

private theorem inyectiva (ha : En n m a) (hb : En n m b)
    (h : numero n i a = numero n i b) : a = b := by
  have := (limites ha i).1
  have := (limites hb i).1
  unfold numero at h
  exact unica (limites ha) (limites hb) (by omega)

private def Datos (n m i : Nat) (a : Nat) : Prop := ∃ w, En n m w ∧ numero n i w = a

private theorem construccion (i : Nat) (hq : 3 ≤ q) (e : Posible n q m) :
    ∃ c, Valida (Datos n m i) q c := by
  classical
  obtain ⟨p,hc,fil⟩ := pintar hq e
  let f (r : Nat) := if h : Datos n m i r then p (Classical.choose h) else 0
  have lee (w : Palabra) (hw : En n m w) : f (numero n i w) = p w := by
    have h : Datos n m i (numero n i w) := ⟨w,hw,rfl⟩
    have t := Classical.choose_spec h
    exact (dite_eq_left h).trans (congrArg p (inyectiva t.1 hw t.2))
  refine ⟨f,?_,?_⟩
  · intro j
    unfold f
    split
    · exact hc _
    · omega
  · rintro _ _ _ _ ⟨a,u,rfl⟩ ⟨b,v,rfl⟩ ⟨c,w,rfl⟩ ⟨d,x,rfl⟩ ne r s
    rw [lee _ u,lee _ v,lee _ w,lee _ x]
    have l : Linea a b c d := fun j => ⟨(refleja i u v w v).mp r j,(refleja i v w x w).mp s j⟩
    have nd : a ≠ d := fun e => ne (congrArg (numero n i) e)
    rcases privadas (dentro u) (dentro v) (dentro w) (dentro x) l nd with
      ⟨t,rfl,rfl,rfl⟩ | ⟨t,rfl,rfl,rfl⟩
    · exact fil d t (anterior x t)
    · exact invertir (fil a t (anterior u t))

private theorem necesaria (he : ¬Posible n q (m+1)) (hz : Privada n d) (hd : valor n d = m)
    {f : Nat → Nat} (h : Valida (Datos n m i) q f) :
    f (numero n i (llenar d 0)) = f (numero n i (llenar d 1)) := by
  refine obligar he hz hd (p:=fun w => f (numero n i w)) (fun w => h.1 _) ?_
  intro z t ht
  have a : En n m (llenar z 0) := .inl (basica t (by decide))
  have b : En n m (llenar z 1) := .inl (basica t (by decide))
  have c : En n m (llenar z 2) := .inl (basica t (by decide))
  have r : En n m z := .inr ⟨t,ht⟩
  have g := genera t
  exact h.2 _ _ _ _ ⟨_,a,rfl⟩ ⟨_,b,rfl⟩ ⟨_,c,rfl⟩ ⟨_,r,rfl⟩
    (fun e => g.2 (inyectiva a r e)) ((refleja i a b c b).mpr fun j => (g.1 j).1)
    ((refleja i b c r c).mpr fun j => (g.1 j).2)

def Acotado (S : Nat → Prop) : Prop := ∃ M, ∀ i, S i → 1 ≤ i ∧ i ≤ M

theorem iguales (hq : 3 ≤ q) :
    ∃ (S : Nat → Prop) (u v : Nat), Acotado S ∧ S u ∧ S v ∧ u < v ∧ u%3 ≠ v%3 ∧
      (∃ c, Valida S q c) ∧ ∀ c, Valida S q c → c u = c v := by
  obtain ⟨n,m,z,hz,t,e,f⟩ := corte hq
  obtain ⟨i,hi⟩ := hz.2.1
  let a := llenar z 0
  let b := llenar z 1
  have ha : Datos n m i (numero n i a) := ⟨_,.inl (basica hz (by decide)),rfl⟩
  have hb : Datos n m i (numero n i b) := ⟨_,.inl (basica hz (by decide)),rfl⟩
  have lim : Acotado (Datos n m i) := by
    refine ⟨4+9*9^n,?_⟩
    rintro _ ⟨w,h,rfl⟩
    have := cota (limites h)
    have := (limites h i).1
    unfold numero
    omega
  have dif : (numero n i a)%3 ≠ (numero n i b)%3 := by
    have : a i = 0 := by simp [a,llenar,hi]
    have : b i = 1 := by simp [b,llenar,hi]
    unfold numero
    omega
  have ne : numero n i a ≠ numero n i b := by omega
  rcases Nat.lt_or_gt_of_ne ne with l|l
  · exact ⟨_,_,_,lim,ha,hb,l,dif,construccion i hq e,fun _ h => necesaria f hz t h⟩
  · exact ⟨_,_,_,lim,hb,ha,l,dif.symm,construccion i hq e,fun _ h => (necesaria f hz t h).symm⟩

#print axioms contar
#print axioms positiva
#print axioms iguales

end Erdos160.Subconjuntos
