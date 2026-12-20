module

public import Erdos160.Testigos

@[expose] public section
namespace Erdos160.Prescripcion.Siete

/-- Extremos libres de la pareja, color común de los otros dos puntos, comienzo y paso. -/
abbrev Fila := Nat × Nat × Nat × Nat × Nat

abbrev Cubre (n : Nat) (p : Patron) (f : Fila) : Prop :=
  let (i,j,z,a,d) := f
  let r := [a,a+d,a+2*d,a+3*d]
  1 ≤ a ∧ 1 ≤ d ∧ a+3*d ≤ n ∧ i ∈ r ∧ j ∈ r ∧
    ∀ x ∈ r, x = i ∨ x = j ∨ (x,z) ∈ p

abbrev Certificado (n : Nat) (p : Patron) (u : List Nat) (fs : List Fila) : Prop :=
  u.length = 7 ∧ u.Nodup ∧ (∀ i ∈ u, 1 ≤ i ∧ i ≤ n) ∧ (∀ f ∈ fs, Cubre n p f) ∧
  (∀ i ∈ u, ∀ j ∈ u, i ≠ j → ∃ f ∈ fs, (f.1=i ∧ f.2.1=j) ∨ (f.1=j ∧ f.2.1=i)) ∧
  (∀ i ∈ u, ∀ z ∈ [5,6], ∃ f ∈ fs, (f.1=i ∨ f.2.1=i) ∧ f.2.2.1=z)

theorem impone {n k : Nat} {p : Patron} {c : Nat → Nat} (ok : Cumple n k p c)
    {f : Fila} (hf : Cubre n p f) :
    c f.1 ≠ c f.2.1 ∧ c f.1 ≠ f.2.2.1 ∧ c f.2.1 ≠ f.2.2.1 := by
  obtain ⟨i,j,z,a,d⟩ := f
  obtain ⟨ha,hd,hn,_,_,cub⟩ := hf
  have contra (y : Nat) (hi : c i = y ∨ c i = z) (hj : c j = y ∨ c j = z) : False := by
    have dosColores (x : Nat) (hx : x ∈ [a,a+d,a+2*d,a+3*d]) : c x = y ∨ c x = z := by
      rcases cub x hx with rfl | rfl | m
      · exact hi
      · exact hj
      · exact Or.inr (ok.2 (x,z) m)
    exact Nat.not_lt.mpr (ok.1.2 a d ha hd hn) (dos _ _ _ _ y z
      (dosColores a (by simp)) (dosColores (a+d) (by simp))
      (dosColores (a+2*d) (by simp)) (dosColores (a+3*d) (by simp)))
  exact ⟨fun h => contra (c j) (Or.inl h) (Or.inl rfl),
    fun h => contra (c j) (Or.inr h) (Or.inl rfl),
    fun h => contra (c i) (Or.inl rfl) (Or.inr h)⟩

theorem excluye {n : Nat} {p : Patron} {u : List Nat} {fs : List Fila}
    (h : Certificado n p u fs) : ¬Admite n 8 p := by
  obtain ⟨l,nd,hs,hf,pares,colores⟩ := h
  rintro ⟨c,ok⟩
  have dis : (u.map c).Nodup := by
    rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
    apply (List.nodup_iff_pairwise_ne.mp nd).imp_of_mem
    intro i j hi hj ne
    obtain ⟨f,hm,par⟩ := pares i hi j hj ne
    have d := (impone ok (hf f hm)).1
    rcases par with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact d
    · exact d.symm
  have evita (z : Nat) (hz : z ∈ [5,6]) : z ∉ u.map c := by
    intro he
    obtain ⟨i,hi,eq⟩ := List.mem_map.mp he
    obtain ⟨f,hm,hij,hz'⟩ := colores i hi z hz
    have d := (impone ok (hf f hm)).2
    rcases hij with rfl | rfl
    · exact d.1 (eq.trans hz'.symm)
    · exact d.2 (eq.trans hz'.symm)
  have nueve : (5::6::u.map c).Nodup := by
    simp [evita 5 (by simp), evita 6 (by simp), dis]
  have sub : 5::6::u.map c ⊆ List.range 8 := by
    intro z hz
    rcases List.mem_cons.mp hz with rfl|hz
    · decide
    rcases List.mem_cons.mp hz with rfl|hz
    · decide
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hz
    exact List.mem_range.mpr (ok.1.1 i (hs i hi).1 (hs i hi).2)
  have mal := nueve.length_le_of_subset sub
  simp [l] at mal

set_option maxHeartbeats 6000000

namespace Caso63

def marcas : Patron :=
  [(1, 6), (3, 5), (5, 6), (9, 5), (10, 5),
   (14, 6), (15, 6), (18, 6), (19, 6), (25, 5),
   (30, 5), (32, 5), (37, 5), (38, 5), (41, 6),
   (42, 6), (45, 5), (51, 6), (53, 6), (56, 5),
   (62, 6), (63, 6)]

def puntos : List Nat := [17, 21, 24, 29, 31, 33, 43]

def filas : List Fila :=
  [(17, 21, 6, 15, 2), (17, 24, 5, 3, 7), (17, 29, 6, 5, 12),
   (17, 31, 5, 3, 14), (17, 33, 5, 9, 8), (17, 43, 5, 17, 13),
   (21, 24, 6, 15, 3), (21, 29, 5, 21, 8), (21, 31, 6, 21, 10),
   (21, 33, 5, 9, 12), (21, 43, 5, 10, 11), (24, 29, 6, 14, 5),
   (24, 31, 5, 24, 7), (24, 33, 6, 15, 9), (24, 43, 6, 5, 19),
   (29, 31, 5, 29, 1), (29, 33, 5, 25, 4), (29, 43, 6, 1, 14),
   (31, 33, 5, 30, 1), (31, 43, 5, 25, 6), (33, 43, 6, 33, 10)]

def nueve : Nat := 6751638055313662766088145224051530315571662450224862630543783667101807215841520

def borrados : List (Nat × Nat) :=
  [(1, 2052634355717660366173245477150520245514661357300267621533473662414001723001266),
   (3, 6437640355724663166040175337051532215501662457422163613504707663274277104420561),
   (5, 6750341355024663766141225371150537205510662457412263644533727661064074123201501),
   (9, 6455621105327661366070245347051530215531662457472260634534123660123277010314767),
   (10, 6753612752120667466030445130051522145574663253301160677527214663204305075342401),
   (14, 6055602455734262766143315213150520075527663454330763601522717661041072145437534),
   (15, 6053623055430677466147375240152504235570661051312264624537710661437300473723512),
   (18, 6052642755304661716742045337051532215501662457407260634534113660161203270477522),
   (19, 6756641255137660462344715701150520275534663151432264677500373667041216415022407),
   (25, 6453637055123667466037322142051504475502661753213160644503747665367130275310221),
   (30, 6054600755313664266142435772030511475513662352247461601570723661370205245034423),
   (32, 6754647055431667466124235772150304305530662152423361677507034661040512771423213),
   (37, 6253620755417660466171235437150511242540662757344061633513025664024277401200367),
   (38, 6350622455737661466071325044152507325302663153170264674513231665212074431042707),
   (41, 6054624755301667266313445203251501045574763754310167622530423662472170131044531),
   (42, 6251620355231660766417335047052532215531674754103160624522747663271103045311507),
   (45, 6351614055371664766202745047053513345501662117223467600535134660427470225313272),
   (51, 6151634055373660466212475372051537345514662054220430637501714667402712725340561),
   (53, 6054641355713662766144035213150527205540662357312764403531107660140472033271566),
   (56, 6252630455717660366171345244150523275510663453304761621727002663714511024543265),
   (62, 6052644255731660466171335423150520075514663253310362677522404567003114314020461),
   (63, 6251623055140663466077435234051527215571662353442167627540104604161732214734307)]

theorem cantidad :
    (marcas.map Prod.fst).Nodup ∧ marcas.length = 22 ∧ Datos 63 marcas ∧
    (∀ i ∈ puntos, i ∉ marcas.map Prod.fst) ∧ filas.length = 21 := by
  unfold Datos
  decide +kernel

theorem fuerza : ¬Admite 63 8 marcas :=
  excluye (u:=puntos) (fs:=filas) (by decide +kernel)

theorem suficiente : Admite 79 9 marcas := aplicar (w:=nueve) (by decide +kernel)

theorem exacto (n k : Nat) (ha : 63 ≤ n) (hb : n ≤ 79) : Admite n k marcas ↔ 9 ≤ k :=
  minimo fuerza suficiente n k ha hb

theorem cubre : Cubiertos 79 8 marcas borrados := by decide +kernel

theorem propio {q : Patron} (sub : ∀ t ∈ q, t ∈ marcas)
    (falta : ∃ t ∈ marcas, ∀ u ∈ q, u.1 ≠ t.1) (n : Nat) (hn : n ≤ 79) :
    Admite n 8 q :=
  reducir (subpatron cubre sub falta) hn (by decide) (fun _ t => t)

#print axioms cantidad
#print axioms fuerza
#print axioms exacto
#print axioms propio

end Caso63

namespace Caso71

def marcas : Patron :=
  [(1, 6), (3, 5), (8, 5), (11, 6), (16, 5),
   (17, 5), (22, 5), (25, 6), (26, 6), (29, 6),
   (30, 6), (33, 5), (38, 5), (39, 5), (47, 5),
   (58, 5), (62, 6), (66, 5), (67, 6), (71, 5)]

def puntos : List Nat := [23, 24, 27, 28, 31, 32, 45]

def filas : List Fila :=
  [(23, 24, 6, 23, 1), (23, 27, 6, 23, 2), (23, 28, 5, 23, 5),
   (23, 31, 5, 23, 8), (23, 32, 6, 23, 3), (23, 45, 6, 1, 22),
   (24, 27, 6, 24, 1), (24, 28, 6, 24, 2), (24, 31, 5, 17, 7),
   (24, 32, 5, 8, 8), (24, 45, 5, 3, 21), (27, 28, 6, 25, 1),
   (27, 31, 6, 25, 2), (27, 32, 5, 17, 5), (27, 45, 5, 27, 6),
   (28, 31, 6, 28, 1), (28, 32, 6, 26, 2), (28, 45, 6, 11, 17),
   (31, 32, 6, 29, 1), (31, 45, 5, 3, 14), (32, 45, 5, 32, 13)]

def nueve : Nat := 6857371531682235514005486610663254120553142471532300216845080686756747503118221

def borrados : List (Nat × Nat) :=
  [(1, 450262514662325531775476610663251024551343747527102230015246634156377504714100),
   (3, 6123423537670105517205476610663254423557262330514310241175074662056741537002746),
   (8, 6750027231637475541135436610662353042554274071523317271405443665056771517602321),
   (11, 6654661521200475543325276610664351047553031702524140723035612625756014552437271),
   (16, 6052234530607742517135346610662450024551762473531700270345121665256241517374372),
   (17, 6557221531664345031025246610663151347554327730522102404115674673756402500313226),
   (22, 6353721524660705521403376610662152334550774045510122737445210616256304507017331),
   (25, 6453734571671405530225442610661257046550773031522147243305364614756702550323122),
   (26, 6450221523661705570345416310662052724551701033544703346475227616256113500364120),
   (29, 6250373542677105514245136610360451332554727022560414733075123661456701522747004),
   (30, 6251243543677015523075246601641153402557472330504417126125337605756230552004361),
   (33, 6350271541667375531245046610663221073552312014577401134425327675156140502623400),
   (38, 6157730504667175543245136601663252312050341744513224736005171676456023552474003),
   (39, 6452372574640305532125436610664257074531377211523350244725744607056013517463221),
   (47, 6054736521624745530725376610663252017551773041042234407375112665456103531427003),
   (58, 6157216542632435510705376610662452124550732441530773247041321665356207514730024),
   (62, 6753421541670745513005476610663254127554172301537430776265204116456432500231344),
   (66, 6752721501673475514005476610663253132554142270544707316335227615066100542567344),
   (67, 6352270571662135543045476610663251170557202447533102236325010616757424504733406),
   (71, 6050211532642735510705476610662352124553432031547704101735521623256003200677343)]

theorem cantidad :
    (marcas.map Prod.fst).Nodup ∧ marcas.length = 20 ∧ Datos 71 marcas ∧
    (∀ i ∈ puntos, i ∉ marcas.map Prod.fst) ∧ filas.length = 21 := by
  unfold Datos
  decide +kernel

theorem fuerza : ¬Admite 71 8 marcas :=
  excluye (u:=puntos) (fs:=filas) (by decide +kernel)

theorem suficiente : Admite 79 9 marcas := aplicar (w:=nueve) (by decide +kernel)

theorem exacto (n k : Nat) (ha : 71 ≤ n) (hb : n ≤ 79) : Admite n k marcas ↔ 9 ≤ k :=
  minimo fuerza suficiente n k ha hb

theorem cubre : Cubiertos 79 8 marcas borrados := by decide +kernel

theorem propio {q : Patron} (sub : ∀ t ∈ q, t ∈ marcas)
    (falta : ∃ t ∈ marcas, ∀ u ∈ q, u.1 ≠ t.1) (n : Nat) (hn : n ≤ 79) :
    Admite n 8 q :=
  reducir (subpatron cubre sub falta) hn (by decide) (fun _ t => t)

#print axioms cantidad
#print axioms fuerza
#print axioms exacto
#print axioms propio

end Caso71

end Erdos160.Prescripcion.Siete
