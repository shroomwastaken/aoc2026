# aoc2026
my solutions for advent of code 2026 puzzles in python (3.14.7 because that's the version i just so happened to have installed)

## running
have your input in i.txt (or test input in ti.txt)

`python X.py` or `python X.py test` where X is the day number

## time taken

| day | part 1   | part 2   | note |
|-----|----------|----------|------|
| 1   | 01:07:28 | 01:18:43 | missed my alarm :( |
| 2   | 00:12:49 | 00:32:24 | didn't miss my alarm :) |
| 3   | 00:06:22 | 00:12:44 | it's not a good solution but it works |
| 4   | 01:49:46 | 03:21:09 | missed my alarm :( really difficult part 2 |
| 5   | 01:28:17 | 01:51:37 | i think i might be illiterate |
| 6   | 01:03:54 | 03:49:48 | insane difficulty spike |
| 7   | 03:57:23 | 15:36:42 | yay matrix equations |
| 8   | 03:15:10 | 04:37:30 | missed alarm, cool part 2 solution |
| 9   | 03:19:39 | -------- | gave up on part 2 for now :( |
| 10  | 03:03:14 | 06:55:18 | new algorithm acquired |
| 11  | 00:45:46 | 11:06:44 | shoulda downloaded more ram |
| 12  |          |          | |

## additional notes

### day 6
part 2 solved using graphviz ('neato' layout engine) to visualize the grid and manually find the coordinates of the vertices
and the transformation that was applied to them

### day 7
part 2 solved using z3 (first time ever using it, love that the python bindings are very easy to use)

i didn't want to code a matrix equation solver again after last year's experience

### day 9
i technically had a working solution for part 2 but it would take ages to run and im not about to wait around that long

will come back to this one after all the others but i'm honestly not sure if i can solve it properly myself
even after reading about other people's solutions on reddit

### day 10
for part 2 i initially used bfs (a solution which used up all of my available ram and then died)

then i went and read a hint on the aoc subreddit (https://www.reddit.com/r/adventofcode/s/CuJjBhAgiv) and switched the algo to a*

### day 11
part 2 solution logic taken from the subreddit
(i knew it existed but had to google to learn what it actually did)