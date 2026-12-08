# day08.py

from math import isqrt


def find_password(seed: str, start: int, length: int) -> str:
    def locate(p):
        while p > len(seed):
            d = p - len(seed)

            n = (isqrt(8 * d + 1) - 1) // 2

            if n * (n + 1) // 2 < d:
                n += 1

            L = len(seed) + n * (n + 1) // 2

            p = L + n - p

        return seed[p - 1]

    return "".join(locate(p) for p in range(start, start + length))


def parse(data: str) -> (str, int, int):
    l = data.split()
    return l[1], int(l[4]), int(l[7])


def part1(data: str) -> int:
#     data = """Seed: abcde
# Password start: 60
# Password length: 8
# """
    seed, start, length = parse(data)

    s = seed
    i = 1

    while len(s) < start + length:
        s = s[1:] + s[:i][::-1]
        i += 1

    return s[start:start+length]



def part2(data: str) -> int:
#     data = """Seed: abcde
# Password start: 60
# Password length: 8
# """
    seed, start, length = parse(data)
    start += 100000000000000
    return find_password(seed, start, length)
