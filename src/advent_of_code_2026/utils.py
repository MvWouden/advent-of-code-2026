from pathlib import Path

CURR_DIR = Path(__file__).resolve().parent
INPUT_FILE = CURR_DIR / "input.txt"


def read_single_line_input() -> str:
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return file.readline()


def read_multi_line_input() -> list[str]:
    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return file.readlines()
