import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [(
					int(l.split()[2]) if l.split()[2] != 'acc' else l.split()[2],
					l.split()[3],
					int(l.split()[4]) if l.split()[4] != 'acc' else l.split()[4],
					l.split()[7] if len(l.split()) > 5 else 0,
					int(l.split()[8]) if len(l.split()) > 5 else 0 # check by the less-than or more-than sign because this can also just be zero
				) for l in f.readlines()]
	return data

def part1(data) -> int:
	res = 2026

	# solve part 1
	for instr in data:
		operand1 = instr[0] if type(instr[0]) == int else res
		operation = instr[1]
		operand2 = instr[2] if type(instr[2]) == int else res
		cond = ((res > instr[4]) if instr[3] == '>' else (res < instr[4])) if instr[3] != 0 else True
		if cond: res = (operand1 + operand2) if operation == '+' else (operand1 - operand2)

	return res

def intersect(i1, i2):
	start = max(i1[0], i2[0])
	end = min(i1[1], i2[1])
	if start <= end: return (start, end)
	return None

def merge(intervals):
	if not intervals: return []
	out = [list(intervals[0])]
	for a, b in intervals[1:]:
		if a <= out[-1][1] + 1: out[-1][1] = max(out[-1][1], b)
		else: out.append([a, b])
	return [tuple(x) for x in out]

def part2(data) -> int:
	res = 0

	# solve part 2
	intervals = [(2026, 2026)]
	for i in range(len(data)-1, -1, -1):
		pre = []
		for interval in intervals:
			instr = data[i]
			n = instr[0] if type(instr[2]) == str else instr[2]
			inverted = (interval[0]-n, interval[1]-n) if instr[1] == '+' else (interval[0]+n, interval[1]-n)
			if type(instr[2]) == str and instr[1] == '-':
				inverted = (-n-interval[1], -n-interval[0]) if instr[1] == '+' else (n-interval[1], n-interval[0])
			if instr[3] == 0: pre.append(inverted)
			else:
				if instr[3] == '<':
					bad = intersect((interval[0], interval[1]), (instr[4], math.inf))
					if bad != None: pre.append(bad)
					nu = intersect(inverted, (-math.inf, instr[4]-1))
					if nu != None: pre.append(nu)
				if instr[3] == '>':
					bad = intersect((interval[0], interval[1]), (-math.inf, instr[4]))
					if bad != None: pre.append(bad)
					nu = intersect(inverted, (instr[4]+1, math.inf))
					if nu != None: pre.append(nu)
		pre.sort()
		intervals = merge(pre)
	res = sum(b-a+1 for a, b in intervals)
	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")