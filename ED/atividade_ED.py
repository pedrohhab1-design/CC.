

class Lista:

    def __init__(self):
        self.dados = []
    
    def mostrar_dados(self):
        print(self.dados)


    def adicionar_inicio(self, dado:str):
        if len(self.dados) == 0:
            self.dados.append(dado)
        else:
            # Adicionar um elemento qualquer no final para aumentar o tamanho da lista
            self.dados.append(self.dados[-1])
            tmp = len(self.dados) - 1
            # Deslocamos todos os itens para a direita para "abrir" o primeiro espaço
            while tmp > 0:
                self.dados[tmp] = self.dados[tmp-1]
                tmp = tmp - 1
            # Colocamos o novo dado no início da lista
            self.dados[0] = dado


    def adicionar_fim(self, dado:str):
        self.dados.append(dado)

    
    def remover_inicio(self):
        if len(self.dados) > 0:
            # Deslocamos todos os itens para a esquerda para "cobrir" o primeiro
            for i in range(len(self.dados) - 1):
                self.dados[i] = self.dados[i+1]
            # Removemos a última posição que ficou duplicada após o deslocamento
            self.dados = self.dados[:-1]
        else:
            print("A lista já está vazia.")


    def remover_fim(self):
        if len(self.dados) > 0:
            # O fatiamento [:-1] cria uma nova lista sem o último item
            self.dados = self.dados[:-1]
        else:
            print("A lista já está vazia.")
            


            




