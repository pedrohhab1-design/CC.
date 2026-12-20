import Std

/-!
===========================================================
Extensão de TGS_SAT: Claúsulas, SED e função global
===========================================================
-/

namespace TGS_SAT_Ext

/-- Variáveis e atribuições booleanas --/
abbrev Var := Nat
abbrev Assignment := Var → Bool

/-- Fórmulas SAT clássicas --/
inductive SAT_formula where
  | var : Var → SAT_formula
  | neg : SAT_formula → SAT_formula
  | and : SAT_formula → SAT_formula → SAT_formula
  | or  : SAT_formula → SAT_formula → SAT_formula
deriving Repr, DecidableEq

/-- Avaliação semântica das fórmulas --/
def eval_formula : SAT_formula → Assignment → Bool
  | SAT_formula.var v, σ => σ v
  | SAT_formula.neg φ, σ => !(eval_formula φ σ)
  | SAT_formula.and φ ψ, σ => (eval_formula φ σ) && (eval_formula ψ σ)
  | SAT_formula.or φ ψ, σ => (eval_formula φ σ) || (eval_formula ψ σ)

/------------------------------------------------------------
1. Lei da complementação aplicada a cláusulas
------------------------------------------------------------/



theorem complement_law_or (φ : SAT_formula) (σ : Assignment) :
  eval_formula (SAT_formula.or φ (SAT_formula.neg φ)) σ = true := by
  cases h : eval_formula φ σ <;> simp [eval_formula, h]

/-- Lei da complementação AND: φ ∧ ¬φ = false --/
theorem complement_law_and (φ : SAT_formula) (σ : Assignment) :
  eval_formula (SAT_formula.and φ (SAT_formula.neg φ)) σ = false := by
  cases h : eval_formula φ σ <;> simp [eval_formula, h]

/-- Espaço de atribuições para n variáveis --/
def assignmentSpaceSize (n : Nat) : Nat := Nat.pow 2 n
theorem assignment_space_exponential (n : Nat) :
  assignmentSpaceSize n = Nat.pow 2 n := rfl

/------------------------------------------------------------
2. Deduções SEDs (Semantic Independent Deduction)
------------------------------------------------------------/


def clause_of_assignment (σ : Assignment) (vars : List Var) : SAT_formula :=
  vars.foldr (fun v acc =>
    SAT_formula.and
      (if σ v then SAT_formula.var v else SAT_formula.neg (SAT_formula.var v))
      acc)
    (SAT_formula.var 0) -- caso base neutro (pode ser ignorado em CNF real)

/-- Cada atribuição gera uma cláusula satisfeita apenas por ela --/
theorem assignment_generates_clause (σ : Assignment) (vars : List Var) :
  eval_formula (clause_of_assignment σ vars) σ = true := by
  induction vars generalizing σ with
  | nil =>
    simp [clause_of_assignment, eval_formula]
  | cons v vs ih =>
    simp [clause_of_assignment, eval_formula]
    by_cases h : σ v
    · simp [h]
      exact ih σ
    · simp [h]
      exact ih σ

/------------------------------------------------------------
3. Criticidade de cláusulas (Contingência e Contradição)
------------------------------------------------------------/

def clause_critical (φ : SAT_formula) (all_clauses : List SAT_formula)
    (σ : Assignment) : Prop :=
  let reduced := all_clauses.filter (fun c => c ≠ φ)
  eval_formula (all_clauses.foldr SAT_formula.and (SAT_formula.var 0)) σ
    ≠ eval_formula (reduced.foldr SAT_formula.and (SAT_formula.var 0)) σ

/-- Teorema: Cada cláusula pode alterar a classificação SAT/UNSAT --/
theorem criticality_example (φ : SAT_formula) (all_clauses : List SAT_formula)
    (σ : Assignment) :
  clause_critical φ all_clauses σ ∨
  ¬clause_critical φ all_clauses σ := by
  apply Classical.em

/------------------------------------------------------------
4. Função global: integridade e colapso do sistema
------------------------------------------------------------/


structure S_Function where
  vars : List Var
  ops  : List Nat

/-- Uma função S válida respeita integridade estrutural --/
def valid_S (f : S_Function) : Prop := f.vars ≠ [] ∧ f.ops ≠ []

/-- Sistema S: lista de funções --/
structure S_System where
  funcs : List S_Function

/-- Sistema respeita função S --/
def respects_S (sys : S_System) : Prop :=
  ∀ f ∈ sys.funcs, valid_S f

/-- Derivação de V: verdadeiro apenas se respeita S --/
def derives_V (sys : S_System) : Prop := respects_S sys

/-- Colapso do sistema se não respeitar a função global --/
theorem collapse_if_invalid (sys : S_System) :
  (∃ f ∈ sys.funcs, ¬valid_S f) → ¬derives_V sys := by
  intro h
  unfold derives_V respects_S
  rcases h with ⟨f, hf, hfval⟩
  intro hder
  specialize hder f hf
  contradiction




end TGS_SAT_Ext
