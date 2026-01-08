ary = []
with open("./input.txt") as f:
	ary = [list(map(int, line.split('-'))) for line in f.readline().split(",")]


def find_next(n):
	s = str(n)
	if len(s) % 2 == 1:
		s = '1' + '0'*len(s)
	
	front = int(s[:len(s)//2])
	back = int(s[len(s)//2:])

	if back > front:
		front += 1

	return int(str(front)+str(front))

	

def check_range(x, y):
	n = find_next(x)
	found = []
	while n <= y:
		found.append(n)
		n = find_next(n+1)
	return found

s = 0
for x,y in ary:
	s += sum(check_range(x,y))

print(s)