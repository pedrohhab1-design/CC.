
import doctest
from pick import pick
import os

# strings.py

def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")


y = True
while y == True:
	
	titulo = ""
	opcoes = ["Fornecer texto", "Substitua caractere", "Procurar caractere", "Inverter texto","Verificar palindromo", "Sair"]

	opcao, indice = pick(opcoes, titulo, indicator="=>",
					default_index =0)

	if indice == 0:
		limpar_tela()
		texto = input("Digite o texto: ")
	elif indice == 1:
		limpar_tela()
		print(texto)
		p = int(input("Escolha a posição de caractere: "))
		c = input("Escolha o caractere: ")
		if texto[p] == c:
			nc = input("Digite o novo caractere: ")
			texto = texto[:p] + nc + texto[p+1:]
			print(f"{texto}")
			input("Pressione ENTER para continuar")
		else: 
			print("alteração invalida")
			input("Pressione ENTER para continuar")
	elif indice == 2:
		limpar_tela()
		l = input("Escolha o caractere: ")
		print(f"o caractere {l} aparece nas seguintes posições: ")
		contador = 0
		texto_min = texto.lower()
		for i in texto_min:
			if i == l:
				print(f"{i}")
				contador = contador + 1
		if contador == 0:
				print("caractere não encontrado")
		input("Pressione ENTER para continuar")	
	elif indice == 3:
		limpar_tela()
		invertido = ""
		for i in texto:
			invertido = i + invertido
		print(invertido)
		input("Pressione ENTER para continuar")	
	elif indice == 4:
		limpar_tela()
		texto_limpo = texto.lower().replace(" ", "")
		palindromo = ""
		for i in texto_limpo:
			palindromo = i + palindromo
		if texto_limpo == palindromo:
			print(f"'{texto}' É um palindromo")
		else:
			print("'{texto}'Não é um palindromo")
		input("Pressione ENTER para continuar")	
	elif indice == 5:
		y = False
