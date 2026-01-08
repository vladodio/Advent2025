ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary.append(list(line))

class node():

	def __init__(self, x, y):
		self.x = x
		self.y = y
		self.num_of_cons = 0

	def check_con(self, alt_node):
		check = (lambda w,z: self.x-w == alt_node.x and self.y-z == alt_node.y)
		x_lst = [0,1,1, 1, 0,-1,-1,-1]
		y_lst = [1,1,0,-1,-1,-1, 0, 1]
		out = map(check, x_lst, y_lst)
		for result in out:
			if result:
				self.num_of_cons += 1
				alt_node.num_of_cons += 1
				
				return True

		return False

class board():

	def __init__(self):
		self.node_list = []
		self.edge_list = []


	def add_node(self, x, y):
		n = node(x,y)
		for item in self.node_list:
			if n.check_con(item):
				self.edge_list.append([item, n])

		self.node_list.append(n)

	def removable(self):
		out = []
		real = []

		for n in self.node_list:
			if n.num_of_cons < 4:
				out.append(n)
			else:
				real.append(n)

		print(len(self.node_list), len(real), len(self.node_list)-len(real))
		self.node_list = real
		return out

	def clear_board(self):
		total = 0
		to_remove = self.removable()
		while len(to_remove) > 0:
			total += len(to_remove)
			for item in to_remove:
				new_edge_list = []
				for edge in self.edge_list:
					if (item in edge):
						n1,n2 = edge
						if n1 == item:
							n2.num_of_cons -= 1
						else:
							n1.num_of_cons -= 1
					else:
						new_edge_list.append(edge)
				self.edge_list = new_edge_list
			to_remove = self.removable()
		return total


def check_board(b):
	b_struct = board()

	for i in range(len(b)):
		for j in range(len(b[i])):
			if b[i][j] == '@':
				b_struct.add_node(i,j)

	print(b_struct.clear_board())




check_board(ary)


