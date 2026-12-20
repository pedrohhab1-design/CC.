





class node:
	def __init__ (self, dado:int = None):
		self.dado = dado
		self.esquerda = None
		self.direita = None
	
	def __str__(self):
		return str(self.dado)


class tree:
	def __init__ (self):
		self.root = None
		
	
	
	def adicionar (self, dado:int):
		raiz = self.root
		if raiz is None:
			self.root = node(dado)
		else:
			while raiz is not None:
				
				pai = raiz	
					
				if dado == raiz.dado:
					return
				elif dado > raiz.dado:
					raiz = raiz.direita
				else:
					raiz = raiz.esquerda
				
			if dado > pai.dado:
				pai.direita = node(dado)
			else:
				pai.esquerda = node(dado)
					
	def remover (self, dado: int):
		raiz = self.root
		pai = None
		while (raiz is not None) and (dado != raiz.dado):
			
			pai = raiz
			
			if dado < raiz.dado:
				raiz = raiz.esquerda
			else:
				raiz = raiz.direita
				
		if raiz is None:
			print("Não existe na arvore")
			return
			
		"""	 erra perdendo resto da arvore -- precisa definir sucessor
		elif pai is None:
			self.root = None
		elif dado > pai.dado:
			pai.direita = None
		else:
			pai.esquerda = None
		"""
		
		# Caso 1: nó sem filhos
		if raiz.esquerda is None and raiz.direita is None:
			if pai is None:
				self.root = None
			elif raiz == pai.esquerda:
				pai.esquerda = None
			else:
				pai.direita = None

		# Caso 2: nó com apenas filho direito
		elif raiz.esquerda is None:
			if pai is None:
				self.root = raiz.direita
			elif raiz == pai.esquerda:
				pai.esquerda = raiz.direita
			else:
				pai.direita = raiz.direita

		# Caso 3: nó com apenas filho esquerdo
		elif raiz.direita is None:
			if pai is None:
				self.root = raiz.esquerda
			elif raiz == pai.esquerda:
				pai.esquerda = raiz.esquerda
			else:
				pai.direita = raiz.esquerda

		# Caso 4: nó com dois filhos
		else:
			sucessor_pai = raiz
			sucessor = raiz.direita

			while sucessor.esquerda is not None:  # busca menor da direita  | poderia ser maior da esquerda
				sucessor_pai = sucessor
				sucessor = sucessor.esquerda

			raiz.dado = sucessor.dado

			if sucessor_pai.esquerda == sucessor:
				sucessor_pai.esquerda = sucessor.direita
			else:
				sucessor_pai.direita = sucessor.direita
		
		
	def imprimir(self):   # in order
		self._imprimir(self.root)

	def _imprimir(self, raiz):
		if raiz is not None:
			self._imprimir(raiz.esquerda)
			print(raiz)
			self._imprimir(raiz.direita)
			
			

	def imprimir_ll (self):
		print(self.imprimir_l(self.root))
		
		
	def imprimir_l(self, raiz, string = ""):
		if raiz is not None:
			string = self.imprimir_l(raiz.esquerda, string)
			string += f" {raiz}, "
			string = self.imprimir_l(raiz.direita, string)
		return string
			
		
	def buscar (self, dado:int):
		raiz = self.root
		caminho = "raiz"
		while raiz is not None and dado != raiz.dado:
			if dado < raiz.dado:
				raiz = raiz.esquerda
				caminho += " -> esquerda"
			else:
				raiz = raiz.direita
				caminho += " -> direita"
		if raiz is None:
			print("Não existe na arvore")
		else:
			print(f"\n | {caminho} -> {dado} | \n")
			
	

		
		
		
	# def imprimir_arvore (self,raiz, k = 0, profundidade_max = 0):
	def imprimir_arvore(self, raiz):
		espacamento = 4

		if raiz == None:
			print("Arvore Vazia")
			return

		def profundidade(no):
			if no == None:
				return -1

			return 1 + max(
				profundidade(no.esquerda),
				profundidade(no.direita)
			)

		profundidade_max = profundidade(raiz)

		nos = []

		def posicionar(no, k, posicao, distancia):
			if no == None:
				return

			nos.append((no, k, posicao))

			nova_distancia = max(1, distancia // 2)

			posicionar(
				no.esquerda,
				k + 1,
				posicao - nova_distancia,
				nova_distancia
			)

			posicionar(
				no.direita,
				k + 1,
				posicao + nova_distancia,
				nova_distancia
			)

		posicao_raiz = profundidade_max * espacamento

		posicionar(
			raiz,
			0,
			posicao_raiz,
			posicao_raiz
		)
		
		print(50* "=" + f"\n")


		for k in range(profundidade_max + 1):

			# Nós
			linha = ""

			for no, nivel, posicao in nos:
				if nivel == k:

					while len(linha) < posicao:
						linha += " "

					linha += str(no)

			print(linha)

			# Conexões
			if k < profundidade_max:

				linha = ""

				for no, nivel, posicao in nos:
					if nivel == k:

						filhos = []

						if no.esquerda != None:
							for filho, nivel_filho, pos_filho in nos:
								if filho == no.esquerda:
									filhos.append(("/", pos_filho))

						if no.direita != None:
							for filho, nivel_filho, pos_filho in nos:
								if filho == no.direita:
									filhos.append(("\\", pos_filho))

						for simbolo, pos_filho in filhos:

							while len(linha) < pos_filho:
								linha += " "

							linha += simbolo

				print(linha)	
				
		print(f"\n\n" + 50* "=")
		"""
		if self.root == None:
			print("Lista Vazia")
			return
		elif raiz.esquerda == None and raiz.direita == None:
			a, p
			# k+1
		elif raiz.esquerda != None and raiz.direita == None:
			a, p
			# k+1
		elif raiz.esquerda == None and raiz.direita != None:
			a, p
			# k+1
		else:
			if k > profundidade_max:
				profundidade_max > k
			a, p = imprimir_arvore(raiz.esquerda,k+1, k)
			b, p = imprimir_arvore(raiz.direita,k+1,k)
			
		if k == 0:	
			for i in a:
				#print raizes (i)
				#print conexoes (i)
				
		"""
		
		

	
arvore = tree()
arvore.adicionar(12)
arvore.adicionar(10)
arvore.adicionar(1)
arvore.adicionar(11)
arvore.adicionar(2)
arvore.adicionar(0)
arvore.imprimir_ll()
# arvore.remover(12)
# arvore.remover(1)
arvore.adicionar(22)
arvore.adicionar(15)
arvore.adicionar(19)
arvore.adicionar(31)
arvore.adicionar(23)
arvore.imprimir_ll()
arvore.buscar(int(input(f"\nQual número deseja encontrar: ")))
arvore.imprimir_arvore(arvore.root)
arvore.remover(22)
arvore.imprimir_arvore(arvore.root)
