# day07.py

from sympy import Eq, linear_eq_to_matrix, symbols


def find_position(key: str, locations: dict[str, str]) -> (int, int):
    value = locations[key]    

    match value.split():
        case "at", c:
            return tuple(map(int, c.split(",")))
        case "between", a, _, b:
            a_pos, b_pos = find_position(a, locations), find_position(b, locations)
            return (a_pos[0] + b_pos[0]) // 2, (a_pos[1] + b_pos[1]) // 2
        case trans, "from", a:
            trans_x, trans_y = trans.split(",")
            a_pos = find_position(a, locations)
            return a_pos[0] + int(trans_x), a_pos[1] + int(trans_y)


def parse(lines: [str]) -> dict[str, str]:
    res = {}
    for line in lines:
        key, value = line[:line.index(" ")], line[line.index(" ")+4:]
        if key not in res or key in res and value.startswith("a"):
            res[key] = value
    return res


def part1(data: str) -> int:
    locations = parse(data.splitlines())
    return ",".join(map(str, find_position("SHOVEL", locations)))


def part2(data: str) -> int:
    equations = []
    for line in data.splitlines():
        match line.split():
            case a, _, "at", pos: # at
                Ax, Ay = symbols(f"{a}x {a}y")
                posx, posy = map(int, pos.split(","))
                equations.append(Eq(Ax, posx))
                equations.append(Eq(Ay, posy))
            case a, _, "between", b, _, c: # between
                Ax, Ay, Bx, By, Cx, Cy = symbols(f"{a}x {a}y {b}x {b}y {c}x {c}y")
                equations.append(Eq(Ax, (Bx + Cx) / 2))
                equations.append(Eq(Ay, (By + Cy) / 2))
            case a, _, trans, "from", b: # from
                Ax, Ay, Bx, By = symbols(f"{a}x {a}y {b}x {b}y")
                transx, transy = map(int, trans.split(","))
                equations.append(Eq(Ax, Bx + transx))
                equations.append(Eq(Ay, By + transy))

    variables = sorted(
        set().union(*(eq.free_symbols for eq in equations)),
        key=str
    )

    A, b = linear_eq_to_matrix(equations, variables)
    solution, parameters = A.gauss_jordan_solve(b)

    result = {
        variable: value
        for variable, value in zip(variables, solution)
    }

    Xx, Xy = symbols("Xx Xy")

    return f"{result[Xx]},{result[Xy]}"
