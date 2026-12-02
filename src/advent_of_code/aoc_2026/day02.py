# day02.py

colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def calc_step(position: int, ins: int) -> int:
    tmp = (ins - position) % 6
    return 6 if tmp == 0 else tmp


def calc_distance(instructions: [int]) -> int:
    position = 0
    step_count = 0
    for ins in instructions:
        step = calc_step(position, ins)
        position = ins
        step_count += step
    return step_count


def sort_instructions(instructions: [int]) -> [int]:
    tmp = sorted(instructions, reverse=True)
    r_i = tmp.index(0)
    res = tmp[r_i:] + tmp[:r_i]
    return res


def part1(data: str) -> int:
    instructions = [colors[x] for x in data]
    return calc_distance(instructions)


def part2(data: str) -> int:
    instructions = sort_instructions([colors[x] for x in data])
    return calc_distance(instructions)
