# day01.py

from collections import Counter
from functools import reduce
from operator import mul


def part1(data: str) -> int:
    c = Counter(map(int, data.splitlines()))
    return reduce(mul, (id for id, _ in c.most_common(3)), 1)


def part2(data: str) -> int:
    c = Counter(map(int, data.splitlines()))
    return reduce(mul, (id for id, _ in c.most_common()[-3:]), 1)
