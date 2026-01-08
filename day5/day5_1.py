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
		x,y = r
		bisect.insort(self.lst, (x, '(', [f'{x}_{y}']), key=lambda i: i[0]) 
		bisect.insort(self.lst, (y, ')', [f'{x}_{y}']), key=lambda i: i[0]) 

	def reduce(self):
		new_lst = []
		bucket = []
		
		for item in self.lst:
			if len(bucket) == 0:
				bucket.append(item)
			
			elif bucket[0][1] == item[1]:
				if item[1] == "(":
					bucket[0] = (bucket[0][0], '(', bucket[0][2] + item[2])
				else:
					bucket[0] = (item[0], ')', bucket[0][2] + item[2] )
			
			elif item[1] == ')' and (item[2][0] in bucket[0][2]):
				if len(bucket[0][2]) > 1:
					bucket[0][2].remove(item[2][0])
				else:
					new_lst.append((bucket[0][0], item[0]))
					bucket = []					
			else:
				print(f'{new_lst} | {bucket} | {item}')
				print("should never happen")
		
		self.lst = new_lst

	def check(self, i):
		for x,y in self.lst:
			if x <= i and i <= y:
				return True
		return False

r = range_checker(ranges)
r.reduce()

print(sum([1 if r.check(ing) else 0 for ing in ingred]))
