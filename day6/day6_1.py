ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary.append(" ".join(line.split()).strip().split())
ary = [[ary[j][i] for j in range(len(ary))] for i in range(len(ary[0]))]
print(ary)

def process_line(line):
	if (line[-1] == '+'):
		s = 0
		for i in line[:-1]:
			s += int(i)
		return s

	elif (line[-1] == '*'):
		s = 1
		for i in line[:-1]:
			s *= int(i)
		return s 
s = 0
for line in ary:
	s += process_line(line)
print(s)