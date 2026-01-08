import bisect 

ranges = []
ingred = []
with open("./test.txt") as f:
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
		x,y = r
		bisect.insort(self.lst, (x, '(', [f'{x}_{y}']), key=lambda i: i[0]) 
		bisect.insort(self.lst, (y, ')', [f'{x}_{y}']), key=lambda i: i[0]) 

	def reduce(self):
		queue = []
		final_ranges = []
		for item in self.lst:
			if len(queue) == 0:
				queue.append(item)
			elif item[2][0] in queue[-1][2]: # check if uid matches aka if can close bracket
				queue[-1][2].remove(item[2][0])
				if len(queue[-1][2]) == 0: # no other range open
					final_ranges.append((queue[-1][0], item[0])) # starting, ending
					queue.pop(-1)
			elif item[1] == '(':
				queue[-1][2].append(item[2][0])


		self.lst = final_ranges




r = range_checker(ranges)
r.reduce()
print(r.lst)


s = 0
for x,y in r.lst:
	s += y-x+1

print(s)
