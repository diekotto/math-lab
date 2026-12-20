module

public import Erdos160.Seis

@[expose] public section
namespace Erdos160.Preguntas
open Seis

abbrev Par := Nat × Nat
abbrev Legal (p : Par) : Prop := 1 ≤ p.1 ∧ p.1 < p.2 ∧ p.2 ≤ 53
def respuesta (c : Nat → Nat) (p : Par) := c p.1 == c p.2
def vuelta (c : Nat → Nat) (i : Nat) := c (54-i)

/-- La misma partición si y solo si se mantienen todas las igualdades. -/
def Misma (c d : Nat → Nat) : Prop := ∀ p, Legal p → respuesta c p = respuesta d p

def Identifica {α : Type} (f : (Nat → Nat) → α) : Prop :=
  ∀ c d, Colorea 53 6 c → Colorea 53 6 d → f c = f d → Misma c d

def Distingue {α : Type} (f : (Nat → Nat) → α) : Prop :=
  ∀ x ∈ datos, ∀ y ∈ datos, f (cifra x) = f (cifra y) → x = y

theorem permutaSeis {f : Nat → Nat} (h : ∀ y, y < 6 → ∃ z, z < 6 ∧ f z = y)
    {i j : Nat} (hi : i < 6) (hj : j < 6) (he : f i = f j) : i = j := by
  apply Classical.byContradiction
  intro hij
  have sub : List.range 6 ⊆ ((List.range 6).erase i).map f := by
    intro x hx
    obtain ⟨z,hz,hf⟩ := h x (List.mem_range.mp hx)
    apply List.mem_map.mpr
    by_cases hz' : z = i
    · subst z
      exact ⟨j,(List.mem_erase_of_ne (Ne.symm hij)).mpr (List.mem_range.mpr hj),he.symm.trans hf⟩
    · exact ⟨z,(List.mem_erase_of_ne hz').mpr (List.mem_range.mpr hz),hf⟩
  have := List.nodup_range.length_le_of_subset sub
  rw [List.length_map, List.length_erase_of_mem (List.mem_range.mpr hi), List.length_range] at this
  omega

theorem representante (hc : Exhaustiva datos) {c : Nat → Nat} (h : Colorea 53 6 c) :
    ∃ x ∈ datos, Misma c (cifra x) := by
  obtain ⟨x,hx,f,hf,he⟩ := hc c h
  have hw := (colorea53 x hx).1
  refine ⟨x,hx,?_⟩
  rintro ⟨i,j⟩ ⟨hi,hij,hj⟩
  simp only [EnTramo,Nat.zero_add] at he
  simp only [respuesta,he i hi (by omega),he j (by omega) hj]
  by_cases e : cifra x i = cifra x j
  · simp [e]
  · have ne : f (cifra x i) ≠ f (cifra x j) :=
      fun h' => e (permutaSeis hf (hw i hi (by omega)) (hw j (by omega) hj) h')
    rw [beq_eq_false_iff_ne.mpr ne, beq_eq_false_iff_ne.mpr e]

theorem identifica {α : Type} (hc : Exhaustiva datos) {f : (Nat → Nat) → α}
    (respeta : ∀ c d, Misma c d → f c = f d)
    (separa : ∀ x ∈ datos, ∀ y ∈ datos, f (cifra x) = f (cifra y) → x = y) :
    Identifica f := by
  intro c d h₁ h₂ e
  obtain ⟨x,hx,a⟩ := representante hc h₁
  obtain ⟨y,hy,b⟩ := representante hc h₂
  have he := separa x hx y hy ((respeta _ _ a).symm.trans (e.trans (respeta _ _ b)))
  subst y
  exact fun p hp => (a p hp).trans (b p hp).symm

inductive Arbol where
  | hoja (r : Nat)
  | paso (i j : Nat) (si no : Arbol)

open Arbol

def leer (c : Nat → Nat) : Arbol → Nat
  | hoja x => x
  | paso i j a b => if respuesta c (i,j) then leer c a else leer c b

def correcto : Arbol → Bool
  | hoja _ => true
  | paso i j a b => decide (Legal (i,j)) && correcto a && correcto b

def altura : Arbol → Nat
  | hoja _ => 0
  | paso _ _ a b => (max (altura a) (altura b))+1

def hojas : Arbol → List Nat
  | hoja x => [x]
  | paso _ _ a b => hojas a ++ hojas b

theorem leerIgual (t : Arbol) (ht : correcto t = true) {c d : Nat → Nat} (h : Misma c d) :
    leer c t = leer d t := by
  induction t with
  | hoja => rfl
  | paso i j a b ha hb =>
    simp only [correcto, Bool.and_eq_true_iff, decide_eq_true_eq] at ht
    rw [leer, leer, h (i,j) ht.1.1, ha ht.1.2, hb ht.2]

theorem capacidad (t : Arbol) : (hojas t).length ≤ 2^altura t := by
  induction t with
  | hoja => simp [hojas, altura]
  | paso i j a b ha hb =>
    rw [hojas,List.length_append,altura,Nat.pow_succ,Nat.mul_two]
    exact Nat.add_le_add (Nat.le_trans ha (Nat.pow_le_pow_right (by decide) (Nat.le_max_left _ _)))
      (Nat.le_trans hb (Nat.pow_le_pow_right (by decide) (Nat.le_max_right _ _)))

theorem llega (t : Arbol) (c : Nat → Nat) : leer c t ∈ hojas t := by
  induction t with
  | hoja => simp [leer, hojas]
  | paso i j a b ha hb =>
    rw [hojas,leer]
    split
    · exact List.mem_append_left _ ha
    · exact List.mem_append_right _ hb

def arbol : Arbol :=
  paso 6 46
    (paso 16 48
       (paso 49 53
          (paso 3 41
             (paso 1 17
                (paso 1 4
                   (paso 1 45
                      (hoja 45)
                      (paso 7 39 (hoja 33) (hoja 35)))
                   (paso 2 5
                      (paso 2 50 (hoja 181) (hoja 183))
                      (hoja 189)))
                (paso 1 3
                   (paso 1 9
                      (hoja 22)
                      (paso 2 50 (hoja 2) (hoja 4)))
                   (paso 1 5
                      (hoja 163)
                      (paso 1 39 (hoja 185) (hoja 187)))))
             (paso 2 45
                (paso 3 39
                   (paso 1 3
                      (hoja 14)
                      (paso 1 4 (hoja 44) (hoja 165)))
                   (paso 1 3
                      (hoja 30)
                      (paso 1 4 (hoja 54) (hoja 173))))
                (paso 3 39
                   (paso 1 3
                      (hoja 20)
                      (paso 1 4 (hoja 39) (hoja 171)))
                   (paso 1 3
                      (hoja 28)
                      (paso 1 4 (hoja 49) (hoja 161))))))
          (paso 3 53
             (paso 2 45
                (paso 3 39
                   (paso 1 3
                      (hoja 13)
                      (paso 1 4 (hoja 43) (hoja 164)))
                   (paso 1 3
                      (hoja 29)
                      (paso 1 4 (hoja 53) (hoja 172))))
                (paso 3 39
                   (paso 1 3
                      (hoja 19)
                      (paso 1 4 (hoja 38) (hoja 170)))
                   (paso 1 3
                      (hoja 27)
                      (paso 1 4 (hoja 48) (hoja 160)))))
             (paso 1 17
                (paso 1 4
                   (paso 1 45
                      (paso 3 39 (hoja 37) (hoja 47))
                      (paso 7 39 (hoja 34) (hoja 36)))
                   (paso 2 5
                      (paso 2 50 (hoja 180) (hoja 182))
                      (hoja 188)))
                (paso 1 3
                   (paso 1 9
                      (paso 1 39 (hoja 18) (hoja 26))
                      (paso 2 50 (hoja 3) (hoja 5)))
                   (paso 1 5
                      (paso 1 39 (hoja 159) (hoja 169))
                      (paso 1 39 (hoja 184) (hoja 186)))))))
       (paso 2 13
          (paso 1 5
             (paso 1 10
                (paso 2 15
                   (paso 2 53
                      (hoja 55)
                      (paso 7 53 (hoja 56) (hoja 57)))
                   (paso 2 53
                      (hoja 58)
                      (paso 7 53 (hoja 59) (hoja 60))))
                (paso 2 40
                   (paso 6 52 (hoja 149) (hoja 150))
                   (paso 1 52
                      (hoja 151)
                      (paso 2 52 (hoja 152) (hoja 153)))))
             (paso 1 7
                (paso 1 15
                   (paso 1 53
                      (hoja 95)
                      (paso 2 53 (hoja 96) (hoja 97)))
                   (paso 1 53
                      (hoja 98)
                      (paso 2 53 (hoja 99) (hoja 100))))
                (paso 2 15
                   (paso 2 53
                      (hoja 101)
                      (paso 5 53 (hoja 102) (hoja 103)))
                   (paso 2 53
                      (hoja 104)
                      (paso 5 53 (hoja 105) (hoja 106))))))
          (paso 12 39
             (paso 49 53
                (paso 3 41
                   (paso 1 3
                      (hoja 21)
                      (paso 1 4 (hoja 46) (hoja 162)))
                   (paso 1 3
                      (hoja 25)
                      (paso 1 4 (hoja 52) (hoja 158))))
                (paso 3 49
                   (paso 1 3
                      (hoja 23)
                      (paso 1 4 (hoja 50) (hoja 156)))
                   (paso 1 3
                      (hoja 24)
                      (paso 1 4 (hoja 51) (hoja 157)))))
             (paso 1 5
                (paso 1 8
                   (paso 2 53
                      (hoja 61)
                      (paso 7 53 (hoja 62) (hoja 63)))
                   (paso 3 49
                      (hoja 166)
                      (paso 3 53 (hoja 167) (hoja 168))))
                (paso 1 3
                   (paso 1 49
                      (hoja 15)
                      (paso 1 53 (hoja 16) (hoja 17)))
                   (paso 3 49
                      (hoja 40)
                      (paso 3 53 (hoja 41) (hoja 42))))))))
    (paso 4 32
       (paso 15 17
          (paso 13 53
             (paso 2 13
                (paso 1 8
                   (paso 1 5
                      (paso 3 9 (hoja 66) (hoja 77))
                      (hoja 138))
                   (paso 1 3
                      (hoja 11)
                      (paso 3 9 (hoja 108) (hoja 127))))
                (paso 2 6
                   (paso 1 14
                      (hoja 7)
                      (paso 8 12 (hoja 6) (hoja 8)))
                   (paso 1 14
                      (hoja 1)
                      (paso 2 8 (hoja 10) (hoja 12)))))
             (paso 6 53
                (paso 1 5
                   (paso 2 51
                      (hoja 64)
                      (paso 3 9 (hoja 67) (hoja 78)))
                   (paso 1 51
                      (paso 3 9 (hoja 109) (hoja 128))
                      (paso 1 7 (hoja 111) (hoja 140))))
                (paso 1 5
                   (paso 2 51
                      (hoja 65)
                      (paso 3 9 (hoja 68) (hoja 79)))
                   (paso 1 51
                      (paso 3 9 (hoja 107) (hoja 126))
                      (paso 1 7 (hoja 110) (hoja 139))))))
          (paso 2 15
             (paso 1 5
                (paso 2 13
                   (paso 2 53
                      (hoja 74)
                      (paso 6 53 (hoja 75) (hoja 76)))
                   (paso 2 53
                      (hoja 80)
                      (paso 6 53 (hoja 81) (hoja 82))))
                (paso 1 7
                   (paso 1 53
                      (hoja 129)
                      (paso 2 53 (hoja 130) (hoja 131)))
                   (paso 2 53
                      (hoja 135)
                      (paso 5 53 (hoja 136) (hoja 137)))))
             (paso 4 51
                (paso 1 5
                   (paso 1 10
                      (paso 6 53 (hoja 69) (hoja 70))
                      (paso 6 52 (hoja 147) (hoja 148)))
                   (paso 1 53 (hoja 115) (hoja 116)))
                (paso 1 5
                   (paso 2 53
                      (hoja 71)
                      (paso 6 53 (hoja 72) (hoja 73)))
                   (paso 1 53
                      (hoja 112)
                      (paso 2 53 (hoja 113) (hoja 114)))))))
       (paso 1 20
          (paso 31 47
             (paso 2 4
                (paso 1 9
                   (paso 1 53
                      (paso 2 49 (hoja 132) (hoja 134))
                      (hoja 133))
                   (paso 1 50
                      (hoja 120)
                      (paso 2 50 (hoja 121) (hoja 122))))
                (paso 2 14
                   (paso 1 3
                      (hoja 31)
                      (paso 1 53 (hoja 196) (hoja 197)))
                   (paso 1 3
                      (hoja 9)
                      (paso 4 50 (hoja 192) (hoja 193)))))
             (paso 2 14
                (paso 1 31
                   (paso 1 50
                      (hoja 117)
                      (paso 2 50 (hoja 118) (hoja 119)))
                   (paso 1 50
                      (hoja 123)
                      (paso 2 50 (hoja 124) (hoja 125))))
                (paso 1 5
                   (paso 3 50
                      (hoja 83)
                      (paso 6 53 (hoja 84) (hoja 85)))
                   (paso 1 31
                      (paso 4 50 (hoja 190) (hoja 191))
                      (paso 4 50 (hoja 194) (hoja 195))))))
          (paso 50 52
             (paso 17 23
                (paso 1 24
                   (paso 2 4
                      (hoja 90)
                      (paso 4 6 (hoja 145) (hoja 176)))
                   (paso 1 2
                      (hoja 0)
                      (paso 1 4 (hoja 32) (hoja 179))))
                (paso 6 23
                   (paso 2 4
                      (hoja 86)
                      (paso 4 6 (hoja 141) (hoja 177)))
                   (paso 2 4
                      (hoja 88)
                      (paso 4 6 (hoja 143) (hoja 178)))))
             (paso 1 22
                (paso 2 4
                   (paso 6 23
                      (hoja 87)
                      (paso 7 23 (hoja 89) (hoja 91)))
                   (paso 4 23
                      (hoja 142)
                      (paso 7 23 (hoja 144) (hoja 146))))
                (paso 2 4
                   (paso 2 49
                      (paso 6 53 (hoja 92) (hoja 93))
                      (hoja 94))
                   (paso 1 10
                      (paso 6 53 (hoja 174) (hoja 175))
                      (paso 2 52 (hoja 154) (hoja 155))))))))

def indice (c : Nat → Nat) := leer c arbol

theorem ocho : correcto arbol = true ∧ altura arbol = 8 := by decide +kernel

set_option maxRecDepth 4096 in
theorem lectura : ∀ x ∈ datos, datos[indice (cifra x)]! = x := by decide +kernel

theorem distingue (x : Nat) (hx : x ∈ datos) (y : Nat) (hy : y ∈ datos)
    (e : indice (cifra x) = indice (cifra y)) : x = y := by
  have he := lectura x hx
  rw [e,lectura y hy] at he
  exact he.symm

theorem reconoce (hc : Exhaustiva datos) : Identifica indice :=
  identifica hc (fun _ _ h => leerIgual _ ocho.1 h) distingue

theorem orientadas : datos.Pairwise (fun x y => ¬ Misma (cifra x) (cifra y)) := by
  apply (List.nodup_iff_pairwise_ne.mp recuento.2).imp_of_mem
  intro x y hx hy ne eq
  exact ne (distingue _ hx _ hy (leerIgual _ ocho.1 eq))

theorem necesarias (t : Arbol) (h : Distingue (fun c => leer c t)) : 8 ≤ altura t := by
  have nd : (datos.map (fun x => leer (cifra x) t)).Nodup := by
    rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
    apply (List.nodup_iff_pairwise_ne.mp recuento.2).imp_of_mem
    intro x y hx hy ne e
    exact ne (h x hx y hy e)
  have incl : datos.map (fun x => leer (cifra x) t) ⊆ hojas t := by
    intro x hx
    obtain ⟨z,_,e⟩ := List.mem_map.mp hx
    exact e ▸ llega t (cifra z)
  have hsize := Nat.le_trans (nd.length_le_of_subset incl) (capacidad t)
  rw [List.length_map,recuento.1] at hsize
  apply Nat.le_of_not_gt
  intro hlt
  have := Nat.le_trans hsize (Nat.pow_le_pow_right (by decide) (show altura t ≤ 7 by omega))
  omega

theorem alMenos198 :
    ∃ cs : List (Nat → Nat), cs.length = 198 ∧ (∀ c ∈ cs, Colorea 53 6 c) ∧
      cs.Pairwise (fun c d => ¬ Misma c d) := by
  refine ⟨datos.map cifra, by rw [List.length_map,recuento.1], ?_, List.pairwise_map.mpr orientadas⟩
  intro c hc
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hc
  exact colorea53 x hx

def mitad := datos.filter (fun x => indice (cifra x) < indice (vuelta (cifra x)))

theorem gira {c d : Nat → Nat} (h : Misma (vuelta c) d) : Misma c (vuelta d) := by
  rintro ⟨i,j⟩ ⟨hi,hij,hj⟩
  have hh := h (54-j,54-i) ⟨by omega,by omega,by omega⟩
  simp only [respuesta, vuelta, show 54-(54-j) = j by omega,
    show 54-(54-i) = i by omega] at hh
  have con (a b : Nat) : (b == a) = (a == b) := by
    by_cases hab : a = b
    · simp [hab]
    · rw [beq_eq_false_iff_ne.mpr hab,beq_eq_false_iff_ne.mpr (Ne.symm hab)]
  exact (con _ _).symm.trans (hh.trans (con _ _))

set_option maxRecDepth 4096 in
theorem cardinal : mitad.length = 99 := by decide +kernel

theorem alMenos99 :
    ∃ cs : List (Nat → Nat), cs.length = 99 ∧ (∀ c ∈ cs, Colorea 53 6 c) ∧
      cs.Pairwise (fun c d => ¬ Misma c d ∧ ¬ Misma (vuelta c) d) := by
  refine ⟨mitad.map cifra, by rw [List.length_map,cardinal], ?_, List.pairwise_map.mpr ?_⟩
  · intro c hc
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hc
    exact colorea53 x (List.mem_filter.mp hx).1
  · apply (List.Pairwise.filter _ orientadas).imp_of_mem
    intro x y hx hy ne
    refine ⟨ne, ?_⟩
    intro eq
    have ax : indice (cifra x) < indice (vuelta (cifra x)) :=
      of_decide_eq_true (List.mem_filter.mp hx).2
    have ay : indice (cifra y) < indice (vuelta (cifra y)) :=
      of_decide_eq_true (List.mem_filter.mp hy).2
    unfold indice at ax ay
    rw [leerIgual _ ocho.1 eq, leerIgual _ ocho.1 (gira eq)] at ax
    omega

def evaluar (ps : List Par) (c : Nat → Nat) := ps.map (respuesta c)

def fijas : List Par :=
  [(1,5), (1,47), (2,13), (2,48), (2,52), (3,9), (4,9), (4,40), (5,41), (6,46),
   (7,39), (8,31), (14,50), (15,28), (18,53),
   (23,42), (23,49),
   (31,39), (45,50), (45,51), (48,52), (49,53)]

theorem legales : fijas.length = 22 ∧ ∀ p ∈ fijas, Legal p := by decide +kernel

set_option maxRecDepth 4096 in
theorem distintas : (datos.map (fun x => evaluar fijas (cifra x))).Nodup := by decide +kernel

theorem separan : Distingue (evaluar fijas) := by
  intro x hx y hy e
  obtain ⟨i,hi,rfl⟩ := List.mem_iff_getElem.mp hx
  obtain ⟨j,hj,rfl⟩ := List.mem_iff_getElem.mp hy
  have eq : i = j := distintas.eq_of_getElem_eq
    (by simpa using hi) (by simpa using hj) (by simpa using e)
  subst j
  rfl

theorem reconoceFijas (hc : Exhaustiva datos) : Identifica (evaluar fijas) := by
  apply identifica hc _ separan
  intro c d h
  exact List.map_congr_left (fun p hp => h p (legales.2 p hp))

/-- Pares de índices del catálogo desde cero. Se permiten grupos repetidos. -/
def grupos : List (List Par) :=
  [[(69,72)],
   [(86,90)],
   [(45,49)],
   [(7,8)],
   [(47,49)],
   [(55,101)],
   [(147,148)],
   [(148,150)],
   [(150,153)],
   [(2,181)],
   [(15,18)],
   [(33,35)],
   [(33,35)],
   [(64,69)],
   [(64,69)],
   [(92,93)],
   [(32,179)],
   [(89,144),(143,178),(86,177)],
   [(190,191),(120,122),(120,121)],
   [(33,54),(66,77),(83,85)],
   [(86,90),(86,88),(88,90)],
   [(118,124),(120,123),(118,121)],
   [(118,124),(120,123),(118,121)],
   [(57,63),(7,11),(93,94)],
   [(1,7),(1,11),(7,11)],
   [(13,19),(15,18),(13,16)],
   [(66,77),(55,74),(58,66)],
   [(152,153),(151,152),(151,153)],
   [(2,3),(69,70),(84,85)],
   [(33,187),(92,133),(0,32)]]

abbrev ParValido (p : Par) : Prop := p.1 < p.2 ∧ p.2 < datos.length

def separa (p q : Par) : Nat :=
  if respuesta (cifra datos[p.1]!) q = respuesta (cifra datos[p.2]!) q then 0 else 1

def veces (g : List Par) (q : Par) := (g.map (fun p => separa p q)).sum
def toca (g : List Par) (q : Par) := if veces g q = 0 then 0 else 1
def coste (q : Par) := (grupos.map (fun g => toca g q)).sum
def demanda (g : List Par) := (g.length+1)/2

theorem requisitos : (grupos.map demanda).sum = 43 ∧
    ∀ g ∈ grupos, ∀ p ∈ g, ParValido p := by decide +kernel

abbrev Acotada (q : Par) : Prop := coste q ≤ 2 ∧ ∀ g ∈ grupos, veces g q ≤ 2

theorem intercambia {α β : Type} (as : List α) (bs : List β) (f : α → β → Nat)
    (k : α → Nat) (h : ∀ a ∈ as, k a ≤ (bs.map (f a)).sum) :
    (as.map k).sum ≤ (bs.map (fun b => (as.map (fun a => f a b)).sum)).sum := by
  induction as with
  | nil => simp
  | cons a as ih =>
    rw [List.forall_mem_cons] at h
    have e : (bs.map (fun b => ((a::as).map (fun i => f i b)).sum)).sum =
        (bs.map (f a)).sum + (bs.map (fun b => (as.map (fun i => f i b)).sum)).sum := by
      clear h ih
      induction bs with
      | nil => rfl
      | cons b bs hb =>
        rw [List.map_cons, List.sum_cons, hb]
        simp only [List.map_cons, List.sum_cons]
        omega
    rw [e, List.map_cons, List.sum_cons]
    exact Nat.add_le_add h.1 (ih h.2)

theorem dobleSuma {α : Type} (xs : List α) (f g : α → Nat) (h : ∀ x ∈ xs, f x ≤ 2*g x) :
    (xs.map f).sum ≤ 2 * (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.forall_mem_cons] at h
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add h.1 (ih h.2)

theorem unidades {α : Type} (l : List α) : (l.map (fun _ => 1 : α → Nat)).sum = l.length := by
  induction l with
  | nil => rfl
  | cons a as ih => simp [ih, Nat.add_comm]

theorem deIdentifica {α : Type} {f : (Nat → Nat) → α} (h : Identifica f) : Distingue f := by
  intro x hx y hy he
  exact distingue _ hx _ hy (leerIgual _ ocho.1 (h _ _ (colorea53 _ hx) (colorea53 _ hy) he))

theorem separada {ps : List Par} (h : Distingue (evaluar ps)) (p : Par) (hp : ParValido p) :
    1 ≤ (ps.map (separa p)).sum := by
  apply Nat.le_of_not_gt
  intro poca
  have todas : ∀ q ∈ ps, separa p q = 0 := by
    clear h
    induction ps with
    | nil => simp
    | cons q qs ih =>
      rw [List.map_cons, List.sum_cons] at poca
      rw [List.forall_mem_cons]
      exact ⟨by omega, ih (by omega)⟩
  have e : evaluar ps (cifra datos[p.1]!) = evaluar ps (cifra datos[p.2]!) := by
    apply List.map_congr_left
    intro q hq
    have := todas q hq
    unfold separa at this
    split at this
    · assumption
    · contradiction
  have hi := Nat.lt_trans hp.1 hp.2
  have mem (i : Nat) (hi : i < datos.length) : datos[i]! ∈ datos := by
    rw [getElem!_pos datos i hi]
    exact List.getElem_mem hi
  have eq := h _ (mem _ hi) _ (mem _ hp.2) e
  exact Nat.ne_of_lt hp.1 ((List.Nodup.getElem!_inj hi hp.2 recuento.2).mp eq)

theorem cotaGrupo {ps : List Par} (h : Distingue (evaluar ps))
    (ok : ∀ q ∈ ps, Acotada q) (g : List Par) (hg : g ∈ grupos) :
    demanda g ≤ (ps.map (toca g)).sum := by
  have a : g.length ≤ (ps.map (veces g)).sum := by
    rw [← unidades g]
    exact intercambia g ps separa (fun _ => 1) (fun p hp => separada h p (requisitos.2 g hg p hp))
  have b := dobleSuma ps (veces g) (toca g) (by
    intro q hq
    have := (ok q hq).2 g hg
    unfold toca
    split <;> omega)
  unfold demanda
  omega

theorem cotaFijas {ps : List Par} (h : Distingue (evaluar ps))
    (ok : ∀ q ∈ ps, Acotada q) : 22 ≤ ps.length := by
  have a : 43 ≤ (ps.map coste).sum := by
    rw [← requisitos.1]
    exact intercambia grupos ps toca demanda (cotaGrupo h ok)
  have b := dobleSuma ps coste (fun _ => 1) (fun q hq => (ok q hq).1)
  rw [unidades] at b
  omega

abbrev Columna (i : Nat) := ∀ j ∈ List.range i, Acotada (j+1,i+1)

set_option maxHeartbeats 3000000 in
set_option maxRecDepth 4096 in
theorem cuentas : ∀ i ∈ List.range 53, Columna i := by
  simp only [List.range_succ, List.range_zero, List.forall_mem_append,
    List.forall_mem_cons, List.not_mem_nil, false_implies, implies_true, and_true, true_and]
  repeat' first | apply And.intro | as_aux_lemma => decide +kernel

theorem acotada (p : Par) (hp : Legal p) : Acotada p := by
  rcases p with ⟨i,j⟩
  rcases hp with ⟨hi,hij,hj⟩
  simp only at hi hij hj
  simpa only [Nat.sub_add_cancel hi, Nat.sub_add_cancel (show 1 ≤ j by omega)] using
    (cuentas (j-1) (List.mem_range.mpr (by omega)) (i-1) (List.mem_range.mpr (by omega)))

theorem adaptativas :
    (∃ t, correcto t = true ∧ altura t = 8 ∧ Distingue (fun c => leer c t)) ∧
    (∀ t, Distingue (fun c => leer c t) → 8 ≤ altura t) :=
  ⟨⟨arbol, ocho.1, ocho.2, distingue⟩, necesarias⟩

theorem prefijadas :
    (∃ ps, (∀ p ∈ ps, Legal p) ∧ ps.length = 22 ∧ Distingue (evaluar ps)) ∧
    (∀ ps, (∀ p ∈ ps, Legal p) → Distingue (evaluar ps) → 22 ≤ ps.length) :=
  ⟨⟨fijas,legales.2,legales.1,separan⟩, fun _ hp h => cotaFijas h (fun p hm => acotada p (hp p hm))⟩

theorem minimos (hc : Exhaustiva datos) :
    (∃ t, correcto t = true ∧ altura t = 8 ∧ Identifica (fun c => leer c t)) ∧
    (∀ t, Identifica (fun c => leer c t) → 8 ≤ altura t) ∧
    (∃ ps, (∀ p ∈ ps, Legal p) ∧ ps.length = 22 ∧ Identifica (evaluar ps)) ∧
    (∀ ps, (∀ p ∈ ps, Legal p) → Identifica (evaluar ps) → 22 ≤ ps.length) :=
  ⟨⟨arbol,ocho.1,ocho.2,reconoce hc⟩, fun t h => necesarias t (deIdentifica h),
   ⟨fijas,legales.2,legales.1,reconoceFijas hc⟩, fun ps hp h => prefijadas.2 ps hp (deIdentifica h)⟩

#print axioms ocho
#print axioms lectura
#print axioms distintas
#print axioms alMenos198
#print axioms alMenos99
#print axioms cuentas
#print axioms adaptativas
#print axioms prefijadas
#print axioms minimos

end Erdos160.Preguntas
