module

public import Erdos160.Siete

@[expose] public section
namespace Erdos160.Prescripcion.Siete.Caso69

def marcas : Patron :=
  [(1, 5), (9, 5), (13, 6), (15, 5), (17, 6),
   (26, 5), (28, 5), (33, 6), (35, 5), (37, 6),
   (38, 6), (53, 6), (55, 5), (57, 6), (60, 6),
   (61, 5), (63, 5), (69, 5)]

def puntos : List Nat := [21, 25, 27, 29, 41, 45, 49]

def filas : List Fila :=
  [(21, 25, 6, 13, 4), (21, 27, 5, 9, 6), (21, 29, 6, 13, 8),
   (21, 41, 5, 1, 20), (21, 45, 6, 21, 12), (21, 49, 5, 21, 14),
   (25, 27, 5, 25, 1), (25, 29, 6, 25, 4), (25, 41, 6, 17, 8),
   (25, 45, 5, 15, 10), (25, 49, 6, 13, 12), (27, 29, 5, 26, 1),
   (27, 41, 5, 27, 14), (27, 45, 5, 9, 18), (27, 49, 6, 27, 11),
   (29, 41, 6, 17, 12), (29, 45, 6, 29, 8), (29, 49, 5, 9, 20),
   (41, 45, 6, 33, 4), (41, 49, 6, 33, 8), (45, 49, 6, 45, 4)]

def nueve : Nat := 605563430105774605161431224752533706851660242178310043762516016545824435120

def borrados : List (Nat × Nat) :=
  [(4, 675224020335101605563143201152544276652660731347714060261536026575110335442),
   (12, 537501306072641675562213440153504476650661721134302042367516436535220715217),
   (16, 242567144025773125766373071051534406552661321104733040264516326575217455610),
   (18, 243531402535627660467751300751524316551662732204031070163526346545612275140),
   (20, 165523122435674645700411600154527236553661772143203044260516016575421315224),
   (29, 600514007335671635263341202414570056757663422153410024063516176535027335274),
   (31, 611520301215604625767453372451012006554660771242530023362516126575437135344),
   (36, 137500742125630605762171341350534260551662427071314213364506016575202405441),
   (38, 441507273345771655066412132450533126604662710154330233167576016525407425014),
   (40, 1534147705103635667241722053516146050361422372240034161556376575130415712),
   (41, 330517311245620645467030633453512176552671721047400323461536106575014275122),
   (56, 314511724505432605066732271351570046453664341120727063211506426545237145110),
   (58, 103572214225176625564060713453517236450661431327300262067056746545013755341),
   (60, 602562421105422645060351173354500726554663723121004212767530146525334145130),
   (63, 143561013235427675562070120453511436654663727027002341164506704535611235223),
   (64, 711571420575334635066424003751522106657663541103204012767556346115227335220),
   (66, 324547176115402615460730703354512176652661721234730043360546026511474175037),
   (72, 14512447225736625761060310354512746550662743042301174661506206575337223173)]

def mover (l : Nat) (p : Patron) := p.map (fun t => (l+t.1,t.2))

private theorem cortar {p q : Patron} {m n k u : Nat} (h : Admite n k p)
    (s : Nat) (hm : s+m ≤ n) (hu : k ≤ u) (hq : ∀ t ∈ q, (s+t.1,t.2) ∈ p) : Admite m u q := by
  obtain ⟨c,⟨col,fil⟩,f⟩ := h
  refine ⟨fun i => c (s+i),⟨?_,?_⟩, fun t ht => f _ (hq t ht)⟩
  · intro j hj hj'
    exact Nat.lt_of_lt_of_le (col (s+j) (by omega) (by omega)) hu
  · intro i d hi hd hfin
    simpa only [Nat.add_assoc] using fil (s+i) d (by omega) hd (by omega)

private theorem encajar {p : Patron} {k u : Nat} (h : Admite 75 k (mover 3 p))
    (l r : Nat) (hl : l ≤ 3) (hr : r ≤ 3) (hu : k ≤ u) :
    Admite (l+69+r) u (mover l p) := by
  apply cortar h (3-l) (by omega) hu
  intro t ht
  obtain ⟨⟨i,z⟩,hi,rfl⟩ := List.mem_map.mp ht
  exact List.mem_map.mpr ⟨(i,z),hi,by simp; omega⟩

theorem margenes {l r k : Nat} (h : Admite (l+69+r) k (mover l marcas)) :
    l ≤ 3 ∧ r ≤ 3 := by
  obtain ⟨c,⟨_,fil⟩,f⟩ := h
  have seis (i : Nat) (hi : (i,6) ∈ marcas) : c (l+i) = 6 :=
    f _ (List.mem_map.mpr ⟨(i,6),hi,rfl⟩)
  constructor
  · apply Nat.le_of_not_gt
    intro grande
    have h := fil (l-3) 20 (by omega) (by decide) (by omega)
    rw [show l-3+20=l+17 by omega, show l-3+2*20=l+37 by omega, show l-3+3*20=l+57 by omega] at h
    exact Nat.not_lt.mpr h (dos _ _ _ _ (c (l-3)) 6 (Or.inl rfl)
      (Or.inr (seis 17 (by decide))) (Or.inr (seis 37 (by decide))) (Or.inr (seis 57 (by decide))))
  · apply Nat.le_of_not_gt
    intro grande
    have h := fil (l+13) 20 (by omega) (by decide) (by omega)
    rw [show l+13+20=l+33 by omega, show l+13+2*20=l+53 by omega, show l+13+3*20=l+73 by omega] at h
    exact Nat.not_lt.mpr h (dos _ _ _ _ 6 (c (l+73)) (Or.inl (seis 13 (by decide)))
      (Or.inl (seis 33 (by decide))) (Or.inl (seis 53 (by decide))) (Or.inr rfl))

set_option maxHeartbeats 6000000

theorem cantidad :
    (marcas.map Prod.fst).Nodup ∧ marcas.length = 18 ∧ Datos 69 marcas ∧
    (∀ i ∈ puntos, i ∉ marcas.map Prod.fst) ∧ filas.length = 21 := by
  unfold Datos
  decide +kernel

theorem fuerza : ¬Admite 69 8 marcas :=
  excluye (u:=puntos) (fs:=filas) (by decide +kernel)

theorem suficiente : Admite 75 9 (mover 3 marcas) := aplicar (w:=nueve) (by decide +kernel)

theorem exacto (l r k : Nat) : Admite (l+69+r) k (mover l marcas) ↔ l ≤ 3 ∧ r ≤ 3 ∧ 9 ≤ k := by
  constructor
  · intro h
    refine ⟨(margenes h).1,(margenes h).2,Nat.le_of_not_gt fun t => ?_⟩
    exact fuerza (cortar h l (by omega) (by omega)
      (fun a ha => List.mem_map.mpr ⟨a,ha,rfl⟩))
  · rintro ⟨hl,hr,hk⟩
    exact encajar suficiente l r hl hr hk

theorem cubre : Cubiertos 75 8 (mover 3 marcas) borrados := by decide +kernel

theorem propio {q : Patron} (sub : ∀ t ∈ q, t ∈ marcas)
    (falta : ∃ t ∈ marcas, ∀ u ∈ q, u.1 ≠ t.1) (l r : Nat) (hl : l ≤ 3) (hr : r ≤ 3) :
    Admite (l+69+r) 8 (mover l q) := by
  apply encajar _ l r hl hr (Nat.le_refl _)
  apply subpatron cubre
  · intro t ht
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp ht
    exact List.mem_map.mpr ⟨a,sub _ ha,rfl⟩
  · obtain ⟨t,ht,ht'⟩ := falta
    refine ⟨(3+t.1,t.2), List.mem_map.mpr ⟨t,ht,rfl⟩, ?_⟩
    intro u hu eq
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hu
    exact ht' a ha (Nat.add_left_cancel eq)

#print axioms cantidad
#print axioms fuerza
#print axioms margenes
#print axioms exacto
#print axioms propio

end Erdos160.Prescripcion.Siete.Caso69
