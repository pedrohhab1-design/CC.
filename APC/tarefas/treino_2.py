
import doctest

# mdc.py

def mdc(N,M):
	"""
	>>> mdc(6,12)
	6
	>>> mdc (12,18)
	6
	>>> mdc(5,15)
	5
	>>> mdc(5,10)
	5
	"""
	for X in range (1, N+1):
		if N % X == 0 and M % X == 0:
			contador = X
			
	print(contador)
	
doctest.testmod()
