/-
Minimal formalization showing equivalence between SAT formulas
and SATSystem representations.

This file compiles in Lean 4.
-/
import Std

namespace SATSystemProof

/-- Boolean assignment for variables -/
abbrev Assignment := Nat → Bool

/-- Boolean formulas for SAT -/
inductive SAT_formula where
  | var : Nat → SAT_formula
  | neg : SAT_formula → SAT_formula
  | and : SAT_formula → SAT_formula → SAT_formula
  | or : SAT_formula → SAT_formula → SAT_formula
deriving Repr, DecidableEq

/-- Evaluate a SAT formula under an assignment -/
def eval_formula : SAT_formula → Assignment → Bool
  | SAT_formula.var x, a => a x
  | SAT_formula.neg φ, a => !(eval_formula φ a)
  | SAT_formula.and φ ψ, a => (eval_formula φ a) && (eval_formula ψ a)
  | SAT_formula.or φ ψ, a => (eval_formula φ a) || (eval_formula ψ a)

/-- A formula is satisfiable if some assignment makes it true -/
def satisfiable (φ : SAT_formula) : Prop :=
  ∃ a : Assignment, eval_formula φ a = true

/-- System representation: root formula plus dependency map -/
structure SATSystem where
  root : SAT_formula
  deps : SAT_formula → List SAT_formula

/-- Evaluate a node in the system -/
def eval_in_system (S : SATSystem) (a : Assignment) (f : SAT_formula) : Bool :=
  eval_formula f a

/-- System derives truth if root evaluates to true -/
def system_derives_V (S : SATSystem) : Prop :=
  ∃ a : Assignment, eval_in_system S a S.root = true

/-- System represents a formula if its root is that formula -/
def represents (φ : SAT_formula) (S : SATSystem) : Prop :=
  S.root = φ

/-- Closed system: dependencies remain in domain (trivial here) -/
def closed_system (S : SATSystem) : Prop :=
  ∀ c, ∀ d ∈ S.deps c, True

/-- Evaluation in system matches evaluation of formula -/
theorem eval_preserves_formula :
  ∀ (φ : SAT_formula) (S : SATSystem) (h : represents φ S) (a : Assignment),
    eval_in_system S a S.root = eval_formula φ a :=
by
  intro φ S h a
  unfold represents at h
  subst h
  unfold eval_in_system
  rfl

/-- Semantic preservation between formula and system -/
theorem semantic_preservation :
  ∀ φ S, represents φ S → (satisfiable φ ↔ system_derives_V S) :=
by
  intro φ S hrep
  constructor
  · intro hsat
    rcases hsat with ⟨a, ha⟩
    exists a
    have := eval_preserves_formula φ S hrep a
    simp [system_derives_V] at *
    simpa [this] using ha
  · intro hsys
    rcases hsys with ⟨a, ha⟩
    exists a
    have := eval_preserves_formula φ S hrep a
    simp [system_derives_V] at *
    simpa [this] using ha

/-- Every formula has a closed system representation -/
theorem representation_closed :
  ∀ φ : SAT_formula, ∃ S : SATSystem, represents φ S ∧ closed_system S :=
by
  intro φ
  refine ⟨{ root := φ, deps := fun _ => [] }, ?rep, ?closed⟩
  · unfold represents
    rfl
  · intro c d h
    cases h

/-- Every formula has a system representation -/
theorem SAT_has_system_representation :
  ∀ φ : SAT_formula, ∃ S : SATSystem, represents φ S :=
by
  intro φ
  rcases representation_closed φ with ⟨S, hrep, _⟩
  exact ⟨S, hrep⟩

/-- Final theorem: SAT formulas and SAT systems are equivalent -/
theorem SAT_equiv_SATSystem :
  ∀ φ : SAT_formula,
    ∃ S : SATSystem,
      represents φ S ∧
      (satisfiable φ ↔ system_derives_V S) :=
by
  intro φ
  rcases representation_closed φ with ⟨S, hrep, hclosed⟩
  refine ⟨S, hrep, ?sem⟩
  exact semantic_preservation φ S hrep

end SATSystemProof
