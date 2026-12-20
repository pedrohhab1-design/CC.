

import doctest

def seq(n):
	"""
	>>> seq(3)
	1 1 1
	1 2 2
	2 4 8
	2 5 9
	3 9 27
	3 10 28
	"""
	for x in range (1, n+1):
		print(f"{x} {x**2} {x**3}")
		print(f"{x} {x**2 + 1} {x**3 + 1}")

n = int(input("Digite um numero: "))

seq(n)

doctest.testmod()
