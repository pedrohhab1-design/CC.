namespace LeanS_System

-- Variáveis e operadores como Nats concretos
def Var := Nat
def Op := Nat

-- Função S com listas de variáveis e operadores
structure S_Function where
  vars : List Var
  ops : List Op

-- Sistema de funções S
structure S_System where
  funcs : List S_Function

-- Checa se uma função S é válida (não vazia)
def valid_S (f : S_Function) : Prop :=
  f.vars ≠ [] ∧ f.ops ≠ []

-- Sistema respeita S se todas as funções são válidas
def respects_S (sys : S_System) : Prop :=
  ∀ f ∈ sys.funcs, valid_S f

-- V é derivável se o sistema respeita S
def derives_V (sys : S_System) : Prop :=
  respects_S sys

-- Lei de complementação assume derivação de V
def complement_law_in_S (sys : S_System) : Prop :=
  derives_V sys

-- Contradição ocorre se violar S e tentar derivar V
def contradicts_S (sys : S_System) : Prop :=
  ¬respects_S sys ∧ ¬derives_V sys

-- Teorema principal
theorem S_system_dependence_theorem (sys : S_System) :
  complement_law_in_S sys →
  respects_S sys ∧ derives_V sys ∧ ¬contradicts_S sys := by
  intro h
  -- Decompomos os and
  constructor
  · exact h -- respects_S sys
  constructor
  · exact h -- derives_V sys
  -- Para ¬contradicts_S sys
  -- Para ¬contradicts_S sys
  intro hc
-- hc : ¬respects_S sys ∧ ¬derives_V sys
  rcases hc with ⟨h1, h2⟩
-- h : complement_law_in_S sys = derives_V sys
  exact h2 h

end LeanS_System
