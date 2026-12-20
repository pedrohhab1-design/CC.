
'''

import os

current = os.getcwd()
for arq in os.listdir(current):
	if (os.path.isfile(arq)):
		arq.split(".")
		nome = arq[0]
		extensao = arq[1]
		if extensao == "txt" :
			print(arq)
'''

	
# imprime apenas arquivos e com txt, não pastas

'''
import pickle

lista = [1,2,3]

with open("dados.dat", "wb") as arquivo:
	pickle.dump([1,2,3], arquivo)
	pickle.dump(lista, arquivo)
	
with open("dados.dat", "rb") as arquivo:	
	a = pickle.load(arquivo)
	print(a)
'''


# salva arquivo binario (segurança e privacidade) | incluiu lista nele | carregou arquivo de volta


import json

dados = {"nome":  "APC", "alunos": ["A", "B", "C"]}


with open("dados.json", "w") as arquivo:
	json.dump(dados, arquivo, indent=4, ensure_ascii=False, sort_keys=True)


# salva arquivo json (compatibilidade e compartilhamento) 


with open("dados.json", "r") as arquivo:
	a = json.load(arquivo)
	print(a)

# carrega arquivo json de volta



