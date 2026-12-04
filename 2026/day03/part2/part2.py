from pathlib import Path


def square_corners(row, col, size, rotation):
    """Les 3 autres sommets du carré partant de (row, col)."""
    return (
        (row + rotation, col + size - rotation),
        (row + size, col + size - 2 * rotation),
        (row + size - rotation, col - rotation),
    )


def is_hash(lines, r, c):
    return 0 <= r < len(lines) and 0 <= c < len(lines[r]) and lines[r][c] == "#"


def solve(lines: list[str]) -> int:
    total = 0
    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            if char != "#":
                continue
            for size in range(1, len(line)):
                for rotation in range(size):
                    corners = square_corners(row, col, size, rotation)
                    if all(is_hash(lines, r, c) for r, c in corners):
                        total += 1
    return total


if __name__ == "__main__":
    lines = (Path(__file__).parent.parent / "input.txt").read_text().splitlines()
    print(solve(lines))