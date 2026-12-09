import sys, time, math, collections as cl, functools as ft, itertools as it
from copy import deepcopy

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [list(i.strip()) for i in f.readlines()]
	return data

def pos_factor(row, col): return 1 + row + col * 1000
def print_time(symbol, row, col): return {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}[symbol] * pos_factor(row, col)
def print_map(m): print(*["".join(i) for i in m], sep='\n')
def right(symbol): return symbol in ['-', 'F', 'L']
def left(symbol): return symbol in ['-', '7', 'J']
def up(symbol): return symbol in ['|', 'J', 'L']
def down(symbol): return symbol in ['|', 'F', '7']

def part1(data) -> int:
	res = 0

	# solve part 1
	m = deepcopy(data)
	h, w = len(m), len(m[0])
	#m[0][0] = 'F'
	#m[0][w-1] = '7'
	#m[h-1][w-1] = 'J'
	#m[h-1][0] = 'L'
	prev, cur = 0, 1

	print_map(m)

	while prev != cur:
		added = 0
		for row in range(h):
			for col in range(w):
				if m[row][col] != '.': continue
				# c_tile-in-relation-to-current-tile
				c_up    = False if row == 0   else down(m[row-1][col])
				c_down  = False if row == h-1 else up(m[row+1][col])
				c_left  = False if col == 0   else right(m[row][col-1])
				c_right = False if col == w-1 else left(m[row][col+1])
				# if (row == 0 and col == 1): print(c_up, c_down, c_left, c_right)
				conns = sum([c_up, c_down, c_left, c_right])
				if conns > 2: continue
				if conns < 2:
					c_up    = c_up    or (False if row == 0   else m[row-1][col] == '.')
					c_down  = c_down  or (False if row == h-1 else m[row+1][col] == '.')
					c_left  = c_left  or (False if col == 0   else m[row][col-1] == '.')
					c_right = c_right or (False if col == w-1 else m[row][col+1] == '.')
				conns = sum([c_up, c_down, c_left, c_right])
				if conns > 2: continue
				if   c_up   and c_down:  m[row][col] = '|'
				elif c_up   and c_left:  m[row][col] = 'J'
				elif c_down and c_left:  m[row][col] = '7'
				elif c_up   and c_right: m[row][col] = 'L'
				elif c_down and c_right: m[row][col] = 'F'
				elif c_left and c_right: m[row][col] = '-'
				added += 1
		prev = cur
		cur = added

	print('\n\n')
	print_map(m)

	for row in range(h):
		for col in range(w):
			res += print_time(m[row][col], row, col)

	return res

def part2(data) -> int:
	res = 0

	# solve part 2

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")