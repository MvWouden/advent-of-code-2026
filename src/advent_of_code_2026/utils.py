from dataclasses import dataclass
from pathlib import Path
from typing import Self

CURR_DIR = Path(__file__).resolve().parent
INPUT_FILE = CURR_DIR / "input.txt"


def read_single_line_input() -> str:
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return file.readline()


def read_multi_line_input() -> list[str]:
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return [line.strip() for line in file.readlines()]


@dataclass(frozen=True)
class Vec2D:
    x: int
    y: int

    def __add__(self: Self, other: Self) -> Vec2D:
        return Vec2D(self.x + other.x, self.y + other.y)

    def __repr__(self: Self) -> str:
        return f"V(x={self.x},y={self.y})"

    def rot90_clockwise(self) -> Vec2D:
        return Vec2D(-self.y, self.x)
