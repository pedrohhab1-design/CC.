
from colored import cprint
from pick import pick

# fileira = {1: "A", 2: "B", 3: "C", 4: "D", 5: "E", 6: "G", 7: "H", 8: "I", 9: "J"}

cadeiras = {"A": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "B": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "C": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "D": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "E": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],"F": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "G": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "H": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "I": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "J": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]}


def cinema():
	while True:
		titulo = ""
		opcoes = ["Comprar ingressos", "Sair"]

		opcao, indice = pick(opcoes, titulo, indicator="=>")

		if indice == 0:
			for k,x in (cadeiras.items()):
				print(k, *x)
			input()
		if indice == 1:
			break
cinema()
