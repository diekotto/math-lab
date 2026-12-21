module

public import Erdos160.SinUnPunto
public import Erdos160.Ternas

@[expose] public section
namespace Erdos160

def salto4 : List Nat :=
  [2, 0, 5, 4, 1, 6, 4, 0, 2, 3, 6, 5, 6, 3, 1, 4, 0, 2, 1, 5, 2, 6, 0, 5,
   3, 2, 3, 0, 2, 1, 0, 4, 4, 6, 5, 4, 4, 1, 3, 1, 5, 5, 3, 2, 6, 0, 6, 1,
   1, 2, 0, 0, 4, 2, 2, 3, 6, 3, 4, 4, 1, 5, 2, 5, 1, 0, 5, 4, 0, 6, 5, 3,
   2, 3, 6, 5, 1, 1, 0]

def salto11 : List Nat :=
  [5, 4, 6, 1, 1, 4, 2, 5, 5, 1, 3, 5, 3, 2, 0, 0, 1, 6, 6, 2, 4, 2, 6, 4,
   2, 0, 1, 0, 4, 6, 3, 4, 1, 3, 1, 5, 5, 3, 2, 6, 5, 5, 0, 2, 0, 6, 3, 2,
   4, 3, 2, 1, 4, 1, 0, 0, 3, 4, 0, 1, 6, 5, 5, 4, 6, 5, 1, 3, 2, 6, 6, 0,
   5, 0, 3, 2, 5, 4, 2]

theorem veinteNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧ P 8 11 ∧ P 39 11 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q⟩ := dieciseisNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,
    necesaria h salto4 (by decide +kernel), necesaria h salto4.reverse (by decide +kernel),
    necesaria h salto11 (by decide +kernel), necesaria h salto11.reverse (by decide +kernel)⟩

#print axioms veinteNecesarias

def salto10 : List Nat :=
  [0, 1, 0, 2, 3, 4, 1, 2, 2, 5, 1, 5, 0, 1, 4, 6, 3, 1, 5, 5, 4, 0, 6, 3,
   6, 4, 0, 6, 2, 4, 1, 2, 2, 3, 6, 2, 1, 0, 1, 5, 5, 3, 4, 4, 0, 6, 4, 0,
   5, 6, 6, 3, 2, 1, 3, 0, 0, 2, 1, 1, 5, 0, 5, 2, 3, 2, 1, 1, 6, 4, 3, 5,
   3, 4, 4, 6, 0, 5, 4]

theorem veintidosNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u⟩ := veinteNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,
    necesaria h salto10 (by decide +kernel), necesaria h salto10.reverse (by decide +kernel)⟩

#print axioms veintidosNecesarias

def salto15 : List Nat :=
  [0, 1, 0, 2, 3, 2, 4, 4, 0, 1, 4, 1, 5, 6, 6, 0, 5, 2, 0, 1, 2, 2, 5, 4,
   3, 3, 5, 6, 6, 4, 3, 6, 6, 0, 1, 5, 1, 4, 4, 0, 2, 1, 2, 0, 1, 5, 0, 3,
   3, 5, 4, 2, 2, 3, 6, 2, 0, 6, 6, 5, 4, 4, 3, 1, 0, 1, 4, 2, 5, 6, 0, 2,
   1, 1, 0, 3, 5, 2, 6]

def otroSalto7 : List Nat :=
  [0, 1, 0, 2, 3, 2, 4, 5, 4, 3, 2, 2, 5, 1, 1, 4, 0, 3, 3, 4, 6, 5, 6, 1,
   5, 6, 0, 6, 2, 5, 1, 3, 5, 0, 0, 2, 1, 0, 4, 3, 2, 3, 4, 4, 5, 6, 6, 4,
   3, 3, 1, 6, 6, 0, 2, 1, 0, 2, 1, 2, 3, 5, 5, 1, 0, 5, 0, 4, 4, 6, 5, 6,
   2, 3, 4, 1, 3, 1, 4]

theorem veintiseisNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 ∧ P 14 15 ∧ P 21 15 ∧ P 17 7 ∧ P 42 7 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w⟩ := veintidosNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,
    necesaria h salto15 (by decide +kernel), necesaria h salto15.reverse (by decide +kernel),
    necesaria h otroSalto7 (by decide +kernel), necesaria h otroSalto7.reverse (by decide +kernel)⟩

#print axioms veintiseisNecesarias

def salto13 : List Nat :=
  [0, 1, 2, 1, 3, 4, 0, 0, 5, 6, 0, 5, 6, 5, 1, 2, 3, 4, 3, 0, 5, 4, 2, 2,
   5, 6, 3, 6, 2, 3, 6, 5, 4, 0, 1, 0, 5, 1, 1, 3, 4, 0, 4, 3, 6, 2, 2, 5,
   1, 1, 0, 2, 1, 2, 6, 6, 3, 5, 4, 5, 0, 4, 0, 1, 3, 4, 2, 6, 6, 1, 2, 6,
   5, 0, 5, 2, 6, 4, 3]

theorem veintiochoNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 ∧ P 14 15 ∧ P 21 15 ∧
    P 17 7 ∧ P 42 7 ∧ P 3 13 ∧ P 38 13 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z,z'⟩ := veintiseisNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z,z',
    necesaria h salto13 (by decide +kernel), necesaria h salto13.reverse (by decide +kernel)⟩

#print axioms veintiochoNecesarias

def salto6 : List Nat :=
  [0, 0, 1, 2, 3, 4, 2, 1, 5, 1, 4, 5, 4, 6, 1, 1, 3, 2, 0, 2, 6, 6, 3, 5,
   3, 0, 5, 4, 0, 3, 0, 4, 4, 6, 5, 3, 4, 5, 2, 1, 2, 6, 6, 0, 1, 3, 2, 4,
   6, 3, 1, 0, 6, 0, 5, 2, 4, 1, 5, 4, 1, 2, 3, 2, 4, 6, 0, 5, 0, 2, 6, 0,
   5, 1, 3, 5, 6, 1, 3]

def salto20 : List Nat :=
  [0, 1, 2, 1, 0, 3, 3, 4, 5, 3, 2, 5, 2, 6, 6, 1, 5, 1, 4, 0, 6, 4, 4, 5,
   3, 0, 1, 0, 2, 6, 0, 2, 0, 5, 5, 2, 3, 3, 1, 5, 5, 3, 1, 4, 3, 4, 6, 0,
   4, 6, 4, 2, 1, 6, 6, 3, 2, 2, 5, 0, 0, 1, 2, 1, 5, 4, 0, 3, 3, 5, 0, 1,
   4, 6, 4, 2, 3, 1, 6]

theorem treintaYDosNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 ∧ P 14 15 ∧ P 21 15 ∧
    P 17 7 ∧ P 42 7 ∧ P 3 13 ∧ P 38 13 ∧
    P 5 6 ∧ P 57 6 ∧ P 14 20 ∧ P 6 20 := by
  obtain ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z,z',u₁,u₂⟩ := veintiochoNecesarias h
  exact ⟨a,b,c,d,e,f,g,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z,z',u₁,u₂,
    necesaria h salto6 (by decide +kernel), necesaria h salto6.reverse (by decide +kernel),
    necesaria h salto20 (by decide +kernel), necesaria h salto20.reverse (by decide +kernel)⟩

#print axioms treintaYDosNecesarias

def salto12 : List Nat :=
  [0, 0, 1, 2, 3, 0, 1, 4, 0, 5, 4, 6, 5, 2, 2, 3, 1, 3, 4, 4, 5, 2, 5, 6,
   3, 6, 2, 4, 6, 1, 6, 0, 0, 5, 1, 1, 3, 5, 4, 4, 0, 2, 4, 5, 2, 1, 6, 5,
   2, 3, 3, 1, 6, 0, 3, 0, 5, 6, 5, 4, 6, 3, 4, 4, 1, 6, 1, 2, 0, 1, 4, 0,
   5, 0, 2, 2, 1, 6, 2]

theorem treintaYCuatroNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 28 12 ∧ P 16 12 ∧
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 ∧ P 14 15 ∧ P 21 15 ∧
    P 17 7 ∧ P 42 7 ∧ P 3 13 ∧ P 38 13 ∧
    P 5 6 ∧ P 57 6 ∧ P 14 20 ∧ P 6 20 :=
  ⟨necesaria h salto12 (by decide +kernel), necesaria h salto12.reverse (by decide +kernel),
    treintaYDosNecesarias h⟩

#print axioms treintaYCuatroNecesarias

def salto19 : List Nat :=
  [0, 1, 2, 1, 3, 4, 4, 5, 6, 4, 0, 3, 0, 6, 2, 6, 3, 2, 2, 0, 5, 1, 5, 0,
   3, 5, 6, 4, 4, 2, 3, 2, 4, 1, 6, 4, 5, 2, 5, 3, 1, 3, 0, 1, 1, 5, 6, 0,
   0, 3, 1, 3, 4, 4, 6, 0, 4, 6, 2, 6, 5, 4, 2, 2, 0, 1, 5, 4, 3, 1, 3, 6,
   2, 5, 1, 6, 5, 0, 3]

theorem monocroma19 : Prueba 79 7 salto19 (12,19) ∧
    [12,31,50,69].map (pintar salto19) = [3,3,3,3] := by
  decide +kernel

theorem treintaYSeisNecesarias {P : Nat → Nat → Prop} (h : ¬ Admite P) :
    P 12 19 ∧ P 11 19 ∧ P 28 12 ∧ P 16 12 ∧
    P 2 25 ∧ P 3 25 ∧ P 53 2 ∧ P 21 2 ∧ P 61 1 ∧ P 16 1 ∧
    P 32 1 ∧ P 45 1 ∧ P 46 1 ∧ P 31 1 ∧ P 14 18 ∧ P 12 18 ∧
    P 14 17 ∧ P 15 17 ∧ P 40 7 ∧ P 19 7 ∧ P 12 4 ∧ P 56 4 ∧
    P 8 11 ∧ P 39 11 ∧ P 10 10 ∧ P 40 10 ∧ P 14 15 ∧ P 21 15 ∧
    P 17 7 ∧ P 42 7 ∧ P 3 13 ∧ P 38 13 ∧
    P 5 6 ∧ P 57 6 ∧ P 14 20 ∧ P 6 20 :=
  ⟨necesaria h salto19 monocroma19.1, necesaria h salto19.reverse (by decide +kernel),
    treintaYCuatroNecesarias h⟩

#print axioms monocroma19
#print axioms treintaYSeisNecesarias

/-- Each pair (a,d) denotes the ordinary row with start a and positive step d.
Any family that rules out seven colours has at least 555 distinct rows,
uses every position and contains the thirty-six displayed rows. -/
theorem obstruccion (rs : List (Nat × Nat))
    (hr : ∀ r ∈ rs, 1 ≤ r.1 ∧ 1 ≤ r.2 ∧ r.1+3*r.2 ≤ 79)
    (h : ¬ ∃ c : Nat → Nat, (∀ i, 1 ≤ i → i ≤ 79 → c i < 7) ∧
      ∀ a d, (a,d) ∈ rs →
        3 ≤ [c a, c (a+d), c (a+2*d), c (a+3*d)].eraseDups.length) :
    555 ≤ rs.eraseDups.length ∧
    (∀ i, 1 ≤ i → i ≤ 79 → ∃ a d, (a,d) ∈ rs ∧ i ∈ [a, a+d, a+2*d, a+3*d]) ∧
    (∀ r ∈ [(12,19),(11,19),(28,12),(16,12),(2,25),(3,25),(53,2),(21,2),(61,1),(16,1),
            (32,1),(45,1),(46,1),(31,1),(14,18),(12,18),
            (14,17),(15,17),(40,7),(19,7),
            (12,4),(56,4),(8,11),(39,11),(10,10),(40,10),
            (14,15),(21,15),(17,7),(42,7),(3,13),(38,13),
            (5,6),(57,6),(14,20),(6,20)], r ∈ rs) := by
  have imposible : ¬ Admite (fun a d => (a,d) ∈ rs) := by
    rintro ⟨c, hc, ok⟩
    apply h
    refine ⟨c,hc,?_⟩
    intro a d ha
    obtain ⟨h₁,h₂,h₃⟩ := hr _ ha
    exact ok a d h₁ h₂ h₃ ha
  refine ⟨?_,?_,?_⟩
  · apply Nat.le_of_not_gt
    intro corta
    have hu := Grupos.subfamilias rs.eraseDups (by omega)
      (fun r hmem => hr r (List.mem_eraseDups.mp hmem))
    exact imposible (by simpa only [List.mem_eraseDups] using hu)
  · intro i h₁ h₂
    apply Classical.byContradiction
    intro falta
    apply imposible
    obtain ⟨c,hc,ok⟩ := sinUnPunto i h₁ h₂
    refine ⟨c,hc,?_⟩
    intro a d ha hd hf hmem
    have hi : i ∉ [a, a+d, a+2*d, a+3*d] := fun hm => falta ⟨a,d,hmem,hm⟩
    simp only [List.mem_cons, List.not_mem_nil, or_false, not_or] at hi
    exact ok a d ha hd hf (Ne.symm hi.1) (Ne.symm hi.2.1)
      (Ne.symm hi.2.2.1) (Ne.symm hi.2.2.2)
  · simpa only [List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true]
      using treintaYSeisNecesarias imposible

#print axioms obstruccion

end Erdos160
