/-! Enunciado de la ruta A y validez del comprobador para cualquier lista de aristas. -/

namespace Hipercubo

/-- Las aristas se escriben una sola vez, de menor a mayor. -/
def DelCubo (E : List (Nat × Nat)) : Prop :=
  ∀ u v, (u, v) ∈ E → u < v ∧ v < 512 ∧ ∃ i < 9, u ^^^ v = 2^i

def Une (E : List (Nat × Nat)) (u v : Nat) : Prop :=
  (u, v) ∈ E ∨ (v, u) ∈ E

/-- En un grafo sin lazos, los vértices consecutivos ya son distintos. -/
def SinC4 (E : List (Nat × Nat)) : Prop :=
  ∀ a b c d, Une E a b → Une E b c → Une E c d → Une E d a → a ≠ c → b ≠ d → False

structure EsSolucion (minimo : Nat) (E : List (Nat × Nat)) : Prop where
  cantidad : minimo ≤ E.length
  distintas : E.Nodup
  cubo : DelCubo E
  libre : SinC4 E

/-- Objetivo abierto. La cota es independiente del tamaño declarado por el generador. -/
def RutaA : Prop := ∃ E, EsSolucion 1533 E

/-- `x` tiene exactamente un bit encendido. -/
def unBit (x : Nat) : Bool := x != 0 && x &&& (x - 1) == 0

/-- Cada par es una arista de Q9 escrita como (menor, mayor). -/
def bienFormada (l : List (Nat × Nat)) : Bool :=
  l.all fun e => e.1 < e.2 && e.2 < 512 && unBit (e.1 ^^^ e.2)

/-- Orden lexicográfico estricto. Una lista creciente no repite aristas. -/
def creciente : List (Nat × Nat) → Bool
  | a :: b :: resto => (a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)) && creciente (b :: resto)
  | _ => true

/-- Máscara de la dirección `i`: enciende el bit `u` por cada arista `(u, u + 2^i)` de la lista. -/
def mascaraDe (l : List (Nat × Nat)) (i : Nat) : Nat :=
  l.foldl (fun m e => if e.2 == e.1 + 2^i then m ||| 2^e.1 else m) 0

/-- ¿Está la arista entre `u` y `u + 2^i`? -/
def tiene (ms : List Nat) (u i : Nat) : Bool := (ms.getD i 0).testBit u

/-- Ningún cuadrado conserva sus cuatro lados. El cuadrado de base `u` y direcciones `i < j`,
con esos dos bits apagados en `u`, tiene vértices `u`, `u + 2^i`, `u + 2^j` y `u + 2^i + 2^j`. -/
def sinCuadrados (ms : List Nat) : Bool :=
  (List.range 9).all fun j => (List.range j).all fun i => (List.range 512).all fun u =>
    u.testBit i || u.testBit j ||
      !(tiene ms u i && tiene ms u j && tiene ms (u + 2^j) i && tiene ms (u + 2^i) j)

variable {E : List (Nat × Nat)}

theorem aristasDelCubo (h : bienFormada E = true) : DelCubo E := by
  intro u v e
  have hex := List.all_eq_true.mp h (u, v) e
  simp [unBit] at hex
  obtain ⟨⟨hu, hv⟩, hn, hb⟩ := hex
  obtain ⟨i, hi⟩ := Nat.ne_zero_and_sub_one_eq_zero_iff_isPowerOfTwo.mp ⟨hn, hb⟩
  refine ⟨hu, hv, i, ?_, hi⟩
  have hlt : u ^^^ v < 2^9 := Nat.xor_lt_two_pow (by omega) (by omega)
  rw [hi] at hlt
  exact (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hlt

private def Antes (e f : Nat × Nat) : Prop :=
  e.1 < f.1 ∨ (e.1 = f.1 ∧ e.2 < f.2)

private theorem orden (l : List (Nat × Nat)) (h : creciente l = true) : l.Pairwise Antes := by
  match l with
  | [] => exact .nil
  | [a] => simp
  | a :: b :: t =>
    simp [creciente] at h
    have r := orden (b :: t) h.2
    refine List.pairwise_cons.mpr ⟨?_, r⟩
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact h.1
    have hb := (List.pairwise_cons.mp r).1 x hx
    unfold Antes at hb ⊢
    omega

theorem sinRepetir (h : creciente E = true) : E.Nodup := by
  apply (orden E h).imp
  intro a b hab he
  subst b
  simp [Antes] at hab

private theorem bitAcumulado (l : List (Nat × Nat)) (i u m : Nat) :
    (l.foldl (fun w e => if e.2 == e.1 + 2^i then w ||| 2^e.1 else w) m).testBit u = true ↔
      m.testBit u = true ∨ (u, u + 2^i) ∈ l := by
  induction l generalizing m with
  | nil => simp
  | cons e t ih =>
    rcases e with ⟨x, y⟩
    by_cases h : y = x + 2^i
    · subst y
      simp only [List.foldl_cons, beq_self_eq_true, ite_true, ih, Nat.testBit_or,
        Nat.testBit_two_pow, Bool.or_eq_true, decide_eq_true_eq, List.mem_cons, Prod.mk.injEq]
      grind
    · simp [List.foldl_cons, h]
      grind

theorem mascaraExacta (u i : Nat) (hi : i < 9) :
    tiene ((List.range 9).map (mascaraDe E)) u i = true ↔ (u, u + 2^i) ∈ E := by
  unfold tiene
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem (by simpa using hi)]
  simpa [mascaraDe] using bitAcumulado E i u 0

/-- El recorrido por las máscaras equivale a mirar los cuatro pares en la lista. -/
theorem cuadradosExactos :
    sinCuadrados ((List.range 9).map (mascaraDe E)) = true ↔
    ∀ j, j < 9 → ∀ i, i < j → ∀ u, u < 512 →
      u.testBit i = false → u.testBit j = false →
      (u, u + 2^i) ∈ E → (u, u + 2^j) ∈ E →
      (u + 2^j, u + 2^j + 2^i) ∈ E → (u + 2^i, u + 2^i + 2^j) ∈ E → False := by
  simp only [sinCuadrados, List.all_eq_true, List.mem_range]
  refine forall_congr' fun j => imp_congr_right fun hj => forall_congr' fun i =>
    imp_congr_right fun hij => forall_congr' fun u => imp_congr_right fun _ => ?_
  have hi := Nat.lt_trans hij hj
  have neg (b : Bool) : (!b) = true ↔ ¬ b = true := by cases b <;> decide
  simp only [Bool.or_eq_true, neg, Bool.and_eq_true, mascaraExacta _ i hi, mascaraExacta _ j hj]
  grind

private theorem cambioBit (u i : Nat) (hu : u < 512) (hi : i < 9) :
    u ^^^ 2^i = if u.testBit i then u - 2^i else u + 2^i := by
  have tabla : ((List.range 9).all fun j => (List.range 512).all fun x =>
    x ^^^ 2^j == (if x.testBit j then x - 2^j else x + 2^j)) = true := by decide +kernel
  simp only [List.all_eq_true, List.mem_range, beq_iff_eq] at tabla
  exact tabla i hi u hu

private theorem paso {u v i : Nat} (h : u ^^^ v = 2^i) : v = u ^^^ 2^i := by
  rw [← h, ← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]

private theorem dosPasos {a b c i k : Nat} (hab : a ^^^ b = 2^i)
    (hbc : b ^^^ c = 2^k) : a ^^^ c = 2^i ^^^ 2^k := by
  rw [← hab, ← hbc, ← Nat.xor_assoc, Nat.xor_assoc a b b, Nat.xor_self, Nat.xor_zero]

private theorem opuestas {a b c d i j k l : Nat} (hac : a ≠ c) (hbd : b ≠ d)
    (hab : a ^^^ b = 2^i) (had : a ^^^ d = 2^j)
    (hbc : b ^^^ c = 2^k) (hdc : d ^^^ c = 2^l) : k = j := by
  have hij : i ≠ j := by
    intro e
    exact hbd (by rw [paso hab, paso had, e])
  have hlj : l ≠ j := by
    intro e
    apply hac
    rw [paso hdc, paso had, e, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
  have h := congrArg (fun x : Nat => x.testBit j) ((dosPasos hab hbc).symm.trans (dosPasos had hdc))
  simpa [Nat.testBit_two_pow, hij, hlj] using h

private theorem Une.sim {u v : Nat} (e : Une E u v) : Une E v u := Or.symm e

private theorem direccion {u v : Nat} (g : DelCubo E) (e : Une E u v) :
    ∃ i < 9, u ^^^ v = 2^i := by
  rcases e with huv | hvu
  · exact (g _ _ huv).2.2
  · rw [Nat.xor_comm]
    exact (g _ _ hvu).2.2

private theorem parOrdenado {u v : Nat} (g : DelCubo E) (e : Une E u v) (hle : u ≤ v) :
    (u, v) ∈ E := by
  rcases e with huv | hvu
  · exact huv
  · exact False.elim ((Nat.not_lt_of_ge hle) (g v u hvu).1)

private theorem subir {u v i : Nat} (hu : u < 512) (hi : i < 9)
    (lt : u < v) (e : u ^^^ v = 2^i) : u.testBit i = false ∧ v = u + 2^i := by
  have r := paso e
  rw [cambioBit _ _ hu hi] at r
  cases bit : u.testBit i <;> simp [bit] at r
  · exact ⟨rfl, r⟩
  · omega

private theorem desdeMinimo {a b c d : Nat} (g : DelCubo E)
    (h : sinCuadrados ((List.range 9).map (mascaraDe E)) = true)
    (ab : Une E a b) (bc : Une E b c) (cd : Une E c d) (da : Une E d a)
    (hac : a ≠ c) (hbd : b ≠ d) (hab : a ≤ b) (had : a ≤ d) : False := by
  obtain ⟨i, hi, ei⟩ := direccion g ab
  obtain ⟨j, hj, ej⟩ := direccion g da.sim
  obtain ⟨k, _, ek⟩ := direccion g bc
  obtain ⟨l, _, el⟩ := direccion g cd.sim
  have ab' := parOrdenado g ab hab
  have ad' := parOrdenado g da.sim had
  obtain ⟨ltb, hb, _⟩ := g _ _ ab'
  have ltd := (g _ _ ad').1
  have ha : a < 512 := by omega
  have fij : i ≠ j := by
    intro he
    exact hbd (by rw [paso ei, paso ej, he])
  obtain ⟨bi, xb⟩ := subir ha hi ltb ei
  obtain ⟨bj, xd⟩ := subir ha hj ltd ej
  have xc : c = b + 2^j := by
    have hbj : b.testBit j = false := by rw [paso ei]; simp [fij, bj]
    rw [paso ek, opuestas hac hbd ei ej ek el, cambioBit _ _ hb hj, hbj, ite_eq_right (by decide)]
  have xc' : c = d + 2^i := by omega
  have bc' := parOrdenado g bc (by omega)
  have dc' := parOrdenado g cd.sim (by omega)
  rw [xc, xb] at bc'
  rw [xc', xd] at dc'
  rw [xb] at ab'
  rw [xd] at ad'
  rcases Nat.lt_or_gt_of_ne fij with hlt | hgt
  · exact cuadradosExactos.mp h j hj i hlt a ha bi bj ab' ad' dc' bc'
  · exact cuadradosExactos.mp h i hi j hgt a ha bj bi ad' ab' bc' dc'

/-- Todo ciclo simple de longitud cuatro de Q9 pasa por uno de los cuadrados revisados. -/
theorem sinCiclos (g : DelCubo E)
    (h : sinCuadrados ((List.range 9).map (mascaraDe E)) = true) : SinC4 E := by
  intro a b c d ab bc cd da hac hbd
  have casos : (a ≤ b ∧ a ≤ d) ∨ (b ≤ c ∧ b ≤ a) ∨ (c ≤ d ∧ c ≤ b) ∨ (d ≤ a ∧ d ≤ c) := by
    omega
  rcases casos with ⟨x, y⟩ | ⟨x, y⟩ | ⟨x, y⟩ | ⟨x, y⟩
  · exact desdeMinimo g h ab bc cd da hac hbd x y
  · exact desdeMinimo g h bc cd da ab hbd hac.symm x y
  · exact desdeMinimo g h cd da ab bc hac.symm hbd.symm x y
  · exact desdeMinimo g h da ab bc cd hbd.symm hac x y

theorem certificar {n : Nat} (tam : n ≤ E.length)
    (forma : bienFormada E = true) (ordenada : creciente E = true)
    (libre : sinCuadrados ((List.range 9).map (mascaraDe E)) = true) : EsSolucion n E :=
  ⟨tam, sinRepetir ordenada, aristasDelCubo forma, sinCiclos (aristasDelCubo forma) libre⟩

/-- Una vez ordenada la lista, la comprobación es necesaria y suficiente. -/
theorem caracterizacion {n : Nat} (ordenada : creciente E = true) :
    EsSolucion n E ↔ n ≤ E.length ∧ bienFormada E = true ∧
      sinCuadrados ((List.range 9).map (mascaraDe E)) = true := by
  constructor
  · intro s
    refine ⟨s.cantidad, List.all_eq_true.mpr ?_, cuadradosExactos.mpr ?_⟩
    · rintro ⟨u, v⟩ e
      obtain ⟨hu, hv, i, _, hi⟩ := s.cubo u v e
      have pot := Nat.ne_zero_and_sub_one_eq_zero_iff_isPowerOfTwo.mpr
        (show (u ^^^ v).isPowerOfTwo from ⟨i, hi⟩)
      simpa [unBit, hu, hv] using pot
    · intro j _ i hij u _ _ _ ab ad dc bc
      rw [Nat.add_right_comm] at dc
      have hi := Nat.two_pow_pos i
      have hij' : 2^i < 2^j := Nat.pow_lt_pow_right (by decide) hij
      exact s.libre u (u + 2^i) (u + 2^i + 2^j) (u + 2^j)
        (.inl ab) (.inl bc) (.inr dc) (.inr ad) (by omega) (by omega)
  · rintro ⟨tam, forma, libre⟩
    exact certificar tam forma ordenada libre

private def antesOIgual (e f : Nat × Nat) : Bool :=
  decide (e.1 < f.1 ∨ (e.1 = f.1 ∧ e.2 ≤ f.2))

private theorem ordenEstricto (l : List (Nat × Nat)) (h : l.Pairwise Antes) :
    creciente l = true := by
  match l with
  | [] | [_] => rfl
  | a :: b :: t =>
    obtain ⟨hab, resto⟩ := List.pairwise_cons.mp h
    have paso := hab b (by simp)
    simpa [Antes, creciente, ordenEstricto (b :: t) resto] using paso

private theorem ordenar (h : E.Nodup) : creciente (E.mergeSort antesOIgual) = true := by
  have pares := List.pairwise_mergeSort (le := antesOIgual)
    (by intro a b c; simp [antesOIgual]; omega)
    (by intro a b; simp [antesOIgual]; omega) E
  have distintos : (E.mergeSort antesOIgual).Pairwise (· ≠ ·) :=
    (List.mergeSort_perm E antesOIgual).symm.nodup h
  apply ordenEstricto
  apply (pares.and distintos).imp
  rintro ⟨a, b⟩ ⟨c, d⟩ p
  simp [antesOIgual] at p
  simp [Antes]
  omega

/-- De cualquier solución se puede extraer una lista creciente del tamaño exacto. -/
theorem extraer {n : Nat} (h : EsSolucion n E) :
    ∃ L, L.length = n ∧ creciente L = true ∧ EsSolucion n L := by
  let L := (E.take n).mergeSort antesOIgual
  have largo : L.length = n := by
    simp only [L, List.length_mergeSort, List.length_take_of_le h.cantidad]
  have ord : creciente L = true := ordenar (h.distintas.sublist (List.take_sublist n E))
  have sub : ∀ {e}, e ∈ L → e ∈ E :=
    fun m => List.mem_of_mem_take ((List.mergeSort_perm (E.take n) antesOIgual).mem_iff.mp m)
  have incl : ∀ {u v}, Une L u v → Une E u v := fun h => h.imp sub sub
  refine ⟨L, largo, ord, Nat.le_of_eq largo.symm, sinRepetir ord, ?_, ?_⟩
  · exact fun u v uv => h.cubo u v (sub uv)
  · exact fun a b c d ab bc cd da =>
      h.libre a b c d (incl ab) (incl bc) (incl cd) (incl da)

/-- La búsqueda de un certificado exacto no pierde ninguna solución de la ruta A. -/
theorem rutaA_iff : RutaA ↔ ∃ L : List (Nat × Nat),
    L.length = 1533 ∧ creciente L = true ∧ bienFormada L = true ∧
      sinCuadrados ((List.range 9).map (mascaraDe L)) = true := by
  constructor
  · rintro ⟨E, h⟩
    obtain ⟨L, largo, ord, sol⟩ := extraer h
    exact ⟨L, largo, ord, ((caracterizacion ord).mp sol).2⟩
  · rintro ⟨L, largo, ord, forma, libre⟩
    exact ⟨L, certificar (Nat.le_of_eq largo.symm) forma ord libre⟩

#print axioms aristasDelCubo
#print axioms sinRepetir
#print axioms mascaraExacta
#print axioms cuadradosExactos
#print axioms sinCiclos
#print axioms certificar
#print axioms caracterizacion
#print axioms extraer
#print axioms rutaA_iff

end Hipercubo
