import abc
from collections import deque
from dataclasses import dataclass, field
from typing import Self

from advent_of_code_2026.utils import read_single_line_input


class Button(abc.ABC):
    def transform_with_safety(self: Self, nr: str) -> str:
        new_nr = self.transform(nr)
        if len(new_nr) > 4:
            return nr
        return new_nr

    @abc.abstractmethod
    def transform(self: Self, nr: str) -> str: ...


class AppendButton(Button):
    def __init__(self: Self, a: str) -> None:
        self.a = a

    def transform(self: Self, nr: str) -> str:
        return (nr + self.a).lstrip("0")

    def __str__(self: Self) -> str:
        return f"[{self.a}]"


class MultiplyButton(Button):
    def __init__(self: Self, a: str) -> None:
        self.a_int = int(a)

    def transform(self: Self, nr: str) -> str:
        return str(int(int(nr) * self.a_int))

    def __str__(self: Self) -> str:
        return f"[*{self.a_int}]"


class DivideButton(Button):
    def __init__(self: Self, a: str) -> None:
        self.a_int = int(a)

    def transform(self: Self, nr: str) -> str:
        return str(int(nr) // self.a_int)

    def __str__(self: Self) -> str:
        return f"[/{self.a_int}]"


class ReplaceButton(Button):
    def __init__(self: Self, a: str, b: str) -> None:
        self.a = a
        self.b = b

    def transform(self: Self, nr: str) -> str:
        return nr.replace(self.a, self.b)

    def __str__(self: Self) -> str:
        return f"[{self.a}->{self.b}]"


class OctButton(Button):
    def transform(self: Self, nr: str) -> str:
        return str(oct(int(nr))).removeprefix("0o")

    def __str__(self: Self) -> str:
        return "[oct]"


class BkspButton(Button):
    def transform(self: Self, nr: str) -> str:
        if len(nr) == 1:
            return "0"
        return nr[:-1]

    def __str__(self: Self) -> str:
        return "[bksp]"


def parse_button(button_str: str) -> Button:
    button_str = button_str[1:-1]  # remove []
    if button_str[0] == "*":
        return MultiplyButton(button_str[1:])
    if button_str[0] == "/":
        return DivideButton(button_str[1:])
    if button_str == "oct":
        return OctButton()
    if button_str == "bksp":
        return BkspButton()
    if "->" in button_str:
        return ReplaceButton(*(button_str.split("->")))
    return AppendButton(button_str)


@dataclass(frozen=True)
class State:
    nr: str
    history: list[Button] = field(default_factory=list)


def part1(buttons: list[Button]) -> None:
    q = deque([State(nr="0")])
    nrs: set[int] = set()

    while len(q) > 0:
        curr_state = q.pop()
        nrs.add(int(curr_state.nr))

        if len(curr_state.history) == 3:
            continue

        for button in buttons:
            new_state = State(
                nr=button.transform_with_safety(curr_state.nr),
                history=curr_state.history.copy() + [button],
            )
            q.append(new_state)

    print(f"Part 1: {sum(nrs)}")


def part2(buttons: list[Button]) -> None:
    q = deque([State(nr="0")])
    nrs: set[int] = set()

    while len(q) > 0:
        curr_state = q.pop()
        nr = int(curr_state.nr)

        # Already seen before
        if nr in nrs:
            continue

        nrs.add(nr)

        # Can still do a step, add all possible steps to queue
        for button in buttons:
            new_state = State(
                nr=button.transform_with_safety(curr_state.nr),
                history=curr_state.history.copy() + [button],
            )
            q.append(new_state)

    print(f"Part 2: {sum(nrs)}")


def main(buttons_input: str) -> None:
    buttons = [parse_button(b) for b in buttons_input.split(" ")]
    part1(buttons)
    part2(buttons)


if __name__ == "__main__":
    buttons_input = read_single_line_input()
    main(buttons_input)
