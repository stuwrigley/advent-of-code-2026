#!/usr/bin/python3
from collections import defaultdict, deque
from math import sqrt

import aoc

DAY = '06'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

vertices = defaultdict(set)

for line in lines:
    start, ends = line.split('-')
    start = int(start)
    ends = [int(x) for x in ends.split(',')]
    for end in ends:
        vertices[start].add(end)
        vertices[end].add(start)

# part 1

corners = []
for vertex in vertices:
    if len(vertices[vertex]) == 2:
        corners.append(vertex)


def distance(start, end):
    dist = {start: 0}
    q = deque()
    q.append(start)
    while q:
        current_vertex = q.popleft()
        for next_vertex in vertices[current_vertex]:
            if next_vertex in dist:
                continue
            dist[next_vertex] = dist[current_vertex] + 1
            if next_vertex == end:
                return dist[next_vertex]
            q.append(next_vertex)


width = int(sqrt(len(vertices)))
corner_to_centre_distance = width - 1
for vertex in vertices:
    if all(distance(vertex, corner) == corner_to_centre_distance for corner in corners):
        print("Part 1 answer:", vertex)
        break

# part 2

x1, y1 = 47, 30
x2, y2, = 29, 59
x3, y3 = 56, 35

part2_answer = 0
print("Part 2 answer:", part2_answer)

aoc.display_stopwatch()
