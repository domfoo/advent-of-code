# day04.py

from itertools import combinations


def str_eq(a, b) -> bool:
    for i in range(min(len(a), len(b))):
        if a[i] == "?" or b[i] == "?":
            continue
        if a[i] != b[i]:
            return False

    return True


def strs_eq(strs: list[str]) -> bool:
    return all(str_eq(a, b) for a, b in combinations(strs, 2))


def find_instructions(barcode: str) -> str:
    for i in range(1, len(barcode)):
        substrings = [barcode[0+j:i+j] for j in range(0, len(barcode), i)]
        if strs_eq(substrings):
            return substrings[0]
    return barcode


def part1(data: str) -> int:
#     data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
# """
    # data = "o??v???y"
    return sum(len(find_instructions(barcode)) for barcode in data.splitlines())


def part2(data: str) -> int:
    # data = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    return len(find_instructions(data.replace("\n", "")))
