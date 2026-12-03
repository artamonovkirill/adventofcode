from pathlib import Path


def solve(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    result = 0
    max_x = len(content[0])
    max_y = len(content)
    for y in range(max_y):
        if y >= max_y:
            break
        for x in range(max_x):
            if x >= max_x:
                break
            if content[y][x] == '#':
                for size in range(1, min(max_x, max_y)):
                    if x + size >= max_x or y + size >= max_y:
                        break
                    if content[y+size][x] == '#' and content[y][x+size] == '#' and content[y+size][x+size] == '#':
                        result += 1
    return result


def solve2(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    result = 0
    max_x = len(content[0])
    max_y = len(content)
    for y in range(max_y):
        if y >= max_y:
            break
        for x in range(max_x):
            if x >= max_x:
                break
            if content[y][x] == '#':
                for size in range(1, max_x+max_y):
                    for vertical in range(size):
                        horizontal = size - vertical
                        top_right_x = x + horizontal
                        if top_right_x >= max_x:
                            continue
                        top_right_y = y + vertical
                        if top_right_y >= max_y:
                            continue
                        if content[top_right_y][top_right_x] != '#':
                            continue

                        bottom_left_x = x - vertical
                        if bottom_left_x <0:
                            continue
                        bottom_left_y = y + horizontal
                        if bottom_left_y >= max_y:
                            continue
                        if content[bottom_left_y][bottom_left_x] != '#':
                            continue

                        bottom_right_x = bottom_left_x + horizontal
                        if bottom_right_x >= max_x:
                            continue
                        bottom_right_y = bottom_left_y + vertical
                        if bottom_right_y >= max_y:
                            continue
                        if content[bottom_right_y][bottom_right_x] != '#':
                            continue

                        result += 1
    return result

if __name__ == "__main__":
    print(solve('puzzle.txt'))
    print(solve2('puzzle.txt'))
