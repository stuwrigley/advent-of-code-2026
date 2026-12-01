#!/usr/bin/python3
import aoc
from collections import Counter

DAY = '01'
TEST = False

input_filename = aoc.get_input_filename(DAY, TEST)
aoc.display_header(DAY, TEST)

with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

list_in_order = Counter(lines).most_common()

# part 1
part1_answer = int(list_in_order[0][0]) * int(list_in_order[1][0]) * int(list_in_order[2][0])
print("Part 1 answer:", part1_answer)

# part 2
part2_answer = int(list_in_order[-1][0]) * int(list_in_order[-2][0]) * int(list_in_order[-3][0])
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
