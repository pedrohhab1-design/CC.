


'''
vetor = [1,2,3]
vetor1 = [0]
vetor1.append(vetor)
print(vetor1)
vetor.append(4)
print(vetor)
'''

# Lista Simplesmente Encadeada

class Elemento:
	def __init__ (self, dado:int, prox = None):
		self.dado = dado
		self.prox = prox


class ListaSimples:
	def __init__ (self):
		self.primeiro = None
		
	
	def ImprimirLista(self):
		if self.primeiro == None:
			print("Lista Vazia")
		else:
			elemento = self.primeiro
			while elemento != None:
				print(elemento.dado)
				elemento = elemento.prox
	
	def AdicionarInicio(self, dado):

		self.primeiro = novo = Elemento(dado, self.primeiro)
		"""
		novo = Elemento(dado)
		novo.prox = self.primeiro
		self.primeiro = novo
		"""
	
	def RemoverInicio (self):
		if self.primeiro != None:
			self.primeiro = self.primeiro.prox
		else:
			print("Lista Vazia")
			
	def AdicionarFim(self, dado):
		elemento = Elemento(dado)
		ultimo = self.ultimo_elemento()
		if ultimo == None:
			self.primeiro = elemento
		else:
			ultimo.prox = elemento = Elemento(dado, None)
		
		
	def RemoverFim(self):
		elemento = self.penultimo_elemento()   # melhor usar self.primeiro pois preciso do penultimo (.prox.prox)  e não do ultimo
		if elemento is None:
			self.primeiro = None # ou já era vazia ou perdeu unico elemento
		else:
			elemento.prox = None
				
				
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
		
		
			

"""
			
lista = ListaSimples()
lista.AdicionarInicio(10)
lista.AdicionarInicio(15)
lista.ImprimirLista()
lista.RemoverInicio()
lista.ImprimirLista()


"""
		
lista = ListaSimples()
lista.AdicionarFim(10)
lista.AdicionarFim(15)
lista.AdicionarFim(25)
lista.ImprimirLista()
lista.RemoverFim()
lista.ImprimirLista()
		
		
		
		








