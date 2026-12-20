

from colored import cprint
from pick import pick
import os


def limpar_tela():
	import platform
	if platform.system == "Windows":
		os.system("cls")
	if platform.system == "Linux" or platform.system == "Darwin":
		os.system("clear")
		




########################

class Node:
	def __init__(self, data):
		self.data = data
		self.right = None
		self.left = None
		
class Tree:
	def __init__(self, Type:int):
		self.root = None
		self.type = Type
		
	
	def type (self, valor):
		self.type = int(valor)
		
	
	def adicionar (self, dado:tuple):
		nota, nome = dado 
		if self.root is None:
			self.root = Node(dado)
			return
		
		if self.type == 0:
			# nome
			
			return
		# nota
		raiz = self.root
		while raiz is not None:
			
			pai = raiz	
				
			if dado == raiz.dado:
				return
			elif dado > raiz.dado:
				raiz = raiz.right
			else:
				raiz = raiz.left
			
		if dado > pai.dado:
			pai.right = node(dado)
		else:
			pai.left = node(dado)
		return
		
		# se 0 adicionar em ordem de nome
		# se 1 adicionar em ordem de nota
	
	def remover (self, dado):
		# dado = nome ou nota (buscar e confirmar)  |  busca()
		nota, nome = busca(dado)
		#remover Name_tree e Grade_tree
		
	
	def busca (self, dado):
		# letras ou nota
		# listar opções em menu
		# return da tupla da opção -> será removido
	
	
	def imprimir(self):   # in order
		self._imprimir(self.root)

	def _imprimir(self, raiz):
		if raiz is not None:
			self._imprimir(raiz.esquerda)
			print(raiz)
			self._imprimir(raiz.direita)
			
		
		

####################

Type_tree = 0

Name_tree = Tree(0)
Grade_tree = Tree(1)

main_tree = Name_tree  # padrão base = nome # define o padrão impresso/listado


		
####################



def Oauth():
	name = input("Nome do aluno: ")
	while True:
		
		n1 = int(input("Primeira nota: "))
		if n1 > 10 or n1 < 0:
			print("!! Nota deve ser entre 0 e 10 !!")
			print("por favor insira novamente...")
			pass
		else:
			break
	while True:
		n2 = int(input("Segunda nota: "))
		if n2 > 10 or n2 < 0:
			cprint("|  !! Nota deve ser entre 0 e 10 !!  |", "red")
			cprint("|  por favor insira novamente...     |", "red")
			pass
		else:
			media = (n1 + n2)/2
			cprint(f"a média de {name} é {media}", "green")
			break
	return media, name

def adicionar (novo):
	Name_tree.adicionar(novo)
	Grade_tree.adicionar(novo)
	pass
	# adicionar em ordem (na Name e Grade)
	
def remover (antigo):
	Name_tree.remover(antigo)
	Grade_tree.remover(antigo)
	pass
	

def imprimir (tree, Type):
	if Type = 0:
		return
	return
	pass
	# separar tuplas e imprimir linhas (type_tree | 0 -> nome_tree | 1 -> imprimir nota_tree)
	
def sort_balancear (tree):
	pass
	# ordenar por nome e por notas 



def menu():
	# criar estrutura de dados para menu centralizado
	
	Title = "Notas dos Alunos"
	Options = ["Adicionar","Remover","Listar","Ordenar","Sair"]
	
	while True:
		option, indice = pick(Options, Title, "-=>")
		
		match indice:
			case 0:
				adicionar(Oauth())
				pass
			case 1:
				pass
			case 2:
				main_tree.imprimir()
				pass 
			case 3:
				Title2 = "Ordem"
				Options2 = ["Nome","Nota","Voltar"]

				option, indice = pick(Options2, Title2, "-=>")
				
				match indice: 			# Nome ou Nota
					case 0:
						main_tree.type(0)
						pass 
					case 1:
						main_tree.type(1)
						pass
					case 2:
						pass			 

			case 4:
				break
				

# Oauth()
menu()
