# prova AB1 - APC
# aluno: PEDRO HENRIQUE HIGINO DE ALMEIDA BRITO

# questão - 1

'''

H = int(input())
M = int(input())

H1 : int
P : str

if H > 12 :
 H1 = H - 12
 P = "P.M."
else :
 H1 = H
 P = "A.M."
 
if M < 10:
 M = f"0{M}"

print (f"{H1}:{M} {P}")
 '''
 
 
 
# questão - 2

'''
N = int(input())
C : int
D : int
XX : int
X : int
V : int
II : int
I : int



C = N // 100
D = (N % 100) // 50
XX = ((N % 100) % 50) // 20
X = (((N % 100) % 50) % 20 ) // 10
V = ((((N % 100) % 50) % 20 ) % 10) // 5
II = (((((N % 100) % 50) % 20 ) % 10) % 5) // 2
I = ((((((N % 100) % 50) % 20 ) % 10) % 5) % 2) // 1




print (f"{C} nota(s) de R$ 100,")
print (f"{D} nota(s) de R$ 50,")
print (f"{XX} nota(s) de R$ 20,00,")
print (f"{X} nota(s) de R$ 10,00,")
print (f"{V} nota(s) de R$ 5,00,")
print (f"{II} nota(s) de R$ 2,00 e")
print (f"{I} nota(s) de R$ 1,00")
'''

# questão - 3

'''
A1 = float(input())
A2 = float(input())

R : str

M = (A1 + A2) / 2

if M <= 5 :
	R = "Reprovado"
elif M > 5 and M < 7 :
	R = "Deve fazer a prova final"
else:
	R = "Aprovado"


print (R)
'''


# questão - 4

'''
A = float(input())
B = float(input())
C = float(input())

D : float
R1 : float
R2 : float
R : str

D = B**2 - 4 * A * C

R1 = (-B + D**0.5) / 2 * A
R2 = (-B - D**0.5) / 2 * A


print (D)

if D == 0:
	R = "Existe uma raiz real para essa equação do segundo grau."
	print (f"{R} x = {R1}")
elif D < 0:
	R = "Não existem raizes reais para essa equação do segundo grau."
	R1 = 0
	R2 = 0
	print (f"{R}")
else :
	R = "Existem raizes para essa equação do segundo grau"
	print (f"{R}. x1 = {R1} e x2 = {R2}")

'''






# questão - 5

'''
EA = int(input())
ED = int(input())


DA1 = int(input())
DA2 = int(input())
DA3 = int(input())

DD1 = int(input())
DD2 = int(input())
DD3 = int(input())


MA : int
mA : int
mmA : int

MD : int
mD : int
mmD : int

T : int

if DA1 > DA2 and DA1 < DA3:
	mA == DA1
elif DA1 > DA3 and DA1 < DA2:
	mA = DA2
elif DA2 > DA1 and DA2 < DA3:
	mA = DA2
elif DA2 > DA3 and DA2 < DA1:
	mA = DA2
elif DA3 > DA2 and DA3 < DA1:
	mA = DA3
elif DA3 > DA1 and DA3 < DA2:
	mA = DA3
elif DA3 == DA1 or DA3 == DA2:
	mA = DA3
elif DA2 == DA1: 
	Ma = DA2
else:
	T = 0

if DA1 > mA:
	MA = DA1
elif DA2 > mA:
	MA = DA2
else:
	MA = DA3

if DA1 < mA:
	mmA = DA1
elif DA2 < mA:
	mmA = DA2
else:
	mmA = DA3



print (MA)
print (mA)
print (mmA)
'''

# erro no ordenamento dos dados acima - segui com o calculo final 

'''
V1 : str
V2 : str
V3 : str

RR : str

if MA > MD:
	V1 = "Ataque vence"
else: 
	V1 = "Defesa vence"
	
if mA > mD:
	V2 = "Ataque vence"
else: 
	V2 = "Defesa vence"
	
	
if mmA > mmD:
	V3 = "Ataque vence"
else: 
	V3 = "Defesa vence"
	
	

print (f"{MA} (ataque) x {MD} (defesa): {V1}")
print (f"{mA} (ataque) x {mD} (defesa): {V2}")
print (f"{mmA} (ataque) x {mmD} (defesa): {V3}")

if V1 == "Ataque vence" or V2 == "Ataque vence" or V3 == "Ataque vence":
	RR = "O territorio foi ocupado pelo atacante"
else:
	RR = "O territorio não foi ocupado pelo atacante"
	
'''
	
#  1 - formatação "f{M}"   | 2 - ok   | 3 - ()  |  4 -  <>  |  5 - sort  |