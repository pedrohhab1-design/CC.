import os

def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")
    #ver outro caso

def soma(a=0,b=0):
    return a + b
def subtracao(a=0,b=0):
    return a - b
def multi(a=1, b=1):
    return a * b
def divis(a=1, b=1):
    return a / b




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
        print(f"a soma dos números é {soma(b, c)}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 2:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        print(f"a subtração dos números é {subtracao(b,c)}")
        input("pressione ENTER para continuar...")  
        os.system("cls")
    elif a == 3:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        print(f"a multiplicação dos números é {multi(b, c)}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 4:
        b = int(input("digite um número: "))
        c = int(input("Digite outro número: "))
        print(f"a divisão dos números é {divis(b, c)}")
        input("pressione ENTER para continuar...")
        os.system("cls")
    elif a == 0:
        break
    else:
        print("operação inválida")
        input("pressione ENTER para continuar...")
        os.system("cls")


