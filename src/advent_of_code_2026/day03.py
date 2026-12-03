from advent_of_code_2026.utils import Vec2D, read_multi_line_input


def main(area: list[str]) -> None:
    height = len(area)
    width = len(area[0])

    # Note down trees in map
    trees: set[Vec2D] = set()
    for y in range(height):
        for x in range(width):
            if area[y][x] == "#":
                trees.add(Vec2D(x, y))

    squares = 0
    rot_squares = 0
    for tree in sorted(trees, key=lambda tree: (tree.y, tree.x)):
        max_size = min(height, width)

        for size in range(1, max_size + 1):
            # Search for first corner
            for offset_down in range(size):
                vec = Vec2D(size - offset_down, offset_down)
                right_top = tree + vec

                # No right-top corner found
                if right_top not in trees:
                    continue

                # Find right-bottom corner
                vec = vec.rot90_clockwise()
                right_bottom = right_top + vec

                # No right-bottom corner found
                if right_bottom not in trees:
                    continue

                # Find left-bottom corner
                vec = vec.rot90_clockwise()
                left_bottom = right_bottom + vec

                # No left-bottom corner found
                if left_bottom not in trees:
                    continue

                if offset_down == 0:
                    squares += 1
                rot_squares += 1

    print(f"Part 1: {squares}")
    print(f"Part 2: {rot_squares}")


if __name__ == "__main__":
    area = read_multi_line_input()
    main(area)
