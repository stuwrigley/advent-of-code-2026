#!/usr/bin/python3
import aoc

DAY = '03'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

num_cols = len(lines[0])
num_rows = len(lines)

# part 1
part1_answer = 0

for line in range(num_rows):
    for col in range(num_cols):
        if lines[line][col] == '#':
            for square_size in range(1, min(num_rows - line, num_cols - col)):
                if lines[line + square_size][col] == '#' and lines[line][col + square_size] == '#' and lines[line + square_size][col + square_size] == '#':
                    part1_answer += 1

print("Part 1 answer:", part1_answer)

# part 2
part2_answer = 0


def check_limits(row, col, size, rotation):
    return row + size - rotation >= 0 and col - rotation >= 0 and row + rotation < num_rows and col + size - rotation >= 0 and col + size - rotation < num_cols and row + size < num_rows and col + size - rotation * 2 >= 0 and col + size - rotation * 2 < num_cols


def valid_square(row, col, size, rotation):
    return check_limits(row, col, size, rotation) and \
        lines[line + size - rotation][col - rotation] == '#' and \
        lines[line + rotation][col + size - rotation] == '#' and \
        lines[line + size][col + size - rotation * 2] == '#'


for line in range(num_rows):
    for col in range(num_cols):
        if lines[line][col] == '#':
            for square_size in range(1, num_cols):
                for rotation in range(square_size):
                    part2_answer += valid_square(line, col, square_size, rotation)

print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
