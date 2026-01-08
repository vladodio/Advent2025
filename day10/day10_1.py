ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		line = line.strip().split(" ")
		ary.append([line[0], [l[1:-1].split(",") for l in line[1:-1]], line[-1]])

def elem_to_bitstr(elem,l):
	elem = [int(i) for i in elem]
	out_str = ''
	for i in range(l):
		if i in elem:
			out_str += '1'
		else:
			out_str += '0'
	return out_str

def find_min(goal, buttons):
	if goal == 0:
		return 0

	counter = 1
	pos = buttons
	while not (goal in pos):
		new_pos = set()
		for n1 in pos:
			for n2 in buttons:
				new_pos.add(n2 ^ n1)
		pos = pos.union(new_pos)
		counter += 1 
	return counter

tot = 0
for machine in ary:
	goal = [('0' if i == '.' else '1') for i in machine[0][1:-1] ]
	size = len(goal)
	
	goal = int(''.join(goal),2)
	avail = set(map(lambda x: int(elem_to_bitstr(x, size),2), machine[1]))

	counter = find_min(goal, avail)

	tot += counter

print(tot)