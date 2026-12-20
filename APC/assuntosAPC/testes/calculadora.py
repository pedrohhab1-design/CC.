
import os

import platform
print(platform.system()) # mostra o sistema operacional

while True:
    print("1) soma")
    print("2) subtração")
    print("3) multiplicação")
    print("4) divisão")
    print("0) sair")
    a = int(input("digite a operação desejada: "))

    if a == 1:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        d = b + c
        print(f"a soma dos números é {d}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 2:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        d = b - c
        print(f"a subtração dos números é {d}")
        input("pressione ENTER para continuar...")  
        os.system("cls")
    elif a == 3:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        d = b * c
        print(f"a multiplicação dos números é {d}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 4:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        d = b / c
        print(f"a divisão dos números é {d}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 0:
        break
    else:
        print("operação inválida")
        input("pressione ENTER para continuar...")
        os.system("cls")