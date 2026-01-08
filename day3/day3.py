ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary.append([int(i) for i in line.strip()])

''' part 1
def return_optimal(line):
	line=line.strip()
	m = [0, 0]
	for i in range(len(line)-1):
		if int(line[i]) > m[0]:
			m[0] = int(line[i])
			m[1] = i

	m2 = 0
	for i in range(m[1]+1, len(line)):
		if int(line[i]) > m2:
			m2 = int(line[i])

	return 10*m[0] + m2

s = 0
for line in ary:
	print(return_optimal(line))
	s += return_optimal(line)

print(s)
'''

# part 2
def find_opt(lst, unfound):
	#print(lst, unfound)
	# base case
	if unfound == 0:
		return []

	# account for character being found
	unfound -= 1

	m = [0, 0]
	for i in range(len(lst)-unfound):
		if lst[i] > m[0]:
			m[0] = lst[i]
			m[1] = i

	# return what was found + greedy next portion
	return [m[0]] + find_opt(lst[(m[1]+1):], unfound)


s = 0
for line in ary:
	n = (find_opt(line, 12))
	print(n)
	s += int(''.join([str(i) for i in n] ))
print(s)

