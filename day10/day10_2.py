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

def solve(avail, voltage, num_of_vecs):
	c = [1]*num_of_vecs # MIN x_1 + x_2 + ... + x_n
	A = avail
	b = voltage

	res = linprog(c, A_eq=A, b_eq=b, integrality=1)
	return sum(res.x)

tot = 0
for machine in ary:	
	voltage = list(int(i) for i in machine[2][1:-1].split(","))
	avail = list(map(lambda x: elem_to_lst(x, len(voltage)), machine[1]))
	num_of_vecs = len(avail)
	avail = list(map(list, zip(*avail)))
	#print(avail, voltage)
	tot += solve(avail, voltage, num_of_vecs)
	


print(tot)
