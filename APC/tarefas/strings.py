

import doctest
from pick import pick
import os
from colored import cprint


def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")

texto = ""

def txt():
	global texto
	if texto == '':
		return "Texto: [vazio]"
	else:
		return f"Texto: {texto}"

       
       
y = True
while y == True:
	
		
		
		titulo = f"{txt()}"
		opcoes = ["Fornecer Texto", "Substituir Caractere", "Procurar Caractere", "inverter Texto", "Verificar se é palindromo", "Sair"]
	
		opcao, indice = pick(opcoes, titulo, "=>")
		
		
		
		if indice == 0:
			limpar_tela()
			texto = input("Digite o texto: ")
		elif indice == 1:
			limpar_tela()
			print(texto)
			print("1|2|3|4|5|6|...")
			print("="*30)
			p = int(input("Escolha a posição de caractere: "))
			c = input("Escolha o caractere: ")
			p_ = p - 1
			if texto[p_] == c:
				nc = input("Digite o novo caractere: ")
				texto = texto[:p_] + nc + texto[p_+1:]
				print(f"{texto}")
				print("="*30)
				input("Pressione ENTER para continuar")
			else: 
				print("alteração invalida")
				print("="*30)
				input("Pressione ENTER para continuar")
		elif indice == 2:
			limpar_tela()
			l = input("Escolha o caractere: ")
			print(f"o caractere {l} aparece nas seguintes posições: ")
			contador = 0
			texto_min = texto.lower()
			for i in texto_min:
				if i == l:
					cprint(f"{i}", "red")
				else:
					print(i)
					contador = contador + 1
			if contador == 0:
					print("caractere não encontrado")
			print("="*30)
			input("Pressione ENTER para continuar")	
		elif indice == 3:
			limpar_tela()
			invertido = ""
			for i in texto:
				invertido = i + invertido
			print(invertido)
			print("="*30)
			input("Pressione ENTER para continuar")	
		elif indice == 4:
			limpar_tela()
			texto_limpo = texto.lower().replace(" ", "")
			palindromo = ""
			for i in texto_limpo:
				palindromo = i + palindromo
			if texto_limpo == palindromo:
				print(f"{texto} | É um palindromo")
			else:
				print(f"{texto} | Não é um palindromo")
			print("="*30)
			input("Pressione ENTER para continuar")	
		elif indice == 5:
			limpar_tela()
			y = False


