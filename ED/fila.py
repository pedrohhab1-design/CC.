


from atividade_ED import Lista


class Fila: # adicionar no final # remover inicio
	def __init__ (self):
		self.lista = Lista()
	
	
	def enfileirar(self, dado:str):    
		l = self.lista
		l.adicionar_fim(dado)
		
	
	
	def desenfileirar(self):
		l = self.lista
		l.remover_inicio()
		
	
	def mostrar_fila(self):
		l = self.lista
		l.mostrar_dados()


f = Fila()
f.enfileirar('A')
f.enfileirar('B')
f.enfileirar('C')
f.mostrar_fila()
f.desenfileirar()
f.mostrar_fila()

