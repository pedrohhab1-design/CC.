




from atividade_ED import Lista


class Pilha: # adicionar no final # remover final
	def __init__ (self):
		self.lista = Lista()


	def empilhar(self, dado:str):
		l = self.lista
		l.adicionar_fim(dado)
		
		
	
	def desempilhar(self):
		l = self.lista
		l.remover_fim()
	
	
	def mostrar_pilha(self):
		l = self.lista
		l.mostrar_dados()



p = Pilha()
p.empilhar('A')
p.empilhar('B')
p.empilhar('C')
p.mostrar_pilha()
p.desempilhar()
p.mostrar_pilha()
