
# Original

def bubble_sort(lista):
	n = len(lista)
	for i in range(n):
		for j in range(0, n - i - 1):
			if lista[j] > lista[j + 1]:
				lista[j], lista[j + 1] = lista[j + 1], lista[j]
	return lista



vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]
print("Antes:", vetor)
print("Depois:", bubble_sort(vetor.copy()))

# 1) Condição de Parada

def bubble_sort1(lista):
	n = len(lista)
	contador = 0
	for i in range(n):
		if contador > 0:
			break
		contador = 0
		for j in range(0, n - i - 1):
			if lista[j] > lista[j + 1]:
				lista[j], lista[j + 1] = lista[j + 1], lista[j]
	return lista



vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]
print("Antes:", vetor)
print("Depois:", bubble_sort1(vetor.copy()))

# 2) SelectionSort adaptando BubbleSort

def selection_sort(lista):
	n = len(lista)
	y = 0
	for i in range(n):
		y=i
		for j in range(i+1,n):
			if lista[y] > lista[j]:
				y = j
		lista[i], lista[y] = lista[y], lista[i]
	return lista



vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]
print("Antes:", vetor)
print("Depois:", selection_sort(vetor.copy()))


# 4) InserctionSort

def insertion_sort(lista): 
	n = len(lista)
	for i in range(1, n):
		chave = lista[i]
		j = i - 1
		while j >= 0 and lista[j] > chave:
			lista[j + 1] = lista[j]
			j -= 1
		lista[j + 1] = chave
	return lista   


vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]
print("Antes:", vetor)
print("Depois:", insertion_sort(vetor.copy()))




"""



3) o SelectionSort apenas realiza a troca de registradores de memória 
quando já comparou todos os elementos da lista e identificou o maior/menor 
elemento. Isso evita desperdiçar esforço com trocas intermediarias que 
não contribuem para execusão do codigo.




5)

BubbleSort -- implementação mais simples de todos  / mais ineficiente
SelectionSort -- numero de trocas fixo  /  perde condição de parada e estabilidade
InserctionSort -- ideal para listas quase ordenadas /  ainda possui complexidade quadratica



"""



