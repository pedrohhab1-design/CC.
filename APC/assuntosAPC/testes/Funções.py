# definindo funções

'''
def maior(x, y):
    if (x >= y):
        return x
    elif (y > x):
        return y
    
# main 
a = int(input("Digite um número: "))
b = int(input("Digite outro número: "))
print(maior(a, b))

'''

# fatorial
'''
from math import factorial # importei só a função, não a biblioteca inteira

# main
n = int(input("Digite um número: "))
print(factorial(n))
'''


# sem biblioteca
'''
def factorial(n):
    fat = 1
    for i in range(1, n+1):
        fat = fat * i
    return fat

a = int(input("Digite um número: "))
print(factorial(a))
'''

# valor padrão de def

def soma(x=0, y=0): #nao tem erro, se nao definir 2o valor, ele será 0 (elemento neutro da soma)
    return x + y

#print(soma(2,3))


# resmir

    #import math as m
    # assim posso usar m.sqrt() ao invés de math.sqrt() (abreviação da biblioteca)