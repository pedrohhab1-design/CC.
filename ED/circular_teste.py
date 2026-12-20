


class Elemento:
	def __init__ (self, dado:int, prox = None, ant = None):
		self.dado = dado
		self.prox = prox
		self.ant = ant
		
	def __str__(self):
		return str(self.dado)

class ListaCircular:
	def __init__ (self):
		self.inicio = None
		
		
		
		
	def adicionar_i (self,dado:int):
		if self.inicio == None:
			self.inicio = Elemento(dado,self.inicio,self.inicio)
			return
		antigo = self.inicio.prox
		novo = Elemento(dado,antigo, self.inicio)
		self.inicio.prox = novo
		antigo.ant = novo
	
	def adicionar_f (self,dado:int):
		if self.inicio == None:
			self.inicio = Elemento(dado,self.inicio,self.inicio)
			return
		antigo = self.inicio.ant
		novo = Elemento(dado,self.inicio, antigo)
		self.inicio.ant = novo
		antigo.prox = novo
		
		
		
		
	def remover_i(self):
		if self.inicio == None:
			print("Lista Vazia")
		elif self.inicio.prox == self.inicio:
			self.inicio = None
		else:
			removido = self.inicio.prox
			self.inicio.prox = removido.prox
			removido.prox.ant = self.inicio
			
	def remover_f (self):
		if self.inicio == None:
			print("Lista Vazia")
		elif self.inicio.ant == self.inicio:
			self.inicio = None
		else:
			self.inicio.ant = self.inicio.ant.ant
			self.inicio.ant.prox = self.inicio.ant.prox.prox
	
	
	
	
	
	def adicionar_ordem(self, dado:int):  ##  falta comparar e ter ordem
		if self.inicio == None:
			self.inicio = Elemento(dado)		
			self.inicio.prox = self.inicio
			self.inicio.ant = self.inicio
			return
			"""  self.inicio ainda é None quando cria elemento
			self.inicio = Elemento(dado,self.inicio,self.inicio)
			return
			"""
		if dado < self.inicio.dado:
			ultimo = self.inicio.ant
			novo = Elemento(dado,self.inicio,ultimo)

			ultimo.prox = novo
			self.inicio.ant = novo
			self.inicio = novo
			return

		n = self.inicio

		while n.prox != self.inicio and n.prox.dado < dado:
			n = n.prox

		antigo = n.prox
		novo = Elemento(dado,antigo,n)

		n.prox = novo
		antigo.ant = novo
	
	
	def remover_escolha(self, dado:int):
		if self.inicio == None:
			print("Lista Vazia")
			return

		n = self.inicio

		while True:
			if n.dado == dado:
				break

			n = n.prox

			if n == self.inicio:
				print("Não existe na lista")
				return

		if n.prox == n:
			self.inicio = None
			return

		if n == self.inicio:
			self.inicio = n.prox

		n.ant.prox = n.prox
		n.prox.ant = n.ant
	
	
	
	
	
	
	def imprimir (self):
		if self.inicio != None:
			n = self.inicio
			while True:
				print(n)
				n = n.prox
				
				if n == self.inicio:
					break

		else:
			print("Lista Vazia")





lista = ListaCircular()

lista.adicionar_ordem(12)
lista.adicionar_ordem(10)
lista.adicionar_ordem(1)
lista.adicionar_ordem(11)
lista.adicionar_ordem(2)
lista.adicionar_ordem(9)
print(f"\n")
lista.imprimir()
print(f"\n")
lista.remover_escolha(12)
lista.remover_escolha(1)
print(f"\n")
lista.imprimir()
print(f"\n")
lista.remover_i()
lista.remover_f()

lista.imprimir()




