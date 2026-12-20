
from pick import pick
import os


def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")



def cadastrar(nome, telefone):
	contato = (nome, telefone)
	agenda.append(contato)
def listar():
	s = ""
	contador = 1
	for c in agenda:
		s = s + f"#{contador} Nome:{c[0]} Telefone:{c[1]} \n"
		contador = contador + 1
	return print(s)
def excluir(indice):
	return agenda.pop(indice-1)


agenda = []

while True:
	
	titulo = "Agenda"
	opcoes =["Cadastrar","Consultar","Atualizar","Deletar","Sair"] # Atualizar e Deletar

	opcao, indice = pick(opcoes, titulo, indicator="=>",
				 default_index =0)


	if indice == 0:
		limpar_tela()
		n = input("Digite seu nome: ")
		t = input("Digite seu telefone: ")
		cadastrar(n, t)
	if indice == 1:
		limpar_tela()
		listar()
		input()
	if indice == 2:
		a
	if indice == 3:
		print(listar())
		indice = int(input("Qual o codigo do contato que deseja excluir: "))
		if indice <= len(agenda)
			excluir(c[0])
			print(f"Contato {c} excluido com sucesso") # erro
		else:
			print("Codigo invalido!")
	if indice == 4:
		break
		
		

