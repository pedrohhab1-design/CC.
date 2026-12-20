# prova - APC - AB1.1

# reajuste salarial
'''
S = float(input("Digite o seu saldo (R$): "))

Sr = S * 1.01

print (f"o seu novo saldo será de {Sr :.2f}")

# converter dolar -> real

D = float(input("Digite um valor (D$): "))

R = D * 5

print(f"esse valor corresponde a {R :.2f} reais")


# simulador de multa

V = int(input("Digite a velocidade: "))

T = str(input("Digite o tipo da via (U/R/E): "))

LT = int

if T == "U" :
 LT = 50
elif T == "R" :
 LT = 110
elif T == "E" :
 LT = 80
else :
 print ("o tipo de via é invalido")



if V <= LT :
 print("Dentro do limite de velocidade")
elif LT < V <= LT * 1.2 :
 print("Multa leve de R$130.00")
elif LT * 1.2 < V <= LT * 1.5 :
 print("Multa grave de R$195.00")
elif V > LT * 1.5 :
 print("Multa gravissíma de R$880.00")
 
 '''
 
D = int(input())
M = int(input())
A = int(input())

V = ""

ABS = False



match M :
 case 1 | 3 | 5 | 7| 8 | 10 | 12 :
  if D <= 31 :
    V = "Data Validada"
  else :
    V = "Esse dia não existe nesse mês"
 case 4 | 6 | 9 | 11 :
  if D <= 30 :
    V = "Data Validada"
  else :
    V = "Esse dia não existe nesse mês"
 case 2 :
  V = "Data Validada"
  if A % 4 == 0 or A % 100 == 0 and A % 400 != 0 :
   ABS = True 
   if D <= 29 :
     V = "Data Validada"
   else :
     V = "Esse dia não existe nesse mês"
  else : 
   ABS = False 
   if D <= 28 :
    V = "Data Validada"
   else :
    V = "Esse dia não existe nesse mês"
 
 
if D > 31:
 V = "Dia inexistente"
 
if M > 12 :
 V = "Mês inexistente"

if 1900 > A or A > 2020 :
 V = "Ano inexistente"
 
print (V)
 
 
 
 
 




