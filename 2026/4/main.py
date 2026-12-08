#!/usr/bin/env python3

from itertools import batched


def consistent(chunks):
    pattern = list('?' * len(chunks[0]))
    for i in range(0, len(chunks[0])):
        for chunk in chunks:
            if i >= len(chunk):
                continue
            elif chunk[i] != '?' and pattern[i] == '?':
                pattern[i] = chunk[i]
            elif chunk[i] != '?' and pattern[i] != chunk[i]:
                return ""
    return str(pattern)


def get_instr(pattern):
    for i in range(0, len(pattern) - 1):
        window = i + 1
        chunks = list(batched(pattern, window))
        matching_pattern = consistent(chunks)
        if matching_pattern != "":
            return window
    return len(pattern)


if __name__ == "__main__":
    patterns = []
    with open("input.txt") as f:
        for line in f.readlines():
            patterns.append(line.strip())

    instrs = []
    for pattern in patterns:
        instr = get_instr(pattern)
        instrs.append(instr)

    print(sum(instrs))

    big_instr = "".join(patterns)
    print(get_instr(big_instr))


