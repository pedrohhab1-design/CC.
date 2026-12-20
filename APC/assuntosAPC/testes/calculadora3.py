
from pick import pick
from colored import cprint
import os

def soma(a, b):
    return a + b
def subtracao(a, b):
    return a - b
def multiplicacao(a, b):
    return a * b
def divisao(a, b):
    return a / b


def limpar_tela ():
    import platform
    print(platform.system()) # mostra o sistema operacional
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() == "Linux" or platform.system() == "Darwin":
        os.system("clear")


y = True
while y == True:
    titulo = "Calculadora"
    opcoes =["Soma","Subtração","Multiplicação","Divisão","Sair"]

    opcao, indice = pick(opcoes, titulo, indicator="=>",
                default_index =0)

    x = True
    while x == True:

        if indice == 0 :
            a = float(input("Digite um numero: "))
            b = float(input("Digite outro numero: "))
            cprint(f"A soma é: {soma(a,b)}", "green")
            x = False
            input("Pressione Enter para continuar...")
            limpar_tela()
        elif indice == 1 :
            a = float(input("Digite um numero: "))
            b = float(input("Digite outro numero: "))
            cprint(f"A subtração é: {subtracao(a,b)}", "green")
            x = False
            input("Pressione Enter para continuar...")
            limpar_tela()
        elif indice == 2 :
            a = float(input("Digite um numero: "))
            b = float(input("Digite outro numero: "))
            cprint(f"A multiplicação é: {multiplicacao(a,b)}", "green")
            x = False
            input("Pressione Enter para continuar...")
            limpar_tela()
        elif indice == 3 :
            a = float(input("Digite um numero: "))
            b = float(input("Digite outro numero: "))
            cprint(f"A divisão é: {divisao(a,b)}", "green")
            x = False
            input("Pressione Enter para continuar...")
            limpar_tela()
            input("Pressione Enter para continuar...")
        elif indice == 4 :
            cprint("Saindo...", "red")
            x = False
            y = False

cprint("Obrigado por usar a calculadora!", "blue")
input("Pressione Enter para sair...")




