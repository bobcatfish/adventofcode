#!/usr/bin/env python3


from collections import namedtuple


class Square:
    def __init__(self, points):
        self.points = points

    def __eq__(self, other):
        return sorted(self.points) == sorted(other.points)

    def __hash__(self):
        return hash(tuple(sorted(self.points)))


Point = namedtuple("Point", ["y", "x"])


def square_next(p, size):
    yield Point(p.y, p.x+size)
    yield Point(p.y+size, p.x)
    yield Point(p.y+size, p.x+size)


def count_squares(m, trees):
    square_count = 0
    for p in trees:
        for x in range(p.x+1, len(m)):
            size = x - p.x
            found = True
            for square_p in square_next(p, size):
                if square_p not in trees:
                    found = False
                    break
            if found:
                square_count += 1
    return square_count


def rotated_square(p1, p2):
    x_delta = p2.x - p1.x
    y_delta = p2.y - p1.y

    points1 = [Point(x=p1.x - y_delta, y=p1.y + x_delta),
               Point(x=p2.x - y_delta, y=p2.y + x_delta)]
    points2 = [Point(x=p1.x + y_delta, y=p1.y - x_delta),
               Point(x=p2.x + y_delta, y=p2.y - x_delta)]

    return Square(tuple([p1, p2] + points1)), Square(tuple([p1, p2] + points2))


def count_rot_squares(m, trees):
    square_count = 0
    seen = set()
    for p in trees:
        for pp in trees:
            if p == pp:
                continue
            squares = rotated_square(p, pp)
            for square in squares:
                if square not in seen and square.points[2] in trees and square.points[3] in trees:
                    square_count += 1
                    seen.add(square)
                    break
    return square_count


if __name__ == "__main__":
    trees = set()
    m = []
    width, height = 0, 0
    with open("input.txt") as f:
        for line in f.readlines():
            m.append(line.strip())

    for y, row in enumerate(m):
        for x, loc in enumerate(row):
            if loc == '#':
                trees.add(Point(y, x))

    square_count = count_squares(m, trees)
    print(square_count)

    rotated_count = count_rot_squares(m, trees)
    print(rotated_count)

