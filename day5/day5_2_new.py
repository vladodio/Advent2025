import bisect 

ranges = []
ingred = []
with open("./input.txt") as f:
	hit = False
	for line in f.readlines():
		if hit:
			ingred.append(int(line.strip()))
		elif(line == "\n"):
			hit = True
		else:
			x,y = line.strip().split('-')
			ranges.append((int(x), int(y)))

class range_checker():

	def __init__(self, ranges):
		self.lst = []
		for r in ranges:
			self.add_r(r)

	def add_r(self, r):
		bisect.insort(self.lst, r, key=lambda i: i[0]) 

	def reduce(self):
		reduced = []
		in_reduction = self.lst
		while len(in_reduction) > 1:
			head = in_reduction.pop(0)
			if in_reduction[0][0] <= head[1]+1: # implies next element is encompassed
				head2 = in_reduction.pop(0)
				new_item = (head[0], max(head[1], head2[1]))
				in_reduction = [new_item] + in_reduction
			else:
				reduced.append(head)
		self.reduced = reduced + in_reduction


r = range_checker(ranges)
r.reduce()
print(r.reduced)


s = 0
for x,y in r.reduced:
	s += y-x+1

print(s)
