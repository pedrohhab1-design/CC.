
# pip - auxilia a instalação de bibliotecas externas - python (no computador)

# instalar - colored & pick (pip install ___)   |  cores e menu

from colored import fore, back, style

c0 = f"{fore("white")}{back("black")}"
c1 = f"{fore("red")}{back("black")}"

print(f"{c1}")
print("ola")
print(f"{c0}")


#

from colored import cprint

nome = input("nome: ")


cprint("exemplo", 1 ,3, formatting=1)
cprint("exemplo", "white" ,"red", formatting="bold")

# pick - menu de opções | opcoes - lista / opcao - item da lista / indice - posição do item na lista

from pick import pick

titulo = "menu"
opcoes = ["Soma", "Subtração", "Multiplicação", "Divisão", "Sair"]

opcao, indice = pick(opcoes, titulo, indicator="=>",
                     default_index=0)

if (indice == 0) :
    print("soma")
elif (indice == 1) :
    print("subtração")
elif (indice == 2) :
    print("multiplicação")
elif (indice == 3) :
    print("divisão")
elif (indice == 4) :
    print("sair")

# bibliotecas externas - olhar depois
'''
- pygame - jogos
- streamlit - dashboard web
- shiny - dashboard web
- pyqt5 - app desktop
- pandas - análise de dados 
- flask - app web
- kivy - app mobile

- matplotlib - gráficos
- seaborn - gráficos

'''


# pip list - toda biblioteca instalada | 
# pip freeze - cria arquivo com todas as bibliotecas | 
# pip install -r requirements.txt - instala bibliotecas necessarias |