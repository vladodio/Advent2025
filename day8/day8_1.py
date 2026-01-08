import bisect 

ary = []
with open("./test.txt") as f:
	for line in f.readlines():
		ary += [[int(i) for i in line.strip().split(',')]]


class board():

	def __init__(self, locs):
		self.boxes = []

		self.distance_queue = []
		self.edge_set = dict()
		self.curr_num = 0

		for x,y,z in locs:
			self.add_box(x,y,z)

	def add_box(self,x,y,z):
		loc = (x,y,z)
		for box in self.boxes:
			bisect.insort(self.distance_queue, (self.distance(loc,box),[loc,box]), key=lambda x: x[0])
		
		self.boxes.append(loc)

	def distance(self, p1, p2):
		d = 0
		for x_1,x_2 in zip(p1,p2):
			d += (x_1-x_2)**2
		return d
	
	def connect(self):
		_,edge = self.distance_queue.pop(0)
		x,y = edge
		if x in self.edge_set.keys():
			self.edge_set[y] = self.edge_set[x]
		elif y in self.edge_set.keys():
			self.edge_set[x] = self.edge_set[y]
		else:
			self.edge_set[x] = self.curr_num
			self.edge_set[y] = self.curr_num
			self.curr_num += 1

	def return_circuit_sizes(self):
		output = [0]*(self.curr_num+1) 
		
		for val in self.edge_set.values():
			output[val] += 1

		return output


b = board(ary)


for i in range(10):
	b.connect()
	print(i)
	print(b.edge_set)
	print(b.return_circuit_sizes())
	print()