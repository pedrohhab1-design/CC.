
j = 0

for x in range (10) :
    n = int(input("Digite um numero: "))
    if n < 0:
        j = j + 1
print (f"foram digitados {j} numeros negativos")