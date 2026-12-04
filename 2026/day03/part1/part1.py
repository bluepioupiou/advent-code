from pathlib import Path
from utils import Grid 
colors = "roygbv"

if __name__ == '__main__':
    file = open(Path(__file__).parent.parent / 'input.txt', 'r')
    lines = file.readlines()
    grid = Grid(lines)

    total = 0
    max_size = len(lines[0]) - 1
    print(max_size)
    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            for size in range(1, len(line)-col-1):
                if col + size >= max_size or row + size >= max_size:
                    continue
                print(f"Testing pos {row},{col} with size {size} : ({row + size},{col + size})")
                if (
                    char == "#" and 
                    line[col + size] == "#" and
                    lines[row + size][col] == "#" and
                    lines[row + size][col + size] == "#"
                ):
                    total += 1

    print(total)
