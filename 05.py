#!/usr/bin/python3
import aoc
import collections

DAY = '05'
TEST = False

aoc.display_header(DAY, TEST)

input_filename = aoc.get_input_filename(DAY, TEST)
with open(input_filename) as f:
    lines = [line.rstrip() for line in f]

buttons = [x[1:-1] for x in lines[0].split(' ')]


def process_button(num, button):
    if button == 'bksp':
        if num < 10:
            num = 0
        else:
            num = int(str(num)[:-1])
    elif button == 'oct':
        num = int(oct(num)[2:])
    elif '*' in button:
        num = num * int(button[1:])
    elif '/' in button:
        num = int(num / int(button[1:]))
    elif '->' in button:
        num = int(str(num).replace(button[0], button[3]))
    else:  # [A]
        if num == 0:
            num = int(button)
        else:
            num = int(str(num) + button)
    return num


def process_button_sequence(button_sequence):
    num = 0
    for button in button_sequence:
        num = process_button(num, button)
    return num


def process_button_sequence_pt2(button_sequence):
    num = 0
    for button in button_sequence:
        num = process_button_pt2(num, button)
    return num


def process_button_pt2(num, button):
    new_num = process_button(num, button)
    if new_num > 9999:
        return num
    else:
        return new_num


# part 1
part1_answer = 0
possible_numbers = []
for button in buttons:
    num = 0
    num = process_button(num, button)
    possible_numbers.append(num)
    for button in buttons:
        num2 = num
        num2 = process_button(num2, button)
        possible_numbers.append(num2)
        for button in buttons:
            num3 = num2
            num3 = process_button(num3, button)
            possible_numbers.append(num3)

part1_answer = sum(set(possible_numbers))
print("Part 1 answer:", part1_answer)

# part 2
seen = {0}
q = collections.deque([0])
while q:
    num = q.popleft()
    for button in buttons:
        new_num = process_button_pt2(num, button)
        if new_num not in seen:
            seen.add(new_num)
            q.append(new_num)
print("Part 2 answer:", sum(seen))

aoc.display_stopwatch()
