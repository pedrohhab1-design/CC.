




def exp(x, n):
	if x == 0:
		return 0
	elif x == 1 or n == 0:
		return 1
	elif n == 1:
		return x
	else:
		return x * exp(x, n-1)

s = "s"
while s == "s": 
	x = int(input("Digite a base: "))
	n = int(input("Digite o expoente: "))
	print("="*20)
	print(f"{x}^{n} = {exp(x,n)}")
	print("="*20)
	s = input("Quer repetir (s/n): ")
	print("="*20) # limpar tela (incluir depois)


