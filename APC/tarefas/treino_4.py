
import doctest

# sequencia.py


def sequencia(N):
	"""
	>>> sequencia(5)
	1 1 1
	1 2 2
	2 4 8
	2 5 9
	3 9 27
	3 10 28
	4 16 64
	4 17 65
	5 25 125
	5 26 126
	"""
	for x in range(1,N+1):
		print(f"{x} {x**2} {x**3}")
		print(f"{x} {x**2 + 1} {x**3 + 1}")
		
doctest.testmod()
