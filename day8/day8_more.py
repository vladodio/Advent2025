import bisect 

ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary += [[int(i) for i in line.strip().split(',')]]


class board():

	def __init__(self, locs):
		self.boxes = []

		self.distance_queue = []
		self.edge_set = []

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

		found = []
		for i in range(len(self.edge_set)):
			if x in self.edge_set[i] or y in self.edge_set[i]:
				found.append(i)

		if len(found) == 0:
			self.edge_set.append(set())
			self.edge_set[-1].add(x)
			self.edge_set[-1].add(y)
		else:
			new_bucket = set()
			new_bucket.add(x)
			new_bucket.add(y)
			for i in reversed(sorted(found)):
				new_bucket = new_bucket | self.edge_set.pop(i)
			self.edge_set.append(new_bucket)
		# merge buckets with overlap


	def return_circuit_sizes(self):
		return [len(i) for i in self.edge_set]


b = board(ary)

len(ary)
for i in range(1000):
	b.connect()
	print(i)
	#print(b.edge_set)

sizes = sorted(b.return_circuit_sizes())
a = sizes[-1]
b = sizes[-2]
c = sizes[-3]
print(a,b,c,a*b*c,sizes)
