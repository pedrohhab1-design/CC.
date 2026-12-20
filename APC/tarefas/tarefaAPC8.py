
# 2 pessoas - qual o maior valor

'''
p1 = 1
p2 = 1

while p1 != 0 and p2 != 0:
    p1 = int(input("(p1)Digite um número: "))
    p2 = int(input("(p2)Digite um número: "))

    if p1 > p2:
        print("a pessoa 1 digitou o maior valor")
    elif p1 < p2:
        print("a pessoa 2 digitou o maior valor")
    else:
        print("as 2 pessoas digitoaram o mesmo valor")
'''







x =1

while True:
    p1 = int(input("(p1)Digite um número: "))
    if p1 == 0:
        break
    p2 = int(input("(p2)Digite um número: "))
    if p2 == 0:
        break

    if p1 > p2:
        print("a pessoa 1 digitou o maior valor")
    elif p1 < p2:
        print("a pessoa 2 digitou o maior valor")
    else:
        print("as 2 pessoas digitoaram o mesmo valor")