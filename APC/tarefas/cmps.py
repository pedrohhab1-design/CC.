

import os

from pick import pick

def limpar_tela ():
    import platform
    print(platform.system())
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")


produtos = []



def cadastrar(nome, valor, quant):
	produto = f"{nome} {quant} x R${valor :.2f} = R${valor * quant :.2f}"
	produtos.append(produto)
	
def lista():
	for e in produtos:
		print(e)

def remover(produto):
	feito = False
	cont = 0
	for e in produtos:
		nome = e.split()
		if produto == nome[cont]:
			produtos.pop(cont)
			feito = True
		cont +=1	
	return feito

def menu():
	while True:
		titulo = f"================\n    Compras \n================"
		opcoes = ["Inserir produto","Listar","Remover", "Sair"]

		opcao, indice = pick(opcoes, titulo, indicator="=>")
		
		if indice == 0:
			limpar_tela()
			print("="*20)
			n = input(f"Digite o nome do produto: ")
			v = float(input(f"Digite o valor: R$"))
			q = int(input(f"Digite a quantidade: "))
			cadastrar(n,v,q)
			print("="*20)
			input("pressione ENTER para continuar...")
		if indice == 1:
			limpar_tela()
			print("="*20)
			lista()
			print("="*20)
			input("pressione ENTER para continuar...")
		if indice == 2:
			limpar_tela()
			print("="*20)
			p = input("Qual o nome do produto que deseja remover: ")
			if remover(p):
				print("="*20)
				print("Produto removido!")
			else:
				print("="*20)
				print("Produto informado não foi cadastrado!")
			print("="*20)
			input("pressione ENTER para continuar...")
		if indice == 3:
			limpar_tela()
			break


menu()


