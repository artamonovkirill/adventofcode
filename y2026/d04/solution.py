import re
from collections import defaultdict
from pathlib import Path
from util.sequences import subsequences

def solve(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        lines = [l.strip() for l in f.readlines()]

    return sum(shortest_pattern(line) for line in lines)


def solve2(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        barcode = ''.join(l.strip() for l in f.readlines())

    return shortest_pattern(barcode)


def shortest_pattern(barcode: str) -> int:
    meaningful = re.sub(r'^[?]*', '', barcode)

    if not meaningful:
        return 1

    for length in range(1, len(meaningful) + 1):
        chunks = subsequences(meaningful, length)
        chunks[-1] = chunks[-1].ljust(length, "?")

        if satisfy(chunks, length):
            return length

    raise NotImplemented


def satisfy(chunks: list[str], length: int):
    for i in range(length):
        uniq = defaultdict(bool)
        for chunk in chunks:
            uniq[chunk[i]] = True
        if '?' in uniq:
            del uniq['?']
        if len(uniq) > 1:
            return False
    return True


if __name__ == "__main__":
    print(solve('puzzle.txt'))
    print(solve2('puzzle.txt'))
