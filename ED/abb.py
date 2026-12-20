
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


class Arvore:
    def __init__(self):
        self.raiz = None

    def inserir_no(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir_recursivo(self.raiz, valor)

    def _inserir_recursivo(self, no_atual, valor):
        if valor < no_atual.valor:
            if no_atual.esquerda is None:
                no_atual.esquerda = No(valor)
            else:
                self._inserir_recursivo(no_atual.esquerda, valor)
        elif valor > no_atual.valor:
            if no_atual.direita is None:
                no_atual.direita = No(valor)
            else:
                self._inserir_recursivo(no_atual.direita, valor)

    def buscar_no(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, no_atual, valor):
        if no_atual is None or no_atual.valor == valor:
            return no_atual
        if valor < no_atual.valor:
            return self._buscar_recursivo(no_atual.esquerda, valor)
        return self._buscar_recursivo(no_atual.direita, valor)

    def remover_no(self, valor):
        self.raiz = self._remover_recursivo(self.raiz, valor)

    def _remover_recursivo(self, no_atual, valor):
        if no_atual is None:
            return no_atual

        if valor < no_atual.valor:
            no_atual.esquerda = self._remover_recursivo(no_atual.esquerda, valor)
        elif valor > no_atual.valor:
            no_atual.direita = self._remover_recursivo(no_atual.direita, valor)
        else:
            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            sucessor = self._encontrar_minimo(no_atual.direita)
            no_atual.valor = sucessor.valor
            no_atual.direita = self._remover_recursivo(no_atual.direita, sucessor.valor)

        return no_atual

    def _encontrar_minimo(self, no_atual):
        while no_atual.esquerda is not None:
            no_atual = no_atual.esquerda
        return no_atual

    def mostrar_arvore(self):
        elementos = []
        self._em_ordem_recursivo(self.raiz, elementos)
        print("Árvore (Em-Ordem):", elementos)

    def _em_ordem_recursivo(self, no_atual, elementos):
        if no_atual is not None:
            self._em_ordem_recursivo(no_atual.esquerda, elementos)
            elementos.append(no_atual.valor)
            self._em_ordem_recursivo(no_atual.direita, elementos)

    def altura(self):
        return self._altura_recursiva(self.raiz)

    def _altura_recursiva(self, no_atual):
        if no_atual is None:
            return -1
        esquerda = self._altura_recursiva(no_atual.esquerda)
        direita = self._altura_recursiva(no_atual.direita)
        return 1 + max(esquerda, direita)

    def contar_nos(self):
        elementos = []
        self._em_ordem_recursivo(self.raiz, elementos)
        return len(elementos)

    def contar_folhas(self):
        return self._contar_folhas_recursivo(self.raiz)

    def _contar_folhas_recursivo(self, no_atual):
        if no_atual is None:
            return 0
        if no_atual.esquerda is None and no_atual.direita is None:
            return 1
        return (
            self._contar_folhas_recursivo(no_atual.esquerda)
            + self._contar_folhas_recursivo(no_atual.direita)
        )

    def minimo(self):
        if self.raiz is None:
            return None
        no_atual = self.raiz
        while no_atual.esquerda is not None:
            no_atual = no_atual.esquerda
        return no_atual.valor

    def maximo(self):
        if self.raiz is None:
            return None
        no_atual = self.raiz
        while no_atual.direita is not None:
            no_atual = no_atual.direita
        return no_atual.valor

    def pre_ordem(self):
        elementos = []
        self._pre_ordem_recursivo(self.raiz, elementos)
        return elementos

    def _pre_ordem_recursivo(self, no_atual, elementos):
        if no_atual is not None:
            elementos.append(no_atual.valor)
            self._pre_ordem_recursivo(no_atual.esquerda, elementos)
            self._pre_ordem_recursivo(no_atual.direita, elementos)

    def em_ordem(self):
        elementos = []
        self._em_ordem_recursivo(self.raiz, elementos)
        return elementos

    def pos_ordem(self):
        elementos = []
        self._pos_ordem_recursivo(self.raiz, elementos)
        return elementos

    def _pos_ordem_recursivo(self, no_atual, elementos):
        if no_atual is not None:
            self._pos_ordem_recursivo(no_atual.esquerda, elementos)
            self._pos_ordem_recursivo(no_atual.direita, elementos)
            elementos.append(no_atual.valor)

    def buscar_iterativo(self, valor):
        no_atual = self.raiz
        while no_atual is not None:
            if no_atual.valor == valor:
                return no_atual
            elif valor < no_atual.valor:
                no_atual = no_atual.esquerda
            else:
                no_atual = no_atual.direita
        return None

    def nivel(self, valor):
        no_atual = self.raiz
        nivel_atual = 0
        while no_atual is not None:
            if no_atual.valor == valor:
                return nivel_atual
            elif valor < no_atual.valor:
                no_atual = no_atual.esquerda
            else:
                no_atual = no_atual.direita
            nivel_atual += 1
        return -1

    def por_nivel(self):
        elementos = []
        if self.raiz is None:
            return elementos

        fila = [self.raiz]
        inicio = 0

        while inicio < len(fila):
            no_atual = fila[inicio]
            inicio += 1
            elementos.append(no_atual.valor)

            if no_atual.esquerda is not None:
                fila.append(no_atual.esquerda)
            if no_atual.direita is not None:
                fila.append(no_atual.direita)

        return elementos

    def eh_abb(self, no):
        return self._eh_abb_recursivo(no, float("-inf"), float("inf"))

    def _eh_abb_recursivo(self, no_atual, minimo, maximo):
        if no_atual is None:
            return True
        if not (minimo < no_atual.valor < maximo):
            return False
        return (
            self._eh_abb_recursivo(no_atual.esquerda, minimo, no_atual.valor)
            and self._eh_abb_recursivo(no_atual.direita, no_atual.valor, maximo)
        )

    def construir_balanceada(self, lista_ordenada):
        def construir(inicio, fim):
            if inicio > fim:
                return None
            meio = (inicio + fim) // 2
            no_atual = No(lista_ordenada[meio])
            no_atual.esquerda = construir(inicio, meio - 1)
            no_atual.direita = construir(meio + 1, fim)
            return no_atual

        self.raiz = construir(0, len(lista_ordenada) - 1)
        return self.raiz


arvore1 = Arvore()
arvore1.inserir_no(40)
arvore1.inserir_no(26)
arvore1.inserir_no(80)
arvore1.inserir_no(28)
arvore1.inserir_no(43)
arvore1.inserir_no(20)
arvore1.inserir_no(15)
arvore1.inserir_no(19)
arvore1.mostrar_arvore()


print("Altura:", arvore1.altura())
print("Total de nós:", arvore1.contar_nos())
print("Total de folhas:", arvore1.contar_folhas())
print("Mínimo:", arvore1.minimo())
print("Máximo:", arvore1.maximo())

print("Pré-ordem:", arvore1.pre_ordem())
print("Em-ordem:", arvore1.em_ordem())
print("Pós-ordem:", arvore1.pos_ordem())
print("Por nível:", arvore1.por_nivel())

print("Buscar 28:", arvore1.buscar_no(28).valor if arvore1.buscar_no(28) else None)
print("Buscar 100:", arvore1.buscar_no(100))
print("Buscar iterativo 43:", arvore1.buscar_iterativo(43).valor if arvore1.buscar_iterativo(43) else None)

print("Nível do 40:", arvore1.nivel(40))
print("Nível do 28:", arvore1.nivel(28))
print("Nível do 100:", arvore1.nivel(100))

print("É ABB?", arvore1.eh_abb(arvore1.raiz))

arvore1.remover_no(26)
print("Após remover 26:", arvore1.em_ordem())

arvore1.construir_balanceada([15, 19, 20, 28, 40, 43, 80])
print("Após construir balanceada:", arvore1.em_ordem())
print("Altura balanceada:", arvore1.altura())

arvore_vazia = Arvore()
print("Altura vazia:", arvore_vazia.altura())
print("Nós na árvore vazia:", arvore_vazia.contar_nos())
print("Folhas na árvore vazia:", arvore_vazia.contar_folhas())
print("Mínimo da árvore vazia:", arvore_vazia.minimo())
print("Máximo da árvore vazia:", arvore_vazia.maximo())
print("Nível na árvore vazia:", arvore_vazia.nivel(10))
print("Percurso por nível vazio:", arvore_vazia.por_nivel())
print("É ABB vazia?", arvore_vazia.eh_abb(arvore_vazia.raiz))

