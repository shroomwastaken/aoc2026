import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		ls = f.readlines()
		data = (ls[0].strip().split()[-1], int(ls[1].strip().split()[-1]), int(ls[2].strip().split()[-1]))
	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	password = data[0]
	step = 1
	while len(password) < data[1]+data[2]:
		password += password[step-1:2*step-1][::-1]
		step += 1
	res = password[data[1]-1:data[1]+data[2]-1]

	return res

def part2(data) -> int:
	res = 0

	# solve part 2

	# how many steps (n) would it take to reach this length
	# length = n*(n-1) / 2 = 0.5*n^2 - 0.5n;
	# 0.5*n^2 - 0.5n - length = 0
	# n^2 - n - 2 * length = 0
	# D = 1 - 4 * 2 * length = 1 + 8 * length
	# n1 = (clearly negative)
	# n2 = (1 + sqrt(D)) / 2

	total_steps = math.ceil((1 + (1 + 8 * (data[1] + 100000000000000 + data[2])) ** 0.5) / 2)
	# length of the string after total_steps steps
	presumed_length = len(data[0]) + (total_steps * (total_steps - 1)) // 2
	p_start = (data[1] + 100000000000000) - (presumed_length - total_steps)

	# build just enough of the string to get the total_stepsth step
	password = data[0]
	step = 1
	while len(password) < 2 * total_steps:
		password += password[step-1:2*step-1][::-1]
		step += 1
	res = password[total_steps-1:2*total_steps-1][::-1][p_start:p_start+data[2]]

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")