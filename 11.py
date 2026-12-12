#!/usr/bin/python3
import aoc

DAY = '11'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

# part 1
acc = 2026
for line in lines:
    parts = line.split('if')
    if len(parts) == 1 or eval(parts[1]):
        acc = eval(parts[0].split('=')[1])
print("Part 1 answer:", acc)

# part 2
part2_answer = 0
for acc in range(-10000000,10000000): # ... the brute force (dumb) way...
    for line in lines:
        parts = line.split('if')
        if len(parts) == 1 or eval(parts[1]):
            acc = eval(parts[0].split('=')[1])
    if acc==2026:
        part2_answer += 1
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
