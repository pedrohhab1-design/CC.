
from pick import pick
from colored import cprint
import os

def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")

def menu_s():
	z = True
	
	while z == True :
		titulo = ""
		opcoes =["Regras","Inclusão","Voltar"]

		opcao, indice = pick(opcoes, titulo, indicator="=>",
						default_index =0)
		w = True
		while w == True:

			if indice == 0 :
				limpar_tela()
				cprint("Regras", "blue")
				input("Pressione Enter para continuar...")
				w = False
				limpar_tela
			if indice == 1 :	
				limpar_tela()
				input("Pressione Enter para continuar...")
				w = False
			if indice == 2 :
				limpar_tela()
				cprint("Voltando...", "red")
				w = False
				z = False
				break



def menu_p():
	y = True
	while y == True :
		titulo = "PyGame"
		opcoes =["Iniciar","Configurações","Sair"]

		opcao, indice = pick(opcoes, titulo, indicator="=>",
						default_index =0)
		x = True
		while x == True:

			if indice == 0 :
				limpar_tela()
				cprint("Carregando jogo...", "blue")
				input("Pressione Enter para continuar...")
				a = input()
				if a == "sair": #botão de saida
					x = False
				print(x)
			if indice == 1 :
				limpar_tela()
				menu_s()	
				x = False
				
				input("Pressione Enter para continuar...")
				
			if indice == 2 :
				limpar_tela()
				cprint("Saindo...", "red")
				x = False
				y = False
				# nao fecha menu_s se estiver aberto [corrigido]
				
# pausar jogo - (x = False) - abre menu_p

				
menu_p()

