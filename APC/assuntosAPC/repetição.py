
# E/S (input/variavel & print); matematica (operadores) ; condicionais (casos - match/if); repetição (mesma tarefa - for); lista

'''
for x in range (11) :
    print(x)


for x in range (11) :
    print(x + 0.5)




for y in range (11) :
    print(y)



for x in range (11) :
    print(x)
    input()


# repetição com lista  - OBS (range age como uma lista - range() = []) (impede loop infinito)

for x in ["maça", "arroz", "feijão"] :
    print(x)



#ex.: 0 a 100

for x in range (101) :
    print(x)



#---------------------------------


# repetição com range (limite inferior, limite superior)

for x in range (5, 11) :
    print(x)



for x in range (50, 101) :
    print(x)

# repetição com range (limite inferior, limite superior, incremento)


for x in range (50, 101, 2) :
    print(x)



for x in range (2, 101, 2) :
    print(x)




# incremento negativo

for x in range (50, 40, -2) :
    print(x)



# calcular tabuada de um número

y = int(input("Digite um valor inteiro: "))

for x in range (1, 11) :
    print(f"{y} x {x} = {y * x}")



# tabuada do 1 ao 10

for x in range (1, 11) :
    print(f"tabuada do {x}")
    for y in range (1, 11) :
        print(f"{x} x {y} = {y * x}")



# acumuladores

pares = 0 

for x in range (0,10):
    if x % 2 == 0 :
        pares = pares + 1


print (pares)

'''


# fibonacci -


y = 0
z = 0
j = 0

for x in range (11) :
    print("teste")



#0 1 1 2 3 5 8
     