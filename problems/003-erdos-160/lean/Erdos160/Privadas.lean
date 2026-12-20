module

public import Erdos160.Ramsey

@[expose] public section
namespace Erdos160.Palabras

abbrev Palabra := Nat → Nat

def Cotas (n b : Nat) (w : Palabra) : Prop :=
  ∀ i, w i ≤ b ∧ (n ≤ i → w i = 1)

def Privada (n : Nat) (z : Palabra) : Prop :=
  Cotas n 3 z ∧ (∃ i, z i = 3) ∧ ∀ i j, z i = 3 →
    (z j = 2 → j < i) ∧ (z j = 0 → i < j)

def llenar (z : Palabra) (t : Nat) : Palabra := fun i => if z i = 3 then t else z i

theorem basica {n t : Nat} {z : Palabra} (h : Privada n z) (ht : t ≤ 2) :
    Cotas n 2 (llenar z t) := by
  intro i
  have := h.1 i
  unfold llenar
  split <;> omega

private def marca (a : Nat) (l : List Nat) : Palabra :=
  fun i => if i ∈ l.take a then 2 else if i ∈ l.drop a then 0 else 1

private def combinar (A D B : List Nat) : Palabra :=
  fun i => if i ∈ A then 2 else if i ∈ D then 3 else if i ∈ B then 0 else 1

private theorem bloques {n : Nat} {A D B : List Nat}
    (sub : (A ++ D ++ B).Sublist (List.range n)) (d : 0 < D.length) :
    let z := combinar A D B
    Privada n z ∧ llenar z 1 = marca A.length (A++B) ∧
      llenar z 2 = marca (A++D).length (A++D++B) ∧
      llenar z 0 = marca A.length (A++D++B) := by
  have ord := List.Pairwise.sublist sub (List.pairwise_lt_range (n:=n))
  have iz := (List.pairwise_append.mp (List.pairwise_append.mp ord).1).2.2
  have de := (List.pairwise_append.mp ord).2.2
  have sep (i : Nat) (hi : i ∈ D) : i ∉ A ∧ i ∉ B :=
    ⟨fun h => Nat.lt_irrefl _ (iz i h i hi),
     fun h => Nat.lt_irrefl _ (de i (by simp [hi]) i h)⟩
  refine ⟨⟨?_,?_,?_⟩,?_,?_,?_⟩
  · intro i
    have := fun h => List.mem_range.mp (sub.mem (a:=i) h)
    simp only [List.mem_append] at this
    grind [combinar]
  · obtain ⟨i,t,e⟩ := List.exists_cons_of_length_pos d
    have h : i ∈ D := by simp [e]
    exact ⟨i,by simp [combinar,h,(sep _ h).1]⟩
  · intro i j h
    grind [combinar]
  · funext i
    simp only [marca,List.take_left,List.drop_left]
    grind [llenar,combinar]
  · funext i
    simp only [marca,List.take_left,List.drop_left,List.mem_append]
    grind [llenar,combinar]
  · funext i
    rw [List.append_assoc]
    simp only [marca,List.take_left,List.drop_left,List.mem_append]
    grind [llenar,combinar]

/-- El color de cada palabra básica está en la paleta. Alguna terna es monocolor. -/
theorem terna (q : Nat) :
    ∃ n : Nat, ∀ c : Palabra → Nat, (∀ w, c w < q) →
      ∃ z, Privada n z ∧ c (llenar z 0) = c (llenar z 1) ∧ c (llenar z 1) = c (llenar z 2) := by
  obtain ⟨B,hB⟩ := Ramsey.esquina q
  obtain ⟨n,hN⟩ := Ramsey.simultanea q (fun p => p.1+p.2) (Ramsey.cuadrado B) (2*B)
  refine ⟨n,?_⟩
  intro c col
  obtain ⟨s,sub,len,h⟩ := hN (List.range n) (by simp) (fun p l => c (marca p.1 l)) (fun _ _ => col _)
  let f i j := c (marca i (s.take (i+j)))
  have dato (i j : Nat) (hi : i ≤ B) (hj : j ≤ B) (l : List Nat)
      (g : l.Sublist s) (k : l.length = i+j) : c (marca i l) = f i j :=
    h _ (Ramsey.casilla hi hj) _ _ g (List.take_sublist (i+j) s) k
      (by simp only [List.length_take]; omega)
  obtain ⟨a,b,d,hd,ha,hb,e,g⟩ := hB f fun _ _ => col _
  let A := s.take a
  let D := (s.drop a).take d
  let T := (s.drop (a+d)).take b
  have la : A.length = a := by simp only [A,List.length_take]; omega
  have ld : D.length = d := by simp only [D,List.length_take,List.length_drop]; omega
  have lt : T.length = b := by simp only [T,List.length_take,List.length_drop]; omega
  have st : (A++D++T).Sublist s := by
    have hh := List.take_sublist (a+d+b) s
    rw [List.take_add,List.take_add] at hh
    exact hh
  have sr : (A++T).Sublist s := by
    rw [List.append_assoc] at st
    exact ((List.sublist_append_right D T).append_left A).trans st
  obtain ⟨z,u,v,w⟩ := bloques (st.trans sub) (by omega)
  refine ⟨_,z,?_,?_⟩
  · rw [w,u,la,dato a (b+d) (by omega) hb _ st (by simp only [List.length_append]; omega),
        dato a b (by omega) (by omega) _ sr (by simp [la,lt]),g]
  · rw [u,v,List.length_append,la,ld,dato a b (by omega) (by omega) _ sr (by simp [la,lt]),
        dato (a+d) b ha (by omega) _ st (by simp [la,ld,lt,Nat.add_assoc]),e]

variable {n : Nat} {a b c d : Palabra}

def Admitida (n : Nat) (w : Palabra) : Prop := Cotas n 2 w ∨ Privada n w

private theorem tope (h : Admitida n a) (i : Nat) : a i ≤ 3 := by
  rcases h with t|t
  · have := (t i).1
    omega
  · exact (t.1 i).1

private theorem conTres (h : Admitida n a) {i : Nat} (hi : a i = 3) : Privada n a := by
  rcases h with t|t
  · have := (t i).1
    omega
  · exact t

def Linea (a b c d : Palabra) : Prop :=
  ∀ i, a i + c i = b i + b i ∧ b i + d i = c i + c i

theorem genera (h : Privada n d) : Linea (llenar d 0) (llenar d 1) (llenar d 2) d ∧
    llenar d 0 ≠ d := by
  constructor
  · intro j
    unfold llenar
    split <;> omega
  · obtain ⟨i,u⟩ := h.2.1
    intro eq
    have := congrFun eq i
    simp [llenar,u] at this

private theorem orden (u : Admitida n a) (w : Admitida n c) (x : Admitida n d)
    (h : Linea a b c d) {i : Nat} (s : a i < d i) :
    Privada n d ∧ a = llenar d 0 ∧ b = llenar d 1 ∧ c = llenar d 2 := by
  have p := h i
  have lim := tope x i
  have f : a i = 0 := by omega
  have g : c i = 2 := by omega
  have t := conTres x (i:=i) (by omega)
  have dig (j : Nat) : a j = llenar d 0 j ∧ b j = llenar d 1 j ∧ c j = llenar d 2 j := by
    have rel := h j
    have la := tope u j
    have ld := tope x j
    have a3 : a j ≠ 3 := by
      intro contra
      have l := ((conTres u contra).2.2 j i contra).2 f
      rcases (show d j = 0 ∨ c j = 3 by omega) with z|z
      · have := (t.2.2 i j (by omega)).2 z
        omega
      · have := ((conTres w z).2.2 j i z).1 g
        omega
    unfold llenar
    split <;> omega
  exact ⟨t,funext fun j => (dig j).1,funext fun j => (dig j).2.1,funext fun j => (dig j).2.2⟩

theorem privadas (u : Admitida n a) (v : Admitida n b) (w : Admitida n c) (x : Admitida n d)
    (h : Linea a b c d) (ne : a ≠ d) :
    (Privada n d ∧ a = llenar d 0 ∧ b = llenar d 1 ∧ c = llenar d 2) ∨
    (Privada n a ∧ d = llenar a 0 ∧ c = llenar a 1 ∧ b = llenar a 2) := by
  have : ∃ i, a i ≠ d i := Classical.byContradiction fun z => ne
    (funext fun i => Classical.byContradiction fun r => z ⟨i,r⟩)
  obtain ⟨i,hi⟩ := this
  rcases Nat.lt_or_gt_of_ne hi with l|l
  · exact Or.inl (orden u w x h l)
  · exact Or.inr (orden x v u (fun j => by have := h j; omega) l)

#print axioms terna
#print axioms genera
#print axioms privadas

end Erdos160.Palabras
