

def converter10(num,base1):
	
	num = num.split(" ")
	num2 = ""
	num3 = []
	
	for i in num:
		num2 = num2 + i
	
	contador = 0
	n = 0
	for i in num2:
	
		e = int(i)
		
		n = n + e * base1 ** contador 
		contador +=1
	return n


def converter2816(num,base1,num2 = '',x =''):

	if num >= base1:
		j = num % base1
		num = num // base1
		x = str(j)
		num2 = x + num2
		return converter2816(num,base1,num2)
	else:
		x = str(num)
		num2 = x + num2
		return num2



base = int(input("Qual a base que deseja converter para decimal: "))
numero = str(input("Qual numero que será convertido: "))

print(converter10(numero,base))



base1 = int(input("Para qual base deseja converter: "))
numero1 = int(input("Qual numero decimal que será convertido: "))



print(converter2816(numero1,base1))


