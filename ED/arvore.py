



class Node:
	def __init__ (self, data:int):
		self.data = data
		self.right = None
		self.left = None




class Tree:
	def __init__ (self):
		self.root = None
		
	
	
	def insert (self, data:int):
		new = Node(data)
		if self.root == None:
			self.root = new
			return
		self.insert_rec(self.root, new)
		
	def insert_rec (self, node, new):
		if new.data < node.data:
			if node.left is None:
				node.left = new
			else:
				self.insert_rec(node.left,new)
		else:
			if node.right is None:
				node.right = new
			else:
				self.insert_rec(node.right, new)
			
		
			
	def remove (self, data:int):
		if self.root = None:
			return
		self.remove_rec(self.root,data)
		
	
	def remove_rec(node, data:int):
		if node.data == data:
			node = None
		elif node.data > data:
			self.remove_rec(node.left,data)
		else:
			self.remove_rec(node.right,data)
				
			   
		
			    
			
		
		
		


