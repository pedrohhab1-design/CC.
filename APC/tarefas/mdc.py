

import doctest

def mdc(x, y):
	"""
	>>> mdc(6,12)
	6
	>>> mdc(12, 18)
	6
	"""
	div = 0
	z = 0
	if x > y:
		z = x
	elif y > x:
		z = y
	else:
		z = x
	for n in range(1, z + 1):
		if y % n == 0 and x % n == 0:
			div = n
	print(div)
		

x = int(input("Digite um numero: "))
y = int(input("Digite outro numero: "))
mdc(x, y)

doctest.testmod()
