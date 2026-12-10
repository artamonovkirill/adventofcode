from collections import defaultdict
from pathlib import Path
from typing import Any

from util.d2 import neighbours


def solve_one(region: list[list[str]]):
    robots = []
    shelters = []
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == '@':
                robots.append((x, y))
            elif c == 'S':
                shelters.append((x, y))

    solutions = []
    for robot in robots:
        current = [(robot, {robot})]
        solution: dict[tuple[int, int], int] = {}
        while len(current) > 0:
            nxt = []
            for c in current:
                for d_x, d_y in neighbours():
                    x, y = c[0][0] + d_x, c[0][1] + d_y
                    if 0 <= x < len(region[0]) and 0 <= y < len(region):
                        if (x, y) in shelters:
                            solution[(x, y)] = len(c[1])
                        elif region[y][x] == '.' and (x, y) not in c[1]:
                            nxt_path = c[1].copy()
                            nxt_path.add((x, y))
                            nxt.append([(x, y), nxt_path])
            current = nxt
        solutions.append(solution)

    if all(len(s) == 1 for s in solutions):
        return sum(sum(s.values()) for s in solutions)
    raise Exception("not implemented")


def solve(file: str) -> int:
    regions = parse(file)

    result = 1
    for region in regions:
        s = solve_one(region)
        result *= s
    return result


def parse(file: str) -> list[Any]:
    path = Path(__file__).parent / file
    regions = []
    with path.open() as f:
        region_strings = f.read().split('\n\n')
    for region_string in region_strings:
        regions.append([[e for e in line.strip()] for line in region_string.split('\n')])
    return regions


if __name__ == "__main__":
    print(solve('puzzle.txt'))
