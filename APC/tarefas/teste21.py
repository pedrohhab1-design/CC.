

matriza = []
matrizb = []

parametro = input().split()

lacb = parametro[0]
calb = parametro[0]
lacb = int(lacb)
calb = int(calb)



for i in range(lacb):
 linha = []
 l = input().split()
 linha = []
 for j in range(calb):
  li = int(l[j])
  linha.append(li)
 matriza.append(linha)

# for y in range(lacb):
#  print(matriza[y])

for i in range(calb):
 linha = []
 l = input().split()
 linha = []
 for j in range(lacb):
  li = int(l[j])
  linha.append(li)
 matrizb.append(linha)
 
# for x in range(calb):
#  print(matrizb[x])



resultado = []
for i in range(lacb):
    linha_res = []
    for j in range(lacb):
        soma = 0
        for k in range(calb):
            soma += matriza[i][k] * matrizb[k][j]
        linha_res.append(soma)
    resultado.append(linha_res)

for linha in resultado:
    print(*linha)
