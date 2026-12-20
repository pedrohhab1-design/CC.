





while True:
    entrada = input().split()
    n = int(entrada[0])
    m = int(entrada[1])
    if n == 0 and m == 0:
        break


    contagem_dna = {}
    for x in range(n):
        dna = input()
        contagem_dna[dna] = contagem_dna.get(dna, 0) + 1

    
    
    frequencias = {}
    for qtd in contagem_dna.values():
        frequencias[qtd] = frequencias.get(qtd, 0) + 1


    for i in range(1, n + 1):
        print(frequencias.get(i, 0))
