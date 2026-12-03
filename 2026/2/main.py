#!/usr/bin/env python3

from collections import defaultdict

pattern_list = [
    ('r', 1),
    ('o', 2),
    ('y', 3),
    ('g', 4),
    ('b', 5),
    ('v', 6),
]
pattern = dict(pattern_list)


def measure_dist(start, end):
    diff = (pattern[end] - pattern[start])
    if diff < 0:
        diff = diff + len(pattern)
    return diff if diff != 0 else len(pattern)


def do_it(program):
    curr = 'r'
    dist = 0
    for instr in program:
        dist += measure_dist(curr, instr)
        curr = instr
    print(dist)


def get_counts(program):
    counts = defaultdict(int)
    for instr in program:
        counts[instr] += 1
    return counts


def get_prefs():
    prefs = {}
    for i, p in enumerate(pattern):
        p_prefs = []
        offset = 0
        while offset > 0 - len(pattern):
            index = (i + offset) % len(pattern)
            p_prefs.append(pattern_list[index][0])
            offset -= 1
        prefs[p] = p_prefs
    return prefs


def some_left(counts):
    for _, count in counts.items():
        if count > 0:
            return True
    return False


def get_maximum_program(program):
    counts = get_counts(program)
    prefs = get_prefs()

    dist = 0
    curr = 'r'
    new_program = ""
    while some_left(counts):
        p_prefs = prefs[curr]
        for pp in p_prefs:
            if counts[pp] > 0:
                new_program += pp
                counts[pp] -= 1
                break
    return new_program


if __name__ == "__main__":
    program = []
    with open("input.txt") as f:
        for program in f.readlines():
            program = program.strip()

            print("part 1:")
            do_it(program)

            print("part 2:")
            new_program = get_maximum_program(program)
            do_it(new_program)
