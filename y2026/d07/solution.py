import re
from collections import defaultdict
from pathlib import Path


def solve(file: str) -> str:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    finals = {}
    graph = {}
    hints = {}
    for line in content:
        pointer, hint = line.split(" is ")
        hints[pointer] = hint
        if hint.startswith("at "):
            x, y = hint.replace("at ", "").split(",")
            finals[pointer] = (int(x), int(y))
        elif re.match('[+-][0-9]+,[+-][0-9]+ from .+', hint):
            _, source = hint.split(" from ")
            graph[pointer] = [[source]]
        elif hint.startswith("between "):
            source1, source2 = hint.replace("between ", "").split(" and ")
            graph[pointer] = [[source1, source2]]
        else:
            raise Exception("Not implemented")

    x, y = find("SHOVEL", hints, graph, finals)

    return f"{x},{y}"


def find(
        pointer: str,
        hints: dict[str, str],
        graph: dict[str, list[str]],
        finals: dict[str, tuple[int, int]]
) -> tuple[int, int]:
    hint = hints[pointer]
    if hint.startswith("at "):
        return finals[pointer]
    elif hint.startswith("between "):
        for source1, source2 in graph[pointer]:
            x1, y1 = find(source1, hints, graph, finals)
            x2, y2 = find(source2, hints, graph, finals)
            return (x1 + x2) // 2, (y1 + y2) // 2
        raise Exception("Not found")
    elif re.match('[+-][0-9]+,[+-][0-9]+ from .+', hint):
        diff, source = hint.split(" from ")
        d_x, d_y = diff.split(",")
        source_x, source_y = find(source, hints, graph, finals)
        x = source_x + int(d_x)
        y = source_y + int(d_y)
        return x, y
    else:
        raise Exception("Not implemented")


if __name__ == "__main__":
    print(solve('puzzle.txt'))
