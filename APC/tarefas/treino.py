#
 
# ping-pong.py

import doctest

def p_pong(N, M):
	'''
	>>> p_pong(2,9)
	2
	ping
	4
	pong
	ping
	7
	8
	ping
	'''
	X = M - N
	for X in range(0,X+1):
		Z = N + X
		if Z % 3 == 0 and Z % 5 == 0:
			print("ping-pong")
		elif Z % 3 != 0 and Z % 5 == 0:
			print("pong")
		elif Z % 3 == 0 and Z % 5 != 0:
			print("ping")
		else:
			print(Z)

doctest.testmod()

p_pong(2,9)

