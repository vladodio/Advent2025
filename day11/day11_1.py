class connections():

	def __init__(self):
		self.links = dict()

	def add(self, elem, cons):
		self.links[elem] = cons

	def count_paths(self):
		locations = self.links['you']
		tot = 0
		for loc in locations:
			tot += self._rec_count_paths(loc)
		return tot

	def _rec_count_paths(self, location):
		if location == "out":
			return 1
		locations = self.links[location]
		tot = 0
		for loc in locations:
			tot += self._rec_count_paths(loc)
		return tot	

c = connections()

with open("./input.txt") as f:
	for line in f.readlines():
		line = line.strip().split(":")
		c.add(line[0], line[1].split(" ")[1:])

print(c.count_paths())


