
from colored import cprint
from pick import pick
import os
import platform


def limpar_tela():
    sistema = platform.system()

    if sistema == "Windows":
        os.system("cls")
    elif sistema in ("Linux", "Darwin"):
        os.system("clear")


########################
# Árvore binária de busca

class Node:
    def __init__(self, data):
        self.data = data  # (nota, nome)
        self.right = None
        self.left = None


class Tree:
    def __init__(self, tipo: int):
        self.root = None
        self.type = tipo  # 0 = nome | 1 = nota

    def chave(self, dado):
        nota, nome = dado

        if self.type == 0:
            return nome.casefold()

        return (nota, nome.casefold())

    def adicionar(self, dado):
        if self.root is None:
            self.root = Node(dado)
            return True

        raiz = self.root
        chave_nova = self.chave(dado)

        while True:
            pai = raiz
            chave_atual = self.chave(raiz.data)

            if chave_nova == chave_atual:
                return False

            elif chave_nova > chave_atual:
                raiz = raiz.right
                if raiz is None:
                    pai.right = Node(dado)
                    return True

            else:
                raiz = raiz.left
                if raiz is None:
                    pai.left = Node(dado)
                    return True

    def buscar(self, dado):
        raiz = self.root

        while raiz is not None:
            if self.type == 0:
                chave_busca = dado.casefold()
            else:
                chave_busca = self.chave(dado)

            chave_atual = self.chave(raiz.data)

            if chave_busca == chave_atual:
                return raiz.data

            elif chave_busca > chave_atual:
                raiz = raiz.right
            else:
                raiz = raiz.left

        return None

    def remover(self, dado):
        self.root = self._remover(self.root, dado)

    def _remover(self, raiz, dado):
        if raiz is None:
            return None

        chave_remover = self.chave(dado)
        chave_atual = self.chave(raiz.data)

        if chave_remover < chave_atual:
            raiz.left = self._remover(raiz.left, dado)

        elif chave_remover > chave_atual:
            raiz.right = self._remover(raiz.right, dado)

        else:
            # Caso 1: sem filho à esquerda
            if raiz.left is None:
                return raiz.right

            # Caso 2: sem filho à direita
            if raiz.right is None:
                return raiz.left

            # Caso 3: dois filhos
            sucessor = raiz.right

            while sucessor.left is not None:
                sucessor = sucessor.left

            raiz.data = sucessor.data
            raiz.right = self._remover(
                raiz.right, sucessor.data
            )

        return raiz

    def imprimir(self):
        if self.root is None:
            print("Nenhum aluno cadastrado.")
            return

        self._imprimir(self.root)

    def _imprimir(self, raiz):
        if raiz is not None:
            self._imprimir(raiz.left)

            nota, nome = raiz.data
            print(f"{nome} - Média: {nota:.2f}")

            self._imprimir(raiz.right)


########################
# Criação das árvores

Name_tree = Tree(0)
Grade_tree = Tree(1)

main_tree = Name_tree


########################
# Cadastro de aluno

def Oauth():
    nome = input("Nome do aluno: ").strip()

    if not nome:
        print("O nome não pode ficar vazio.")
        return None

    if Name_tree.buscar(nome) is not None:
        print("Já existe um aluno com esse nome.")
        return None

    notas = []

    for i in range(2):
        while True:
            try:
                nota = float(input(f"Nota {i + 1}: "))

                if 0 <= nota <= 10:
                    notas.append(nota)
                    break

                cprint("A nota deve estar entre 0 e 10.","red")

            except ValueError:
                cprint("Digite um número válido.","reda")

    media = sum(notas) / len(notas)

    cprint(f"A média de {nome} é {media:.2f}", "green")

    return media, nome


########################
# Operações gerais

def adicionar(novo):
    if novo is None:
        return

    # O nome é a chave única nesta versão.
    # A árvore de nomes é validada antes da inclusão.
    if Name_tree.adicionar(novo):
        Grade_tree.adicionar(novo)
        print("Aluno cadastrado com sucesso.")


def remover(nome):
    aluno = Name_tree.buscar(nome)

    if aluno is None:
        print("Aluno não encontrado.")
        return

    Name_tree.remover(aluno)
    Grade_tree.remover(aluno)

    print(f"Aluno {aluno[1]} removido com sucesso.")


def imprimir(tree, tipo):
    tree.imprimir()


def sort_balancear(tree):
    # A árvore já imprime os dados em ordem.
    # Balanceamento é uma operação diferente.
    tree.imprimir()


########################
# Menu

def menu():
    global main_tree

    title = "Notas dos Alunos"
    options = [
        "Adicionar",
        "Remover",
        "Listar",
        "Ordenar",
        "Sair"
    ]

    while True:
        option, indice = pick(options, title, "-=>")

        match indice:
            case 0:
                novo = Oauth()
                adicionar(novo)
                input("pressione ENTER para continuar...")
                limpar_tela()

            case 1:
                nome = input(
                    "Nome do aluno que deseja remover: "
                ).strip()
                remover(nome)
                input("pressione ENTER para continuar...")
                limpar_tela()

            case 2:
                main_tree.imprimir()
                input("pressione ENTER para continuar...")
                limpar_tela()

            case 3:
                title2 = "Critério de listagem"
                options2 = ["Nome", "Nota", "Voltar"]

                option2, indice2 = pick(
                    options2, title2, "-=>"
                )

                match indice2:
                    case 0:
                        main_tree = Name_tree
                    case 1:
                        main_tree = Grade_tree
                    case 2:
                        pass

            case 4:
                break


menu()


