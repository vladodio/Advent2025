ary = []
with open("./input.txt") as f:
	ary = [line.strip() for line in f.readlines()]


def process_next(lst, curr_beams):
	print(curr_beams)
	if len(lst) == 0:
		return 0
	
	new_beams = [0]*len(lst[0])
	head = lst[0]
	for poss_loc in range(len(curr_beams)):
		if head[poss_loc] == '^':
			new_beams[poss_loc+1] += curr_beams[poss_loc] 
			new_beams[poss_loc-1] += curr_beams[poss_loc] 
		else:
			new_beams[poss_loc] += curr_beams[poss_loc]

	if len(lst) == 1:
		return new_beams
	else:
		return process_next(lst[1:], new_beams)

curr_beams = [0]*len(ary[0])
curr_beams[ary[0].index('S')] = 1
#print(curr_beams)
r = process_next(ary, curr_beams)

print(sum(r))
