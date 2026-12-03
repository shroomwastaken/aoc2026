import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [list(i.strip()) for i in f.readlines()]
	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	# yayy O(n^3)
	for row in range(len(data)):
		for col in range(len(data[row])):
			for side_len in range(1, len(data[row])-col):
				if len(data) - row <= side_len: break
				if data[row][col] == data[row][col+side_len] == data[row+side_len][col+side_len] == data[row+side_len][col] == '#':
					res += 1

	return res

def part2(data) -> int:
	res = 0

	# solve part 2
	# yayy O(n^4)
	for row in range(len(data)):
		for col in range(len(data[row])):
			for side_len in range(1, len(data[row])-col):
				if len(data) - row <= side_len: break
				for offset in range(0, side_len):
					if data[row][col+offset] == data[row+offset][col+side_len] == data[row+side_len][col+side_len-offset] == data[row+side_len-offset][col] == '#':
						res += 1

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")