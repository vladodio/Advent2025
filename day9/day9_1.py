ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary.append([int(i) for i in line.strip().split(',')])

def multy(n1,n2):
	x,y = n1
	w,z = n2

	return (abs(x-w)+1)*(abs(y-z)+1)

m = 0
for i in range(len(ary)):
	for j in range(len(ary)):
		if i == j:
			continue
		#print(ary[i],ary[j], multy(ary[i], ary[j]))
		m = max(m, multy(ary[i], ary[j]))
print(m)