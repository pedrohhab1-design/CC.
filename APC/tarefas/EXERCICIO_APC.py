

from pick import pick
import os

disciplina = []

def limpar_tela():
    import platform
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")

def menu():
    titulo = "Matricula APC"
    opcoes =["Matricular","Listar","Sair"]

    opcao, indice = pick(opcoes, titulo, "=>")
    return indice

def matricular():
	nome = input("Digite seu nome: ")
	matricula = input("Digite sua matricula: ")
	if not(matricula_existe(matricula)):
		discente = matricula, nome
		disciplina.append(discente)

def matricula_existe(matricula):
	for e in disciplina:
		if e[0] == matricula:
			print("Não foi possivel realizar a matricula! ")
			return True
	return False
	


def listar():
	for e in disciplina:
		print(f"Matricula: {e[0]}  Nome: {e[1]} \n")



while True:
	
	opc = menu()
	
	if opc == 0:
		matricular()
		input("pressione ENTER para continuar...")
		limpar_tela()
		
	
	if opc == 1:
		listar()
		input("pressione ENTER para continuar...")
		limpar_tela()
		
	
	if opc == 2:
		break

