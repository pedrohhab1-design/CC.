

n = int(input("Digite um numero: "))
j = 1
uv = 0
pv = 0

print(0)
for x in range (1, n + 1):
    
    
    if j >= uv and j != 0 :
        pv = uv
        uv = j
    
    j = uv + pv
    print (j)

'''
if j == 0 :
        j = j + 1
'''


# tuplas - OBS (tuplas são imutáveis - não podem ser alteradas depois de criadas) (são mais rápidas que as listas) 
'''

n = int(input("Digite um numero: "))

a = 0
b = 1

print(a)
for _ in range(1, n):
    print(b)
    a, b = b, a + b

'''