# while

'''
x = 0
while x < 10 :
    x = x + 1
    print(x)
'''
x = 1

'''
while x != 0:
    x = int(input("Digite o número 0: "))
print("você digitou 0!")
'''

'''
x = int(input("Digite um numero: "))

while x != 0:
    if x > 0:
        x = x - 1
        print(x)
        input("pressione ENTER para continuar...")
    if x < 0:
        x = x + 1
        print(x)
        input("pressione ENTER para continuar...")

print(f"{x} = 0")
print("código finalizado!")
'''

#    f"0{x}"
'''
x = int(input("n: "))


while (x != 0):
    x = int(input("n: "))
    if x == 5 :
        break
print("final do codigo")
'''

'''
for x in range(1, 11):
    if x % 3 == 0:
        print(x)
'''

'''
n = 0
while True:
    n = n + 1
    print(n)
'''

# ctrl + C - parar LOOP infinito


# palpite - distancia entre 1 e o n digitado
# realidade - pa de 1 ate n
'''
n = int(input())
s = 0
i = 1
while i <= n :
    s = s + i
    i = i + 1
print(s)
'''


while True:
        
    print("1) Soma")
    print("2) Subtração")
    print("3) Divisão")
    print("4) Multiplicação")
    print("0) Sair")
    op = int(input("Digite a operação desejada: "))



    if op == 1:
        n1 = int(input("Digite o primeiro valor: "))
        n2 = int(input("Digite o segundo valor: "))
        print(f"Resultado: {n1 + n2}")

    elif op == 2:
        n1 = int(input("Digite o primeiro valor: "))
        n2 = int(input("Digite o segundo valor: "))
        print(f"Resultado: {n1 - n2}")
    elif op == 3:
        n1 = float(input("Digite o primeiro valor: "))
        n2 = float(input("Digite o segundo valor: "))
        print(f"Resultado: {n1 / n2:.2f}")
    elif op == 4:
        n1 = int(input("Digite o primeiro valor: "))
        n2 = int(input("Digite o segundo valor: "))
        print(f"Resultado: {n1 * n2}")
    elif op == 0:
        print("Saindo do programa...")
        break
    else:
        print("Operação inválida!")

