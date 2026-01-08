ary = []
with open("./Day1.txt") as f:
	ary = f.readlines()

pos = 50
counter = 0

for line in ary:
	elem = int(line[1:])
	for i in range(elem):
		pos = (pos + (-1 if line[0] == 'L' else 1)) % 100
		counter += 1 if pos == 0 else 0
	#print(counter, pos, elem)

print(counter)

