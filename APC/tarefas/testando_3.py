

from random import randint


dados = int(input("Digite o numero de dados: "))

ataque = []
defesa = []

d1 = randint(1,6)
d2 = randint(1,6)
d3 = randint(1,6)
D1 = randint(1,6)
D2 = randint(1,6)
D3 = randint(1,6)

if dados >= 1:
	ataque.append(d1)
	defesa.append(D1)
if dados >= 2:
	ataque.append(d2)
	defesa.append(D2)
if dados >= 2:
	ataque.append(d3)
	defesa.append(D3)

ataque.sort()
defesa.sort()

#-----------------------------

contador_vd = 0
vitoria = ""
v1 = ""
v2 = ""
v3 = ""

if dados >= 1:
	if ataque[0] > defesa[0]:
		contador_vd = contador_vd
		v1 = "vitoria do ataque"
	else:
		contador_vd = contador_vd + 1
		v1 = "vitoria da defesa"
	print(f"ATQ{ataque[0]} x DFS{defesa[0]} = {v1}")

if dados >= 2:	
	if ataque[1] > defesa[1]:
		contador_vd = contador_vd
		v2 = "vitoria do ataque"
	else:
		contador_vd = contador_vd + 1
		v2 = "vitoria da defesa"
	print(f"ATQ{ataque[1]} x DFS{defesa[1]} = {v2}")

if dados >= 3:
	if ataque[2] > defesa[2]:
		contador_vd = contador_vd
		v3 = "vitoria do ataque"
	else:
		contador_vd = contador_vd + 1
		v3 = "vitoria da defesa"
	print(f"ATQ{ataque[2]} x DFS{defesa[2]} = {v3}")

	if contador_vd >= 1:
		vitoria = "Vencedor foi a Defesa"
	else:
		vitoria = "Vencedor foi o Ataque"




print(vitoria)


