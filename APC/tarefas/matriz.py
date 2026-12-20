def criar_matriz(linhas, colunas):
	matriz = []
	for i in range(linhas):
		linha = []
		for j in range(colunas):
			v = int(input(f"Valor a{i}, {j}: "))
			linha.append(v)
		matriz.append(linha)
	return matriz
	
def imprimir_matriz(matriz):
	linhas = len(matriz)
	colunas = len(matriz[0])
	s = ''
	for i in range(linhas):
		s = s + "| "
		for j in range(colunas):
			s = s + str(matriz[i][j]) + ' '
		s = s + "|\n"
	print(s)
		
	

matriz = criar_matriz(3, 3)

imprimir_matriz(matriz)


