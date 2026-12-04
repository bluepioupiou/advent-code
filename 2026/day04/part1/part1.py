from pathlib import Path

if __name__ == '__main__':
    lines = (Path(__file__).parent.parent / "input.txt").read_text().splitlines()

    total = 0

    for line in lines:
        print(f"testing {line}")
        for size in range(1, len(line) + 1):
            pattern = "?" * size
            #print(f" - testing {size}with pattern {pattern}")
            for position, char in enumerate(line):
                pattern_index = position % len(pattern)
                #print(f"   - comparing char {char} with {pattern[pattern_index]} at position {position}")
                if char != "?":
                    if pattern[pattern_index] == "?":
                        pattern = pattern[:pattern_index] + char + pattern[pattern_index + 1:]
                        #print(f"   - now pattern = {pattern}")
                    elif pattern[pattern_index] != char:
                        #print(f"   - /!\ not working")
                        break
            else:
                print(f"   -->  found a good pattern {pattern}")
                total += len(pattern)
                break
    print(total)
