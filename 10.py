# 750305400 too high

import sys, time, math, collections as cl, functools as ft, itertools as it, heapq
from time import sleep
from pprint import pprint

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [tuple(region.split('\n')) for region in f.read().split('\n\n')]
	return data

UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3
DIRS = (UP, DOWN, LEFT, RIGHT)
DRDC = ((-1, 0), (1, 0), (0, -1), (0, 1))

def neighbors(region, r, c): return [(r+dr, c+dc) for dr, dc in DRDC if region[r+dr][c+dc] != '#']

@ft.cache
def bfs(region, start, end):
	if region[start[0]][start[1]] == end: return [start]
	q = cl.deque()
	q.append((start, [start]))
	visited = set([start])
	while q:
		v, path = q.popleft()
		for neighbor in neighbors(region, v[0], v[1]):
			if neighbor in visited: continue
			new_path = path + [neighbor]
			if region[neighbor[0]][neighbor[1]] == end: return new_path
			visited.add(neighbor)
			q.append((neighbor, new_path))
	return None

def part1(data) -> int:
	res = 0

	# solve part 1
	tpls = []
	for region in range(len(data)):
		# robots are always on the second line
		robots = [(1, c) for c in range(len(data[region][0])) if data[region][1][c] == '@']
		tpls.append(sum([len(bfs(data[region], robots[r], 'S')) - 1 for r in range(len(robots))]))
	res = math.prod(tpls)

	return res

def a_star(region, starts, ends):
	# heuristic figured out with aid of reddit hint (https://www.reddit.com/r/adventofcode/s/CuJjBhAgiv)
	def heuristic(pos):
		return max([len(bfs(region, pos[i], 'S'))-1 for i in range(len(pos))])

	q = [(heuristic(starts), 0, starts, [starts])]
	best = {starts: 0}
	while q:
		_, g, pos, path = heapq.heappop(q)
		if g > best.get(pos, 9999999999999): continue
		if pos == ends: return path

		new_poss = set()
		for direction in [DOWN, RIGHT, LEFT, UP]:
			dr, dc = DRDC[direction]
			new_pos = tuple((r+dr, c+dc) if region[r+dr][c+dc] != '#' else (r, c) for r, c in pos)
			new_poss.add(new_pos)
		for new_pos in new_poss:
			if pos == new_pos: continue
			ng = g + 1
			if ng < best.get(new_pos, 999999999):
				best[new_pos] = ng
				heapq.heappush(q, (ng + heuristic(new_pos), ng, new_pos, path + [new_pos]))
	return None

def part2(data) -> int:
	res = 0

	# solve part 2
	tpls = []
	for region in range(len(data)):
		robots = [(1, c) for c in range(len(data[region][0])) if data[region][1][c] == '@']
		ends =   [(len(data[region])-2, c) for c in range(len(data[region][0])) if data[region][len(data[region])-2][c] == 'S']
		tpls.append(len(a_star(data[region], tuple(robots), tuple(ends))) - 1)
	res = math.prod(tpls)

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")