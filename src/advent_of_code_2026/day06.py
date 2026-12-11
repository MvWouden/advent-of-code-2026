from collections import defaultdict

from advent_of_code_2026.utils import read_multi_line_input


def get_ordered_counts(nodes: dict[str, set[str]]) -> list[tuple[str, int]]:
    counts = [(_id, len(n)) for _id, n in nodes.items()]
    return sorted(counts, key=lambda x: x[1])


def part1(nodes: dict[str, set[str]]) -> None:
    counts = get_ordered_counts(nodes)

    # Iteratively remove outer nodes until 1 node is left
    # which is the middle point of the grid
    while len(nodes) > 1:
        lowest_count = counts[0][1]
        for _id, count in counts:
            if count > lowest_count:
                break

            # Remove node from neighbours and node itself
            for node in nodes[_id]:
                nodes[node].remove(_id)
            del nodes[_id]

        counts = get_ordered_counts(nodes)

    print(f"Part 1: {counts[0][0]}")


def main(manual: list[str]) -> None:
    nodes: dict[str, set[str]] = defaultdict(set)

    for line in manual:
        parts = line.split("-")
        id1 = parts[0]

        for id2 in parts[1].split(","):
            nodes[id1].add(id2)
            nodes[id2].add(id1)

    part1(nodes)


if __name__ == "__main__":
    manual = read_multi_line_input()
    main(manual)
