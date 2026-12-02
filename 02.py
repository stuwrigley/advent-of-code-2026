#!/usr/bin/python3
import aoc

DAY = '02'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]
program = list(lines[0])

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']


def distance_between(start, end):
    start_pos = waypoints.index(start)
    end_pos = waypoints.index(end)
    if start_pos < end_pos:
        return end_pos - start_pos
    else:
        return len(waypoints) - (start_pos - end_pos)


def furthest_waypoints(start):
    w = waypoints.copy()
    w.reverse()
    return w[w.index(start):] + w[:w.index(start)]


def distance(program):
    dist = 0
    previous = 'r'
    for prog_pos in range(len(program)):
        dist += distance_between(previous, program[prog_pos])
        previous = program[prog_pos]
    return dist


# part 1
print("Part 1 answer:", distance(program))

# part 2
previous = 'r'
new_program = []
while len(program) > 0:
    furthest_steps = furthest_waypoints(previous)
    for furthest_step in furthest_steps:
        if furthest_step in program:
            while furthest_step in program:
                new_program.append(furthest_step)
                program.remove(furthest_step)
                previous = furthest_step
            break

print("Part 2 answer:", distance(new_program))

aoc.display_stopwatch()
