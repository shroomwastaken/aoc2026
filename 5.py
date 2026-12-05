import sys, time, math, collections as cl, functools as ft, itertools as it

def collect_data(testing: bool):
	with open("ti.txt" if testing else "i.txt", "r") as f:
		data = f.readline().replace('[', '').replace(']', '').split(" ")
	return data

def part1(data) -> int:
	res = 0

	# solve part 1
	ress = set()
	for j in range(1, 4):
		prod = it.product(data, repeat=j)
		for seq in prod:
			num = 0
			for b in seq:
				if   b.isdigit(): num = num * 10 + int(b)
				elif b == "oct":  num = int(oct(num)[2:])
				elif b == "bksp": num = num // 10
				elif b[0] == "*": num = num * int(b[1])
				elif b[0] == "/": num = num // int(b[1])
				else:             num = int(str(num).replace(b[0], b[3]))
			ress.add(num)

	res = sum(ress)

	return res

def part2(data) -> int:
	res = 0

	# solve part 2
	ress = {0}
	prev = 0
	cur = 1
	apps  = [int(i)       for i in data if len(i) == 1]
	mults = [int(i[1])    for i in data if i[0] == '*']
	divs  = [int(i[1])    for i in data if i[0] == '/']
	chs   = [(i[0], i[3]) for i in data if len(i) > 1 and i[1] == '-']
	while (prev != cur):
		for num in list(ress):
			for app  in apps:  ress.add(num * 10 + app if (num * 10 + app) // 10000 == 0 else 0)
			for mult in mults: ress.add(num * mult     if (num * mult)     // 10000 == 0 else 0)
			for div  in divs:  ress.add(num // div)
			for ch   in chs:   ress.add(int(str(num).replace(ch[0], ch[1])))
			ress.add(int(oct(num)[2:]) if len(oct(num)[2:]) < 5 else 0)
			ress.add(num // 10)
		prev = cur
		cur = len(ress)
	res = sum(ress)

	return res

if __name__ == "__main__":
	data = collect_data("test" in sys.argv or "t" in sys.argv)
	for part, fn in (("part 1", part1), ("part 2", part2)):
		t0 = time.perf_counter()
		print(f"{part} solution: {fn(data)} ({(time.perf_counter() - t0)*1000:.3f}ms)")