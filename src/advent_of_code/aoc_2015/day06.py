# day06.py

DIMENSION = 1000


def get_numerical_action(mode: str):
    if mode == "on":
        return lambda _: 1
    if mode == "off":
        return lambda x: -1 if x > 0 else 0
    return lambda _: 2


def get_binary_action(mode: str):
    if mode == "on":
        return lambda _: True
    if mode == "off":
        return lambda _: False
    return lambda x: not x


def print_grid(grid: dict[complex][bool]) -> None:
    for y in range(DIMENSION):
        for x in range(DIMENSION):
            print("x" if grid[complex(x, y)] else ".", end="")
        print()


def parse(data: str) -> [(bool, complex, complex)]:
    for line in data.splitlines():
        line = line.replace("turn ", "")
        tokens = line.split()
        mode = tokens[0]
        start = complex(*map(int, tokens[1].split(",")))
        end = complex(*map(int, tokens[3].split(",")))
        yield (mode, start, end)


def part1(data: str) -> int:
    grid = {complex(x, y): False for x in range(DIMENSION) for y in range(DIMENSION)}
    
    for mode, start, end in parse(data):
        action = get_binary_action(mode)
        for y in range(int(start.imag), int(end.imag) + 1):
            for x in range(int(start.real), int(end.real) + 1):
                grid[complex(x, y)] = action(grid[complex(x, y)])
    
    return sum(grid.values())
        


def part2(data: str) -> int:
    grid = {complex(x, y): False for x in range(DIMENSION) for y in range(DIMENSION)}
    
    for mode, start, end in parse(data):
        action = get_numerical_action(mode)
        for y in range(int(start.imag), int(end.imag) + 1):
            for x in range(int(start.real), int(end.real) + 1):
                grid[complex(x, y)] += action(grid[complex(x, y)])
    
    return sum(grid.values())
