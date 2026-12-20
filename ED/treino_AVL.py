



class Node:
	def __init(self, data:int):
		self.data = data
		self.right = None
		self.left = None
		self.height = 1
		

class Tree:
	def __init__(self):
		self.root = None
		
	def _get_height (self, node):
		return node.height if node is not None else 0
		
	def updt_height ():
		pass
		
	def balance_factor ():
		pass
	
	
	def _rotate_r (self, alvo):
		new_root = alvo.left
		tmp = new_root.right
		
		#rotação
		new_root.right = alvo
		alvo.left = tmp
		
		# atualizar altura

		
	def _rotate_l (self, alvo):
		new_root = alvo.right
		tmp = new_root.left
		
		#rotação
		new_root.left = alvo
		alvo.right = tmp
		
		# atualizar altura
		
	def rebalance ():
		
		# case ll or lr
		
		# case rr or rl
		
		pass
	
	
	# adicionar
	
	# remover

		
