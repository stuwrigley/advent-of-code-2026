#!/usr/bin/python3
import aoc

DAY = '04'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]


def smallest_window(barcode):
    for window_size in range(1, len(barcode)):
        for slice_start in range(window_size):
            slice_set = set(barcode[slice_start::window_size])
            if '?' in slice_set:
                slice_set.remove('?')
            if len(slice_set) >= 2:
                break
        else:
            return window_size
    else:
        return len(barcode)


# part 1
part1_answer = 0
for barcode in lines:
    part1_answer += smallest_window(barcode)
print("Part 1 answer:", part1_answer)

# part 2
part2_answer = smallest_window(''.join(lines))
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
