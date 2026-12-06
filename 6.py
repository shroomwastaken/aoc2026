import sys, time, math, collections as cl, functools as ft, itertools as it, heapq

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [(int(i.split("-")[0]), tuple(int(x) for x in i.split("-")[1].split(","))) for i in f.readlines()]
	return data

def bfs(graph, start, end):
	if start == end: return [start]
	queue = cl.deque([(start, [start])])
	visited = set()
	visited.add(start)
	while queue:
		v, path = queue.popleft()
		for neighbor in graph[v]:
			if neighbor not in visited:
				new_path = path + [neighbor]
				if neighbor == end: return new_path
				visited.add(neighbor)
				queue.append((neighbor, new_path))
	return None

def part1(data) -> int:
	res = 0

	# solve part 1
	conns = dict()
	for i in data:
		if i[0] not in conns.keys(): conns[i[0]] = set(i[1])
		else: conns[i[0]] |= set(i[1])
		for c in i[1]:
			if c not in conns.keys(): conns[c] = {i[0]}
			else: conns[c].add(i[0])

	for l in conns.keys():
		if len({len(bfs(conns, l, corner)) for corner in [c for c in conns.keys() if len(conns[c]) == 2]}) == 1:
			res = l
			break

	return res

def part2(data) -> int:
	res = 0

	# solve part 2

	# this one i did manually:
	# 1) visualize the graph using graphviz ('neato' layout engine)
	# 2) find veritces 1, 2, 3, and 2026 on the graph and get their (row, column) coordinates
	# 3) figure out the transformation that was applied to 1 2 and 3 (solve matrix equation)
	# 4) apply that transformation to 2026
	"""
	for c in data:
		for g in c[1]:
			print(f"v{[0, 'one', 'two', 'three'][c[0]] if c[0] < 4 else c[0]} -- v{[0, 'one', 'two', 'three'][g] if g < 4 else g}")
	"""

	return "(manual solution with graphviz)"

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")