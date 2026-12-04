import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = [i.strip() for i in f.readlines()]
	return data

def test_instr(code, instr):
	if instr == "": return False
	test = ""
	for i in range(len(code)): test += instr[i % len(instr)]
	return all([code[i] == test[i] or code[i] == '?' for i in range(len(code))])

BAD = 9999999999

def part1_recur(code, instr):
	if test_instr(code, instr): return len(instr)
	if any([code[i] != '?' and instr[i] != code[i] for i in range(len(instr))]): return BAD
	if len(instr) == len(code): return BAD

	if code[len(instr)] == '?' or instr == "":
		return min([part1_recur(code, instr+i) for i in set(code) if i != '?'])

	return part1_recur(code, instr+code[len(instr)])

def part1(data) -> int:
	res = 0

	# solve part 1
	for code in range(len(data)):
		if len(set(data[code])) == 1 or (len(set(data[code])) == 2 and '?' in data[code]):
			res += 1
			continue
		res += part1_recur(data[code], "")

	return res

def part2(data) -> int:
	res = 0

	# solve part 2
	s = "".join(data)
	for l in range(6, len(s)):
		instr = '?' * l
		bad = False
		for i in range(0, (len(s) // l) + 1):
			block = s[i*l:(i+1)*l]
			for c in range(len(block)):
				if instr[c] == '?' and block[c] != '?':
					instr = instr[:c] + block[c] + instr[c+1:]
				elif block[c] != '?' and instr[c] != block[c]:
					bad = True
					break
			if bad: break
		if not bad:
			res = l
			break

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")