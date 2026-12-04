from advent_of_code_2026.utils import read_multi_line_input


def get_min_instructions(barcode: str) -> int:
    for inst in range(1, len(barcode) + 1):
        buckets: list[set[str]] = [set() for _ in range(inst)]
        success = True

        for i, char in enumerate(barcode):
            if char == "?":
                continue

            bucket = (i % inst) - 1
            buckets[bucket].add(char)

            if len(buckets[bucket]) > 1:
                success = False
                break

        if success:
            return inst

    return len(barcode)


def main(barcodes: list[str]) -> None:
    total = 0
    for barcode in barcodes:
        total += get_min_instructions(barcode)
    print(f"Part 1: {total}")

    big_barcode = "".join(barcodes)
    print(f"Part 2: {get_min_instructions(big_barcode)}")


if __name__ == "__main__":
    barcodes = read_multi_line_input()
    main(barcodes)
