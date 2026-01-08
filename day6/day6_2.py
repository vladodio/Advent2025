ary = []
with open("./input.txt") as f:
	for line in f.readlines():
		ary.append(list(line.replace('\n', ' ')))
print(ary)

tot = 0
temp_str = ''
for j in reversed(range(len(ary[0]))):
		for i in range(len(ary)):
			try:
				temp_str += ary[i][j]
			except IndexError:
				pass
		temp_str += ' '
		if '+' in temp_str or '*' in temp_str:
			str_lst = list(' '.join(temp_str.split()))
			sign = str_lst.pop()
			s = ''.join(str_lst)
			s = s.split(" ")
			if sign == '+':
				temp = 0
				for item in s:
					if item == '':
						continue
					temp += int(item)
				tot += temp
			elif sign == '*':
				temp = 1
				for item in s:
					if item == '':
						continue
					temp *= int(item)
				tot += temp
			else:
				print("problem")
			print(s)



			temp_str = ""

print(tot)