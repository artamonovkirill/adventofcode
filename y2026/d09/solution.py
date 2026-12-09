import copy
from pathlib import Path


def solve(file: str) -> int:
    board = parse(file)
    board = fill_in(board)
    return cost(board)

def fill_in(board: list[list[str]]) -> list[list[str]]:
    max_y = len(board)-1
    max_x = len(board[0])-1

    result = copy.deepcopy(board)

    updated = True
    while updated:
        updated = False
        for y, row in enumerate(result):
            for x, value in enumerate(row):
                if value == '.':
                    if x == 0 or result[y][x-1] in ['|', 'J', '7', '#']:
                        #   .
                        # . X
                        if y == 0 or result[y-1][x] in ['-', 'J', 'L', '#']:
                            result[y][x] = 'F'
                            updated = True
                        # . X
                        #   .
                        if y == max_y or result[y+1][x] in ['-', 'F', '7', '#']:
                            result[y][x] = 'L'
                            updated = True
                    if x == max_x or result[y][x + 1] in ['|', 'L', 'F', '#']:
                        # .
                        # X .
                        if y == 0 or result[y-1][x] in ['-', 'J', 'L', '#']:
                            result[y][x] = '7'
                            updated = True
                        # X .
                        # .
                        if y == max_y or result[y+1][x] in ['-', 'F', '7', '#']:
                            result[y][x] = 'J'
                            updated = True
                    if x > 0 and result[y][x-1] in ['-', 'L', 'F']:
                        #   .
                        # . X
                        if y > 0 and result[y - 1][x] in ['|', '7', 'F']:
                            result[y][x] = 'J'
                        # . X
                        #   .
                        if y < max_y and result[y+1][x] in ['|', 'L', 'J']:
                            result[y][x] = '7'
                    if x < max_x and result[y][x + 1] in ['-', 'J', '7']:
                        # .
                        # X .
                        if y > 0 and result[y-1][x] in ['|', 'F', '7']:
                            result[y][x] = 'L'
                            updated = True
                        # X .
                        # .
                        if y < max_y and result[y+1][x] in ['|', 'L', 'J']:
                            result[y][x] = 'F'
                            updated = True
                    # . X .
                    if 0 < x < max_x and result[y][x - 1] in ['F', 'L', '-'] and result[y][x + 1] in ['-', 'J', '7']:
                        result[y][x] = '-'
                        updated = True
                    if (x == 0 or result[y][x - 1] in ['J', '7', '|', '#']) and (x == max_x or result[y][x + 1] in ['|', 'F', 'L', '#']):
                        result[y][x] = '|'
                        updated = True
                    # .
                    # X
                    # .
                    if 0 < y < max_y and result[y-1][x] in ['F', '7', '|'] and result[y+1][x] in ['|', 'J', 'L']:
                        result[y][x] = '|'
                        updated = True
                    if (y == 0 or result[y-1][x] in ['L', 'J', '-', '#']) and (y == max_y or result[y+1][x] in ['F', '7', '-', '#']):
                        result[y][x] = '-'
                        updated = True

    return result

def parse(file: str) -> list[list[str]]:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    return [list(line) for line in content]


trace_cost: dict[str, int] = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}


def cost(board: list[list[str]]) -> int:
    result = 0
    for y, row in enumerate(board):
        for x, value in enumerate(row):
            if value != '#' and value != '.':
                multiplier = (1 + y + x*1000)
                result += trace_cost[value] * multiplier
    return result


if __name__ == "__main__":
    print(solve('puzzle.txt'))
