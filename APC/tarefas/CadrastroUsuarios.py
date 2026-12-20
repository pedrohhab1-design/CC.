

from pick import pick

disciplina = []


def cadastrar(nome, matricula):
	discente = nome, matricula
	disciplina.append(discente)
	
def lista():
	for e in disciplina:
		print(e)
	

def menu():
	while True:
		titulo = "Cadastro"
		opcoes = ["Fazer um cadastro","Consultar lista de usuarios"," ", "Sair"]

		opcao, indice = pick(opcoes, titulo, indicator="=>")
		
		if indice == 0:
			n = input("Digite seu nome: ")
			m = int(input("Digite sua matricula: "))
			cadastrar(n,m)
		if indice == 1:
			lista()
			input("pressione ENTER para continuar...")
		if indice == 2:
			pass
		if indice == 3:
			break


menu()
