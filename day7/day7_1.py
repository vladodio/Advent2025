ary = []
with open("./input.txt") as f:
	ary = [line.strip() for line in f.readlines()]


def process_next(lst, curr_beams):
	if len(lst) == 0:
		return 0
	
	new_beams = set()
	splits = 0
	head = lst[0]
	for beam_location in curr_beams:
		if head[beam_location] == '^':
			new_beams.add(beam_location+1)
			new_beams.add(beam_location-1)
			splits += 1
		else:
			new_beams.add(beam_location) # continue beam
	# filter out out of bounds beams.
	new_beams = set(filter(lambda x: (x >= 0 and x < len(head)), new_beams))

	if len(lst) == 1:
		return splits
	else:
		return splits + process_next(lst[1:], new_beams)

curr_beams = set([ary[0].index('S')])
print(process_next(ary, curr_beams))
