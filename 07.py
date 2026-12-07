#!/usr/bin/python3
from functools import partial

import aoc

DAY = '07'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]


def do_between(locations, s, e):
    start = locations[s]()
    end = locations[e]()
    return (start[0] + end[0]) // 2, (start[1] + end[1]) // 2


def do_from(locations, location_label, offset):
    start = locations[location_label]()
    return start[0] + offset[0], start[1] + offset[1]


# part 1
locations = dict()
for line in lines:
    if 'at' in line:
        parts = line.split()
        coords = [int(x) for x in parts[-1].split(",")]
        locations[parts[0]] = lambda coords=coords: coords
    elif 'between' in line:
        parts = line.split(' ')
        locations[parts[0]] = partial(do_between, locations, parts[-3], parts[-1])
    elif 'from' in line:
        parts = line.split(' ')
        locations[parts[0]] = partial(do_from, locations, parts[-1], [int(x) for x in parts[-3].split(",")])
print("Part 1 answer:", locations['SHOVEL']())

# part 2
part2_answer = 0
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
