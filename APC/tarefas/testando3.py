


def substituir (c1, c2, texto):
	saida = " "
	for e in texto:
		if e == c1:
			print(c2)
		else:
			print(e)
	return saida

texto = input()
c1 = input()
c2 = input()
print("___")
substituir(c1, c2, texto)
