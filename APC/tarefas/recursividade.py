

# recursividade 


def fat(n): # normal
	fat = 1
	
	
def fatorial(n):  # recursivo*
	if n == 0 or n == 1:
		return 1
	else:
		return n * fatorial(n-1)
		


def fib(n): # recursivo
	if n == 0 :
		return 0
	elif n == 1 or n == 2:
		return 1
	elif n > 2:
		return fib(n - 2) + fib(n - 1)


n = int(input("Digite quantos numeros de Fibonacci deseja: "))
print("="*20)

for i in range(0, n+1):
	print(fib(i))

print("="*20)
