from collections import Counter
from functools import reduce
from operator import mul

from advent_of_code_2026.utils import read_multi_line_input


def main(ids: list[int]) -> None:
    ctr = Counter(ids)

    ids_by_occ = [id for id, _ in ctr.most_common()]

    print(f"Part 1: {reduce(mul, ids_by_occ[:3])}")
    print(f"Part 2: {reduce(mul, ids_by_occ[-3:])}")


if __name__ == "__main__":
    ids_str = read_multi_line_input()
    ids = [int(id) for id in ids_str]
    main(ids)
