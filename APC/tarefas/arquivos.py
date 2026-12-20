


'''
arquivo = open("testandoAlgo.txt", "w")
arquivo.write("Ola mundo!")
arquivo.close()
'''

# se compilado cria um arquivo na mesma pasta em que "arquivos.py" está.

'''
with open("testandoAlgo.txt", "w") as arquivo:
	arquivo.write("Ola mundo!")
'''


# alternativa mais curta para o codigo

'''
with open("matriz.py", "r") as arquivo:
	s = arquivo.read()
	print(s)
'''

# le um arquivo e armazena em variavel (String)

'''
with open("matriz.py", "r") as arquivo:
	s = arquivo.readlines()
	print(s)
	print(type(s))
'''	

# read (arquivo todo | Str)  readline (linha a linha) readlines (todas as linhas | Lista)






