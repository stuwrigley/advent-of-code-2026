#!/usr/bin/python3
import aoc

DAY = '08'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

char_seq = lines[0].split(" ")[1]
password_start = int(lines[1].split(" ")[2])
password_length = int(lines[2].split(" ")[2])

# part 1
step = 0
while len(char_seq) < password_start + password_length:
    char_seq = char_seq + char_seq[step:step * 2 + 1][::-1]
    step += 1
part1_answer = char_seq[password_start - 1:password_start + password_length - 1]
print("Part 1 answer:", part1_answer)

# part 2
password_start = password_start + 100000000000000
part2_answer = 0
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
