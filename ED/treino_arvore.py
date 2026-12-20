

from pick import pick
from colored import cprint
import os
import platform


def limpar_tela():
	sistema = platform.system()

	if sistema == "Windows":
		os.system("cls")
	elif sistema in ("Linux", "Darwin"):
		os.system("clear")

class Node:
	def __init__(self, data):
		self.data = data
		self.left = None
		self.right = None

class Tree:
	def __init__(self):
		self.root = None
		
	
	def print (self):
		if self.root == None:
			print("Lista vazia")
			return
		#self.print_rec(self.root)
		#node_list = ""
		#print(self.print_rec1(self.root, node_list))
		print("="*30 + f"\n\n")
		print(self.print_rec2(self.root))
		print(f"\n\n" + "="*30)
	
	def print_rec (self, root):
		
		if root == None:
			return None
		else:
			self.print_rec(root.left)
			print(root.data)
			self.print_rec(root.right)
			
	def print_rec1 (self, root, node_list: str):
		
		if root == None:
			return node_list # ""
		else:
			node_list += self.print_rec1(root.left, "")
			node_list += f"{root.data},"
			node_list += self.print_rec1(root.right, "")
			
			return node_list
			
	def print_rec2(self, root):

		if root is None:
			return ""

		return (
			self.print_rec2(root.left)
			+ f"{root.data},"
			+ self.print_rec2(root.right)
		)
			

	
	def add (self, data:int):
		if self.root is None:
			self.root = Node(data)
			return
		current_node = self.root
		while current_node != None:
			
			previous_node = current_node
			
			if current_node.data == data:
				print("Número já existe na arvore")
				return
			elif current_node.data > data:
				current_node = current_node.left
			else:
				current_node = current_node.right
		if previous_node.data > data:
			previous_node.left = Node(data)
		else:
			previous_node.right = Node(data)
			
	
	
	def rmv(self, data: int):
		node = self.root
		prev = None

		# Procurar o nó
		while node is not None:
			if data < node.data:
				prev = node
				node = node.left
			elif data > node.data:
				prev = node
				node = node.right
			else:
				break

		# Nó não encontrado
		if node is None:
			cprint("Número não existe na árvore", "red")
			return

		# Caso 1 e 2: zero ou um filho
		if node.left is None or node.right is None:
			if node.left is not None:
				filho = node.left
			else:
				filho = node.right

			# O nó removido é a raiz
			if prev is None:
				self.root = filho
			elif prev.left is node:
				prev.left = filho
			else:
				prev.right = filho

		# Caso 3: dois filhos
		else:
			pai_sucessor = node
			sucessor = node.right

			# Encontrar o menor nó à direita
			while sucessor.left is not None:
				pai_sucessor = sucessor
				sucessor = sucessor.left

			# Copiar o valor do sucessor
			node.data = sucessor.data

			# Remover o sucessor da posição original
			if pai_sucessor.left is sucessor:
				pai_sucessor.left = sucessor.right
			else:
				pai_sucessor.right = sucessor.right

		cprint("Removido com sucesso!", "green")

	
	def rmv1 (self, data:int):
		
		prev = None
		node = self.root
		
		while node != None:
			
			

			if node.data > data:
				node = node.left
			elif node.data < data:
				node = node.right
			else:
				if (node.left == None) and (node.right == None): # 0 filhos
					if prev.data > data:
						prev.left = None
					else:
						prev.right =  None
				elif (node.left == None) or (node.right == None):# 1 filho
					
					
					if node.left != None:
						node = node.left
					else:
						node = node.right
						
						
					if prev.data > data:
						prev.left = node
					else:
						prev.right = node
						
				else:# 2 filhos
					
					node = node.right
					
					while True: # menor à direita
						
						if node.left != None:
							node = node.left
						else:
							break
					
					if prev.data > data:
						prev.left = node
						node.data = None
					else:
						prev.right = node
						node.data = None	
				
				
				cprint("Removido com sucesso!", "green")
				return
				
			prev = node
				
		cprint("Número não existe na árvore", "red")
		return
				
				
			
		
		
		




def main ():
	title = "Arvore de Busca Binária"
	options = [
		"Adicionar",
		"Remover",
		"Listar",
		"Sair"
	]

	while True:
		global arvore
        
		option, indice = pick(options, title, "-=>")

		match indice:
			
			case 0:
				while True:
					a = input("Qual número deseja adicionar: ")
					if a.isdigit():
						break
					else:
						cprint("digite um número inteiro", "red")
				arvore.add(int(a))
				
				input("pressione ENTER para continuar...")
				
				limpar_tela()
				
			case 1:
				while True:
					a = input("Qual número deseja remover: ")
					if a.isdigit():
						break
					else:
						cprint("digite um número inteiro", "red")
				arvore.rmv(int(a))
				
				input("pressione ENTER para continuar...")
				
				limpar_tela()
			case 2:
				
				arvore.print()
				
				input("pressione ENTER para continuar...")
				
				limpar_tela()
				
			case 3:
				break
				
				

# Global

arvore = Tree()


# main

main()

'''
arvore = Tree()
arvore.add(3)
arvore.add(3)
arvore.add(4)
arvore.add(1)
arvore.add(2)
arvore.print()
'''
