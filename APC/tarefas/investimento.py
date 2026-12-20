
import doctest


def invest(i, t, a):
	"""
	>>> invest(100, 10, 1)
	==============================
	1o semestre
	Rendimento auferido: 77.16
	Saldo acumulado: 177.16
	==============================
	2o semestre
	Rendimento auferido: 213.84
	Saldo acumulado: 313.84
	==============================
	"""
	s = a * 2
	for n in range (1, s + 1):
		print("="*30)
		print (f"{n}o semestre")
		m = n * 6
		ac = i * (1 +(t / 100))**m
		af = (i * (1 +(t / 100))**m) - i
		print(f"Rendimento auferido: {af:.2f}")
		print(f"Saldo acumulado: {ac:.2f}")
	print("="*30)




i = float(input("Valor investido: R$"))
t = int(input("Taxa de redmimento mensal: "))
a = int(input("Tempo do investimento (anos):"))


invest(i, t, a)

doctest.testmod()
