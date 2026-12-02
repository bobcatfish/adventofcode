#!/usr/bin/env python3

from collections import defaultdict

if __name__ == "__main__":
    ids = defaultdict(int)
    with open("input.txt") as f:
        for line in f.readlines():
            ids[int(line)] += 1
    def biggest(item):
        return item[1]
    sorted = sorted(ids.items(), key=biggest)

    print("part 1:")
    print(sorted[-1][0], sorted[-2][0], sorted[-3][0])
    print(sorted[-1][0] * sorted[-2][0] * sorted[-3][0])

    print("part 2:")
    print(sorted[0][0], sorted[1][0], sorted[2][0])
    print(sorted[0][0] * sorted[1][0] * sorted[2][0])


