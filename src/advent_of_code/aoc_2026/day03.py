# day03.py

from itertools import combinations


def parse_data(data: str) -> [complex]:
    res = []
    for y, line in enumerate(data.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                res.append(complex(x, y))
    return res


def part1(data: str) -> int:
    trees = parse_data(data)
    squares = set()

    for a, c in combinations(trees, 2):
        if abs(a.real - c.real) != abs(a.imag - c.imag):
            continue

        b = complex(a.real, c.imag)
        d = complex(c.real, a.imag)

        if b in trees and d in trees:
            squares.add(frozenset((a,b,c,d)))

    return len(squares)


def part2(data: str) -> int:
    trees = parse_data(data)
    squares = set()

    for a, c in combinations(trees, 2):
        midpoint = (a + c) / 2
        offset = 1j * (c - a) / 2

        b = midpoint + offset
        d = midpoint - offset

        if b in trees and d in trees:
            squares.add(frozenset((a,b,c,d)))

    return len(squares)
