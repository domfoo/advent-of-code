# day05.py

from enum import Enum
from itertools import product


class Action(Enum):
    ADD = 0
    MUL = 1
    DIV = 2
    REP = 3
    OCT = 4
    BKSP = 5


def calc(buttons: tuple[(Action, (str | None, str | None))]) -> int:
    # print(buttons)
    acc = "0"

    for action, a, b in buttons:
        match action:
            case Action.ADD:
                if acc == "0":
                    acc = a
                else:
                    acc += a
            case Action.MUL:
                acc = str(int(acc) * int(a))
            case Action.DIV:
                acc = str(int(acc) // int(a))
            case Action.REP:
                acc = acc.replace(a, b)
            case Action.OCT:
                acc = format(int(acc), "o")
            case Action.BKSP:
                acc = acc[:-1]
                if acc == "":
                    acc = "0"
    return int(acc)


def parse(data) -> [(Action, str | None, str | None)]:
    buttons = []
    for s in (x.replace("[", "").replace("]", "") for x in data.split()):
        if s[0] == "b":
            buttons.append((Action.BKSP, None, None))
        elif s[0] == "o":
            buttons.append((Action.OCT, None, None))
        elif s[0] == "*":
            buttons.append((Action.MUL, s[1], None))
        elif s[0] == "/":
            buttons.append((Action.DIV, s[1], None))
        else:
            if len(s) > 3:
                buttons.append((Action.REP, s[0], s[3]))
            else:
                buttons.append((Action.ADD, s[0], None))
    return buttons


def part1(data: str) -> int:
    # data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    buttons = parse(data)
    candidates = product(buttons, repeat=3)
    return sum({calc(buttons) for buttons in candidates})


# not my solution but I don't have time today and this one is really nice
def part2(data: str) -> int:
    buttons = [b[1:-1] for b in data.split()]

    def press(n, b):
        if b.isdigit(): return 10*n + int(b)
        if b[0] == "*": return n * int(b[1:])
        if b[0] == "/": return n // int(b[1:])
        if "->" in b:   return int(str(n).replace(*b.split("->")))
        if b == "oct":  return int(oct(n)[2:])
        if b == "bksp": return n // 10

    seen, front, p = {0}, {0}, 0
    while front or p < 3:
        front = {m for n in front for b in buttons
                if (m := press(n, b)) <= 9999} - seen
        seen |= front
        p += 1
    return sum(seen)
