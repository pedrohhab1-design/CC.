
# strings - pode ser manipulada (um tipo só - inclui só STR)


# Tuplas - lista que pode ser manipulada (elementos fixos, só manipulados) (varios tipos)

tupla = (1, 2, 3)
print(type(tupla))
tuplas = 1, 2, "U"
print(type(tuplas))

print(tupla[0])
print(tupla[1]) 

print(tupla[2]) # terceiro
print(tupla[-1]) # ultimo

print(tuplas)
print(*tuplas) # sem parenteses
print(*tuplas[::-1]) # inverte tupla

# Listas - (pode adicionar ou remover elementos) (varios tipos)

lista = ["UFAL", 3, 3.21]
print(lista)
print(type(lista))

def lista():
	lista = []
	nome = input("Qual o seu nome: ")
	lista.append(nome) # adiciona no final da lista
	idade = int(input("Qual a sua idade: "))
	lista.append(idade)
	peso = float(input("Qual o seu peso: "))
	lista.append(peso)
	return print(*lista)

#lista()



lista1 = [1, 2, 3, 2, 4, 1, 6, 5]

# modifica a lista (nao retorna ela)
'''
print(lista1.reverse())
print(lista1.sort())
print(lista1.count())
'''


print(lista1)
lista1.sort()
print(lista1)
lista1.reverse()
print(lista1)

# identificar em lista
"""
count
sum
max
"""

