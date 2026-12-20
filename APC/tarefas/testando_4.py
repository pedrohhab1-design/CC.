



def rep():
	lista = []
	while True:
		n = int(input())
		if n == 0:
			break 
		lista.append(n)
	e = int(input("Digite o valor procurado: "))
	J = lista.count(e)
	print(f"o numero {e} apareceu {J} vezes")

rep()
