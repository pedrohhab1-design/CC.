import Std

namespace TGS_SAT

abbrev Var := Nat
abbrev Assignment := Var → Bool

inductive SAT_formula where
| var : Var → SAT_formula
| neg : SAT_formula → SAT_formula
| and : SAT_formula → SAT_formula → SAT_formula
| or : SAT_formula → SAT_formula → SAT_formula
deriving Repr, DecidableEq

def eval_formula : SAT_formula → Assignment → Bool
| SAT_formula.var v, σ => σ v
| SAT_formula.neg φ, σ => !(eval_formula φ σ)
| SAT_formula.and φ ψ, σ => (eval_formula φ σ) && (eval_formula ψ σ)
| SAT_formula.or φ ψ, σ => (eval_formula φ σ) || (eval_formula ψ σ)

structure Clause where
  formula : SAT_formula

def eval_clause (c : Clause) (σ : Assignment) :=
  eval_formula c.formula σ

/- Complementação -/

theorem complement_law_or
  (φ : SAT_formula) (σ : Assignment) :
  eval_formula (SAT_formula.or φ (SAT_formula.neg φ)) σ = true := by
  cases h : eval_formula φ σ <;> simp [eval_formula, h]

theorem complement_law_and
  (φ : SAT_formula) (σ : Assignment) :
  eval_formula (SAT_formula.and φ (SAT_formula.neg φ)) σ = false := by
  cases h : eval_formula φ σ <;> simp [eval_formula, h]

/- Espaço exponencial -/

def assignmentSpaceSize (n : Nat) : Nat :=
  Nat.pow 2 n

theorem assignment_space_exponential (n : Nat) :
  assignmentSpaceSize n = Nat.pow 2 n := rfl

/- Distinção de atribuições -/

def assignment_distinct (σ τ : Assignment) : Prop :=
  ∃ v, σ v ≠ τ v

theorem distinct_assignments_different_states
  (σ τ : Assignment)
  (h : assignment_distinct σ τ) :
  σ ≠ τ := by
  intro hEq
  cases h with
  | intro v hv =>
    have : σ v = τ v := by simpa [hEq]
    exact hv this

/- SED -/

structure SED where
  elems : List Assignment
  independence :
    ∀ σ τ, σ ∈ elems → τ ∈ elems → σ ≠ τ → assignment_distinct σ τ

def SED_size_bound (n : Nat) : Nat :=
  Nat.pow 2 n

theorem SED_potential_exponential (n : Nat) :
  SED_size_bound n = Nat.pow 2 n := rfl

/- Independência semântica -/

def clause_implies (c₁ c₂ : Clause) : Prop :=
  ∀ σ, eval_clause c₁ σ = true → eval_clause c₂ σ = true

def semantically_independent (c₁ c₂ : Clause) : Prop :=
  ¬ clause_implies c₁ c₂ ∧ ¬ clause_implies c₂ c₁

theorem SED_clauses_not_derivable
  (c₁ c₂ : Clause)
  (h : semantically_independent c₁ c₂) :
  ¬ clause_implies c₁ c₂ :=
h.left

/- Distinção semântica -/

def distinguishes (c₁ c₂ : Clause) : Prop :=
  ∃ σ, eval_clause c₁ σ ≠ eval_clause c₂ σ

theorem independent_clauses_need_distinction
  (c₁ c₂ : Clause)
  (h : distinguishes c₁ c₂) :
  ∃ σ, eval_clause c₁ σ ≠ eval_clause c₂ σ :=
h

/- Lei de complementação consistente -/

theorem complement_requires_consistency
  (φ : SAT_formula) (σ : Assignment) :
  eval_formula (SAT_formula.or φ (SAT_formula.neg φ)) σ = true :=
complement_law_or φ σ

/- Colapso global -/

structure CollapseFunction where
  collapse : SAT_formula → Bool

def preserves_complement (F : CollapseFunction) : Prop :=
  ∀ φ, F.collapse (SAT_formula.or φ (SAT_formula.neg φ)) = true

def structural_integrity (F : CollapseFunction) : Prop :=
  ∀ φ σ, F.collapse φ = eval_formula φ σ

theorem no_global_collapse
  (F : CollapseFunction)
  (h2 : structural_integrity F) :
  False := by

  let φ := SAT_formula.var 0

  let σ₁ : Assignment := fun _ => true
  let σ₂ : Assignment := fun _ => false

  have h₁ := h2 φ σ₁
  have h₂ := h2 φ σ₂

  simp [φ, eval_formula, σ₁, σ₂] at h₁ h₂

  have : true = false := by
    rw [←h₁, ←h₂]

  cases this

end TGS_SAT
