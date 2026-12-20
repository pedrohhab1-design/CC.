import time
import random


def bubble_sort(vetor):
	"""Ordena o vetor utilizando o algoritmo Bubble Sort"""
	n = len(vetor)

	# Implementacao
	for i in range(n):
		contador = 0
		for j in range(0, n - i - 1):
			if vetor[j] > vetor[j + 1]:
				vetor[j], vetor[j + 1] = vetor[j + 1], vetor[j]
				contador += 1

		if contador == 0:
			break

	return vetor


def selection_sort(vetor):
	"""Ordena o vetor utilizando o algoritmo Selection Sort"""
	n = len(vetor)

	# Implementacao
	for i in range(n):
		min_index = i

		for j in range(i + 1, n):
			if vetor[j] < vetor[min_index]:
				min_index = j

		vetor[i], vetor[min_index] = vetor[min_index], vetor[i]

	return vetor

def insertion_sort(vetor):
    """Ordena o vetor utilizando o algoritmo Insertion Sort"""
    n = len(vetor)

    # Implementacao
    for i in range(1, n):
        chave = vetor[i]
        j = i - 1

        while j >= 0 and vetor[j] > chave:
            vetor[j + 1] = vetor[j]
            j -= 1

        vetor[j + 1] = chave

    return vetor


def merge_sort(vetor):
	"""Ordena o vetor utilizando o algoritmo Merge Sort"""
	n = len(vetor)

	# Implementacao
	if len(vetor) > 1:
		meio = len(vetor) // 2
		metade_esquerda = vetor[:meio]
		metade_direita = vetor[meio:]

		merge_sort(metade_esquerda)
		merge_sort(metade_direita)

		i = j = k = 0

		while i < len(metade_esquerda) and j < len(metade_direita):
			if metade_esquerda[i] <= metade_direita[j]:
				vetor[k] = metade_esquerda[i]
				i += 1
			else:
				vetor[k] = metade_direita[j]
				j += 1
			k += 1

		while i < len(metade_esquerda):
			vetor[k] = metade_esquerda[i]
			i += 1
			k += 1

		while j < len(metade_direita):
			vetor[k] = metade_direita[j]
			j += 1
			k += 1

	return vetor


def quick_sort(vetor):
    """Ordena o vetor utilizando o algoritmo Quick Sort"""
    n = len(vetor)

    # Implementacao
    if n <= 1:
        return vetor
    else:
        pivot = vetor[n // 2]
        esquerda = [x for x in vetor if x < pivot]
        meio = [x for x in vetor if x == pivot]
        direita = [x for x in vetor if x > pivot]

        return quick_sort(esquerda) + meio + quick_sort(direita)


# Utilização:
vetor1 = [random.randint(0, 1000) for _ in range(100)]
vetor2 = [random.randint(0, 1000) for _ in range(1000)]
vetor3 = [random.randint(0, 1000) for _ in range(10000)]


# Testes de desempenho
algoritmos = [
    ("Bubble Sort", bubble_sort),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort (Iterativo)", quick_sort)
]

vetores = [
    ("100 elementos", vetor1),
    ("1.000 elementos", vetor2),
    ("10.000 elementos", vetor3)
]


for nome_vetor, v in vetores:
    print(f"\n--- Testando com {nome_vetor} ---")

    for nome_alg, func in algoritmos:
        inicio = time.time()
        func(v.copy())
        fim = time.time()

        print(f"{nome_alg}: {fim - inicio:.4f} segundos")




"""


----------------------  Analise  --------------------------

- Bubble  = troca sempre que possivel (muitos movimentos desnecessarios -- desperdicio)
- Selection  = troca após ter certeza da posição (muitas comparações -- pior caso fixo)
- Insertion  = compara e troca até posição fixa (pior caso ainda é exponencial)
- Merge  = divide recursivamente até vetores unitários (pior e melhor caso constantes)
- Quick  = divide recursivamente com relação a um pivô (pior caso médio mais eficiênte)

---------------------------------------------------------------------




"""
