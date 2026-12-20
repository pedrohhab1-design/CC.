

def busca_rec(vet, num, indice_i = 0, indice_f = None):
	
	if indice_f is None:
		indice_f = len(vet)

	k = "não encontrado!"
	
	if indice_i > indice_f:
		return k
	else:	
		medio = (indice_f + indice_i) // 2

		if num == vet[medio]:
			k = vet[medio]
			return k
		elif num > vet[medio]:
			return busca_rec(vet, num, medio + 1, indice_f)
		else:
			return busca_rec(vet, num, indice_i, medio - 1)
		
	



vetor2 = []
e = 0


vetor1 = input("Digite um vetor de numeros: ")
vetor1 = vetor1.split(" ")
for i in vetor1:
	e = int(i)
	vetor2.append(e)
print(f"vetor = {vetor2}")
numero = int(input("Digite o numero que deseja no vetor: "))


print(busca_rec(vetor2,numero))


