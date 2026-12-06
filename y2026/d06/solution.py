import itertools
import math
from collections import defaultdict
from pathlib import Path
from typing import Any


def solve(file: str) -> int:
    graph = parse(file)
    size = math.ceil(math.sqrt(len(graph)))
    assert size * size == len(graph), "can be squared"
    assert size % 2 != 0, "has a middle"
    middle = size // 2

    grid = [[0 for _ in range(size)] for _ in range(size)]
    added = set()

    # init
    for frm, tos in graph.items():
        if len(tos) == 2:
            grid[0][0] = frm
            added.add(frm)
            for to, coordinate in zip(graph[frm], [(0, 1), (1, 0)]):
                x, y = coordinate
                grid[y][x] = to
                added.add(to)
            break

    # top left to middle
    for diagonal in range(2, size):
        for y in range(diagonal + 1):
            x = diagonal - y
            if y == 0:
                left = grid[y][x - 1]
                for to in graph[left]:
                    if to not in added:
                        if len(graph[to]) == 3 or len(graph[to]) == 2 and x == size - 1:
                            grid[y][x] = to
                            added.add(to)
                            break
                else:
                    raise Exception(f"nothing found for x={x}, y={y}")
            elif x == 0:
                upper = grid[y - 1][x]
                for to in graph[upper]:
                    if to not in added:
                        if len(graph[to]) == 3 or len(graph[to]) == 2 and y == size - 1:
                            grid[y][x] = to
                            added.add(to)
                            break
                else:
                    raise Exception(f"nothing found for x={x}, y={y}")
            else:
                left = grid[y][x - 1]
                upper = grid[y - 1][x]
                common = graph[upper].intersection(graph[left]).difference(added)
                assert len(common) == 1, f"diagonal={diagonal}, x={x}, y={y}"
                value = common.pop()
                grid[y][x] = value
                added.add(value)

    return grid[middle][middle]


def parse(file: str) -> defaultdict[Any, set]:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    graph = defaultdict(set)
    for line in content:
        frm, tos = line.split('-')
        for to in tos.split(','):
            graph[frm].add(to)
            graph[to].add(frm)

    assert {len(tos) for tos in graph.values()} == {2, 3, 4}, "can't layout as full square"
    return graph


def solve2(file: str, lookup: str, orientation: dict[str, tuple[int, int]]) -> str:
    graph = parse(file)

    grid = fill_grid(graph)
    coordinates, scale, c = find_rotation(grid, orientation)

    return f"{coordinates[lookup][0] * scale + c[0]},{coordinates[lookup][1] * scale + c[1]}"


def fill_grid(graph: dict[str, set[str]]) -> list[list[str]]:
    # check square layout
    size = math.ceil(math.sqrt(len(graph)))
    assert size * size == len(graph), "can be squared"
    assert size % 2 != 0, "has a middle"

    grid = [['' for _ in range(size)] for _ in range(size)]
    visited = set()

    # init
    for frm, tos in graph.items():
        if len(tos) == 2:
            grid[0][0] = frm
            visited.add(frm)
            for to, coordinate in zip(graph[frm], [(0, 1), (1, 0)]):
                x, y = coordinate
                grid[y][x] = to
                visited.add(to)
            break

    # top left to middle
    for diagonal in range(2, size):
        for y in range(diagonal + 1):
            x = diagonal - y
            if y == 0:
                left = grid[y][x - 1]
                for to in graph[left]:
                    if to not in visited:
                        if len(graph[to]) == 3 or len(graph[to]) == 2 and x == size - 1:
                            grid[y][x] = to
                            visited.add(to)
                            break
                else:
                    raise Exception(f"nothing found for x={x}, y={y}")
            elif x == 0:
                upper = grid[y - 1][x]
                for to in graph[upper]:
                    if to not in visited:
                        if len(graph[to]) == 3 or len(graph[to]) == 2 and y == size - 1:
                            grid[y][x] = to
                            visited.add(to)
                            break
                else:
                    raise Exception(f"nothing found for x={x}, y={y}")
            else:
                left = grid[y][x - 1]
                upper = grid[y - 1][x]
                common = graph[upper].intersection(graph[left]).difference(visited)
                assert len(common) == 1, f"diagonal={diagonal}, x={x}, y={y}"
                value = common.pop()
                grid[y][x] = value
                visited.add(value)

    # middle to bottom right
    for y in range(1, size):
        for x in range(size - y, size):
            left = grid[y][x - 1]
            upper = grid[y - 1][x]
            common = graph[upper].intersection(graph[left]).difference(visited)
            assert len(common) == 1, f"x={x}, y={y}"
            value = common.pop()
            grid[y][x] = value
            visited.add(value)
    return grid


def find_rotation(
        grid: list[list[str]], orientation: dict[str, tuple[int, int]]
) -> tuple[dict[str, tuple[int, int]], int, tuple[int, int]]:
    for c in possible_orientations(grid):
        c_x = orientation['1'][0] - c['1'][0]
        c_y = orientation['1'][1] - c['1'][1]

        scale_x = set()
        scale_y = set()
        for a, b in itertools.combinations(['1', '2', '3'], 2):
            if (c[a][0] - c[b][0]) != 0:
                scale_x.add((orientation[a][0] - orientation[b][0]) / (c[a][0] - c[b][0]))
            if (c[a][1] != c[b][1]) != 0:
                scale_y.add((orientation[a][1] - orientation[b][1]) / (c[a][1] - c[b][1]))
        if len(scale_x) != 1 or len(scale_y) != 1 or scale_x != scale_y:
            continue
        scale = scale_x.pop()
        assert scale == math.ceil(scale)

        def matches(coordinates: dict[str, tuple[int, int]]) -> bool:
            for ref in ['1', '2', '3']:
                expected = orientation[ref]
                got = (int(coordinates[ref][0] * scale + c_x), int(coordinates[ref][1] * scale + c_y))
                if expected != got:
                    return False
            return True

        if not matches(c):
            continue

        return c, int(scale), (c_x, c_y)
    else:
        raise Exception("not found")


def possible_orientations(grid: list[list[str]]) -> list[dict[str, tuple[int, int]]]:
    result = [(grid, calculate_coordinates(grid))]
    mirrored = mirror(grid)
    result.append((mirrored, calculate_coordinates(mirrored)))

    for _ in range(3):
        grid_1, coordinates_1 = result[-2]
        grid_2, coordinates_2 = result[-1]

        rotated_1 = rotate(grid_1)
        rotated_2 = rotate(grid_2)

        result.append((rotated_1, calculate_coordinates(rotated_1)))
        result.append((rotated_2, calculate_coordinates(rotated_2)))

    assert len(result) == 8
    return [c for g, c in result]


def calculate_coordinates(grid: list[list[str]]) -> dict[str, tuple[int, int]]:
    output = {}
    for y in range(len(grid)):
        for x in range(len(grid)):
            if y >= len(grid) or x >= len(grid[y]):
                raise Exception("how?", x, y, grid)
            output[grid[y][x]] = (x, y)
    return output


def mirror(grid: list[list[str]]) -> list[list[str]]:
    return [list(reversed(line)) for line in grid]


def rotate(grid: list[list[str]]) -> list[list[str]]:
    return [list(row) for row in zip(*grid[::-1])]


if __name__ == "__main__":
    print(solve('puzzle.txt'))
    print(solve2('puzzle.txt', '2026', {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
    }))
