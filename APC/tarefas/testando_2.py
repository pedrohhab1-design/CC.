# ano bissexto

intervalo = input()
intervalo = intervalo.split()
ano1 = int(intervalo[0])
ano2 = int(intervalo[1])
contador = 0
anos = " "

for x in range(ano1, ano2 + 1):
	if x % 4 == 0 and x % 100 == 0:
		contador = contador + 1
		anos = anos + str(x) + " "
		
print(anos)
print(contador)
