from collections import Counter

from advent_of_code_2026.utils import read_single_line_input


def dist(start: int, next_start: int) -> int:
    # Move to next waypoint of same colour
    if next_start == start:
        return 6

    # Move to next waypoint within same pattern
    if next_start > start:
        return next_start - start

    # Move to next waypoint in next pattern
    return 6 - start + next_start


def main(program: str) -> None:
    # Pattern is "roygbvroygbvroygbv..."
    pattern = "roygbv"
    starts: dict[str, int] = {y: x for x, y in enumerate(pattern)}

    distance = 0
    start = 0
    for instruction in program:
        next_start = starts[instruction]
        distance += dist(start, next_start)
        start = next_start

    print(f"Part 1: {distance}")

    distance = 0
    start_inst = "r"
    ctr = dict(Counter(program))
    while len(ctr) > 0:
        # Instructions left
        if start_inst in ctr:
            distance += 6 * ctr[start_inst]
            del ctr[start_inst]
            continue

        # No instructions left, pick new instruction
        dists = [(w, dist(starts[start_inst], starts[w])) for w in ctr]
        dists.sort(key=lambda x: x[1], reverse=True)

        # Move to new waypoint
        start_inst = dists[0][0]
        distance += dists[0][1]
        ctr[start_inst] -= 1
        if ctr[start_inst] == 0:
            del ctr[start_inst]

    print(f"Part 2: {distance}")


if __name__ == "__main__":
    program = read_single_line_input()
    main(program)
