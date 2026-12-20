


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
			if metade_esquerda[i] < metade_direita[j]:
				vetor[k] = metade_esquerda[i]
				i += 1
			else:
				vetor[k] = metade_direita[j]
				j += 1
			k += 1

		# Adiciona os elementos restantes, se houver, de ambas as metades
		while i < len(metade_esquerda):
			vetor[k] = metade_esquerda[i]
			i += 1
			k += 1

		while j < len(metade_direita):
			vetor[k] = metade_direita[j]
			j += 1
			k += 1

	return vetor

vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]

print(merge_sort(vetor))


#  ------------  list comprehensions  ------------------------- python -------------------------- [x for x in vetor if x < pivot] --------  pesquisar ----------

def quick_sort(vetor):
	if len(vetor) <= 1:
		return vetor
	else:
		pivot = vetor[len(vetor) // 2]
		esquerda = [x for x in vetor if x < pivot]
		meio = [x for x in vetor if x == pivot]
		direita = [x for x in vetor if x > pivot]
		return quick_sort(esquerda) + meio + quick_sort(direita)



print(quick_sort(vetor))


def quick_sort1(vetor):
	if len(vetor) <= 1:
		return vetor
	else:
		pivot = vetor[len(vetor) // 2]
		for x in vetor:
			if x < pivot:
				esquerda.append(x)
			elif x == pivot:
				meio.append(x)
			else:
				direita.append(x)
		return quick_sort1(esquerda) + meio + quick_sort1(direita)	



