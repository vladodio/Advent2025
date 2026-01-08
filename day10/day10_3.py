from scipy.optimize import linprog


ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		line = line.strip().split(" ")
		ary.append([line[0], [l[1:-1].split(",") for l in line[1:-1]], line[-1]])

def elem_to_lst(elem,l):
	elem = [int(i) for i in elem]
	lst = []
	for i in range(l):
		if i in elem:
			lst.append(1)
		else:
			lst.append(0)
	return lst

def solve(avail, goal, num_of_vecs):
	c = [1]*num_of_vecs # MIN x_1 + x_2 + ... + x_n
	A = avail
	b = goal
	res = linprog(c, A_eq=A, b_eq=b, integrality=1)
	return res

tot = 0

for machine in ary:	
	goal = [(0 if i == '.' else 1) for i in machine[0][1:-1] ]
	avail = list(map(lambda x: elem_to_lst(x, len(goal)), machine[1]))
	avail = list(map(list, zip(*avail))) # transpose

	num_of_vecs = len(avail[0])

	print(solve(avail, goal, num_of_vecs))



print(tot)
