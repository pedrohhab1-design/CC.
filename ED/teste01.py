

# vetor = [0,1,2,34,2,4,32,4,3,2]




def busca_seq(num,vet):
	contador = 0
	indice = -1
	for i in vet:
		contador += 1
		if i == num:
			indice = contador - 1
			break		
	print("="*40)
	print(f"o vetor tem tamanho: {len(vet)}")
	if indice == -1:
		return f"numero não foi encontrado no vetor"
	else:
		print(f"numero encontrado no indice: {indice}")
		print(f"quantidade de comparações: {indice + 1}")	
		

			
vetor2 = []
e = 0


vetor1 = input("Digite um vetor de numeros: ")
vetor1 = vetor1.split(" ")
for i in vetor1:
	e = int(i)
	vetor2.append(e)
print(f"vetor = {vetor2}")
numero = int(input("Digite o numero que deseja no vetor: "))


busca_seq(numero,vetor2)


# len é melhor que for com contador -- python armazena e atualiza tamanho a cada append em lista
