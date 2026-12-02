import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = f.readlines()[0].strip()
	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	for c in data:
		toadd = "roygbv".index(c) - res % 6
		if toadd <= 0: toadd += 6
		res += toadd

	return res

def part2(data) -> int:
	res = 0

	# solve part 2
	counts = [data.count(i) for i in "roygbv"]
	res += 6 * counts[0]
	for i in range(5, 0, -1):
		if counts[i] != 0: res += 5 + 6 * (counts[i] - 1)
		elif counts[i] == 0 and i != 1 and counts[i - 1] != 0: res -= 1

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")