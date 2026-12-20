


def busca_bin(vet,num):
	comp = 0
	indice_i = 0
	indice_f = len(vet) - 1
	k = "não encontrado!"
	while indice_i <= indice_f:
		medio = (indice_f + indice_i) // 2
		comp +=1
		if num == vet[medio]:
			k = vet[medio]
			break
		elif num > vet[medio]:
			indice_i = medio + 1
		else:
			indice_f = medio - 1
		comp+=1
	
	print("="*40)
	if k != -1:			
		print(f"numero: {k}")
		print(f"indice: {medio}")
		print(f"comparações: {comp}")
	else:
		print(k)
	print("="*40)	
					
		
vetor2 = []
e = 0


vetor1 = input("Digite um vetor de numeros: ")
vetor1 = vetor1.split(" ")
for i in vetor1:
	e = int(i)
	vetor2.append(e)
print(f"vetor = {vetor2}")
numero = int(input("Digite o numero que deseja no vetor: "))


busca_bin(vetor2,numero)

		
		
		
			
'''
if (indice_i + indice_f) % 2 == 0:
	if num == vet[indice_f/2]:
		k = vet[indice_f/2]
		break
	else:
		if num > vet[indice_f/2]:
			indice_i = vet[indice_f//2]
		if num < vet(indice_f/2):
			indice_f = vet[indice_f/2]
else:
	if num == vet[(indice_f//2)]:
		k = vet[(indice_f//2)]
		break
	else:
		if num > vet[(indice_f//2)]:
			indice_i = vet[indice_f//2]
		if num < vet[(indice_f//2)]:
			indice_f = vet[indice_f//2]
'''
