




# Duplamente Encadeada


class Elemento:
	def __init__ (self, dado:int, prox = None, ant = None):
		self.dado = dado
		self.prox = prox
		self.ant = ant


class ListaDupla:
	def __init__ (self):
		self.primeiro = None
		self.ultimo = None
		
	
	def ImprimirLista(self):
		if self.primeiro == None:
			print("Lista Vazia")
		else:
			elemento = self.primeiro
			while elemento != None:
				print(elemento.dado)
				elemento = elemento.prox
				
				
	def ImprimirListaInvertida(self):
		if self.ultimo == None:
			print("Lista Vazia")
		else:
			elemento = self.ultimo
			while elemento != None:
				print(elemento.dado)
				elemento = elemento.ant
	
	
	def RemoverInicio (self):
		if self.primeiro != None:	
			self.primeiro = self.primeiro.prox
			if self.primeiro != None:
				self.primeiro.ant =  None
			else:
				self.ultimo = None    # lista vazia
		else:
			print("Lista Vazia")
			
	def RemoverFim(self):
		if self.ultimo != None:
			self.ultimo = self.ultimo.ant
			if self.ultimo != None:
				self.ultimo.prox = None
			else:
				self.primeiro = None    # lista vazia
		else:
			print("Lista Vazia")
			
			
			
	def AdicionarInicio(self, dado):
		novo = Elemento(dado, self.primeiro, None)
		if self.ultimo is None:
				self.ultimo = novo
				self.primeiro = novo
		else:
			self.primeiro.ant = novo
			self.primeiro = novo
			
		
		"""
		novo = Elemento(dado)
		novo.prox = self.primeiro
		self.primeiro = novo
		"""		
						
				
	def AdicionarFim(self, dado):
		novo = Elemento(dado, None, self.ultimo)
		if self.primeiro is None:
			self.primeiro = novo
			self.ultimo = novo
		else:
			self.ultimo.prox = novo
			self.ultimo = novo 			
		
		
		
		
################################################ Parte Inutilizada (antiga simplesmente encadeada)
				
	def ultimo_elemento(self):
		ultimo = self.primeiro
		if ultimo == None:
			return None
		else:
			while ultimo.prox != None:
				ultimo = ultimo.prox
			return ultimo
			
	def penultimo_elemento(self):
		elemento = self.primeiro 
		if elemento is None:
			return None
		else:
			if elemento.prox == None:
				return None
			else:
				while elemento.prox.prox != None:
					elemento = elemento.prox
				return elemento
	
	
		
lista = ListaDupla()
lista.AdicionarFim(10)
lista.AdicionarFim(15)
lista.AdicionarFim(25)
lista.ImprimirLista()
lista.RemoverFim()
lista.ImprimirLista()
#  lista.ImprimirListaInvertida()
		
		


