ary = []
with open("./test.txt") as f:
	for line in f.readlines():
		ary.append([int(i) for i in line.strip().split(',')])


class board():

	def __init__(self, lst):
		self._build_interior(lst)


	def _build_interior(self, lst):
		first = lst[0]
		self.v_rules = []
		self.h_rules = []
		while len(lst) > 1: 		
			if lst[0][0] == lst[1][0]: # match on x, vertical line
				self.v_rules.append([lst[0][0],(lst[0][1], lst[1][1])])
			elif lst[0][1] == lst[0][1]: # match on y, horizontal line
				self.h_rules.append([lst[0][1],(lst[0][0], lst[1][0])])
			else: # should always match one
				print("BAD")
				exit()
			lst.pop(0)

			if lst[0][0] == first[0]: # match on x, vertical line
				self.v_rules.append([lst[0][0],(lst[0][1], first[1])])
			elif lst[0][1] == first[1]: # match on y, horizontal line
				self.h_rules.append([lst[0][1],(lst[0][0], first[0])])

	def check_inside(self, c1, c2):
		x,y = c1
		w,z = c2
		edges = [[],[]]
		if x == w: # implies width of 1
			edges[0].append( [(x,y),(w,z)] ) # vertical edges
			#edges[1] = # horizontal edges (None)

		elif y == z: # implies depth of 1
			#edges[0] =  # vertical edges (None)
			edges[1].append( [(x,y),(w,z)] ) # horizontal edges
		else:
			edges[0] = [ [(x,y),(x,z)], [(w,y),(w,z)] ]# vertical edges (None)
			edges[1] = [ [(x,y),(w,y)], [(x,z),(w,z)] ]# horizontal edges




	def _check_inside(self, corners):
		for c1 in corners:
			for c2 in corners:
				if c1 == c2:
					continue
				pass




def multy(n1,n2, interior):
	x,y = n1
	w,z = n2

	return (abs(x-w)+1)*(abs(y-z)+1)

m = 0
'''
for i in range(len(ary)):
	for j in range(len(ary)):
		if i == j:
			continue
		#print(ary[i],ary[j], multy(ary[i], ary[j]))
		m = max(m, multy(ary[i], ary[j]))
print(m)
'''

b = board(ary)
print(b.v_rules)