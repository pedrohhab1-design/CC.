




def pell(n):
	if n == 0:
		return 0
	if n == 1:
		return 1
	if n >=2:
		return (2 * pell(n-1)) + pell(n-2)
	


n = int(input("Digite qual numero de Pell deseja: "))
for x in range(n):
	print(pell(x))
