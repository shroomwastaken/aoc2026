import sys, time, math, collections as cl, functools as ft, itertools as it, operator

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [int(i) for i in f.readlines()]
	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	common = cl.Counter(data).most_common(3)
	res = ft.reduce(operator.mul, [i[0] for i in common])

	return res

def part2(data) -> int:
	res = 0

	# solve part 2
	common = list(cl.Counter(data).items())
	common.sort(key=lambda e: e[1])
	res = ft.reduce(operator.mul, [i[0] for i in common[:3]])

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")