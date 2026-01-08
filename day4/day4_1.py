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
				return

class board():

	def __init__(self):
		self.node_list = []


	def add_node(self, x, y):
		n = node(x,y)
		for item in self.node_list:
			n.check_con(item)

		self.node_list.append(n)

	def sum_board(self):
		return sum([(1 if item.num_of_cons < 4 else 0) for item in self.node_list])


def check_board(b):
	b_struct = board()

	for i in range(len(b)):
		for j in range(len(b[i])):
			if b[i][j] == '@':
				b_struct.add_node(i,j)

	print(b_struct.sum_board())




check_board(ary)


