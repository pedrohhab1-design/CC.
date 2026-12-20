





matriza = []
matrizb = []


lin = int(input("Digite a quantidade de linhas das matrizes: "))
col = int(input("Digite a quantidade de colunas das matrizes: "))


b = 0

l1 = input("Forneça os valores da matriz: ").split()
for i in range(lin):
 linha = []
 
 for j in range(col):
  li = int(l1[b])
  linha.append(li)
  b += 1
 matriza.append(linha)

for y in range(lin):
 print("|",*matriza[y],"|")


b = 0

l2 = input("Forneça os valores da matriz: ").split()
for i in range(lin):
 linha = []
 for j in range(col):
  li = int(l2[b])
  linha.append(li)
  b += 1
 matrizb.append(linha)
 
for x in range(lin):
 print("|",*matrizb[x],"|")


matrizsoma = []

b = 0


for i in range(lin):
 linha = []
 li = 0 
 for j in range(col):
  li = int(l1[b])
  li += int(l2[b])
  linha.append(li)
  b += 1
 matrizsoma.append(linha)

print("Matriz soma: ")
for x in range(lin):
 print("|",*matrizsoma[x],"|")



matrizsub = []

b = 0


for i in range(lin):
 linha = []
 li = 0 
 for j in range(col):
  li = int(l1[b])
  li -= int(l2[b])
  linha.append(li)
  b += 1
 matrizsub.append(linha)

print("Matriz subtração: ")
for x in range(lin):
 print("|",*matrizsub[x],"|")



