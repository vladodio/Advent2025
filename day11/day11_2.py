import functools

class connections():

	def __init__(self):
		self.links = dict()
		self.visited = set()

	def add(self, elem, cons):
		self.links[elem] = cons

		
	def count_paths(self, start='svr', end='out'):
		self._end = end
		locations = self.links[start]
		tot = 0
		for loc in locations:
			tot += self._rec_count_paths(loc,False,False)
		return tot

	@functools.cache
	def _rec_count_paths(self, location, fft_visited, dac_visited):
		if location == self._end:
			if fft_visited and dac_visited: 
				return 1
			else:
				return 0
		if location == 'out':
			return 0


		if location == 'fft':
			fft_visited = True
		if location == 'dac':
			dac_visited = True

		locations = self.links[location]
		tot = 0
		for loc in locations:
			tot += self._rec_count_paths(loc,fft_visited,dac_visited)
		return tot	

c = connections()

with open("./input.txt") as f:
	for line in f.readlines():
		line = line.strip().split(":")
		c.add(line[0], line[1].split(" ")[1:])

print(c.count_paths('svr', 'out'))