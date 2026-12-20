
# maior numero digitado


y = 0

for x in range (10):
    n = int(input("Digite um numero: "))
    
    if n > y :
        y = n
    else:
        y = y

print("O maior numero digitado foi:", y)