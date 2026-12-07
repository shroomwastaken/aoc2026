import sys, time, math, collections as cl, functools as ft, itertools as it
import z3

POS = 1
DIFF = 2
BETWEEN = 3

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = dict()
		for l in f.readlines():
			s = l.strip().split(' ')
			target = s[0]
			if s[2][0] == 'a':
				kind = POS
				x = int(s[3].split(',')[0])
				y = int(s[3].split(',')[1])
				if target not in data.keys(): data[target] = [(kind, x, y)]
				else: data[target].append((kind, x, y))
			elif s[2][0] in ['+', '-']:
				kind = DIFF
				dx = int(s[2].split(',')[0])
				dy = int(s[2].split(',')[1])
				p  = s[4]
				if target not in data.keys(): data[target] = [(kind, dx, dy, p)]
				else: data[target].append((kind, dx, dy, p))
			else:
				kind = BETWEEN
				bx = s[3]
				by = s[5]
				if target not in data.keys(): data[target] = [(kind, bx, by)]
				else: data[target].append((kind, bx, by))

	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	required = {'SHOVEL'}
	prev, cur = 0, 1
	while prev != cur:
		for point in list(required):
			for entry in data[point]:
				if entry[0] == DIFF:
					required.add(entry[3])
				elif entry[0] == BETWEEN:
					required.add(entry[1])
					required.add(entry[2])
		prev = cur
		cur = len(required)

	coords = dict()
	while len(required) != 0:
		for point in list(required):
			for entry in data[point]:
				if entry[0] == POS:
					coords[point] = (entry[1], entry[2])
					required.remove(point)
				elif entry[0] == DIFF:
					if entry[3] not in coords.keys(): continue
					coords[point] = (coords[entry[3]][0]+entry[1], coords[entry[3]][1]+entry[2])
					required.remove(point)
				else:
					if entry[1] not in coords.keys() or entry[2] not in coords.keys(): continue
					coords[point] = ((coords[entry[1]][0]+coords[entry[2]][0]) // 2, (coords[entry[1]][1]+coords[entry[2]][1]) // 2)
					required.remove(point)

	return coords['SHOVEL']

def part2(data) -> int:
	res = 0

	# solve part 2
	points = set()
	points |= set(data.keys())
	for i in list(points):
		for entry in data[i]:
			points |= set([x for x in entry if type(x) == str])

	entries = []
	for (key, entry_list) in data.items():
		for entry in entry_list:
			entries.append((key, *entry))

	vs = {point: (z3.Real(point+'x'), z3.Real(point+'y')) for point in points}
	s = z3.Solver()
	for entry in entries:
		if entry[1] == POS:
			s.add(vs[entry[0]][0] == entry[2])
			s.add(vs[entry[0]][1] == entry[3])
		if entry[1] == DIFF:
			s.add(vs[entry[0]][0] == vs[entry[4]][0] + entry[2])
			s.add(vs[entry[0]][1] == vs[entry[4]][1] + entry[3])
		if entry[1] == BETWEEN:
			s.add(vs[entry[0]][0] == 0.5 * (vs[entry[2]][0] + vs[entry[3]][0]))
			s.add(vs[entry[0]][1] == 0.5 * (vs[entry[2]][1] + vs[entry[3]][1]))
	if s.check() != z3.sat: return "unsolvable!"
	mdl = s.model()
	res = (mdl.evaluate(vs['X'][0]), mdl.evaluate(vs['X'][1]))

	# i could probably optimize this by only putting the strictly
	# required entries into the solver but i don't want to spend more time on this

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")