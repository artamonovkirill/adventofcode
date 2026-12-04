import itertools
import re
from collections import defaultdict
from pathlib import Path

colors = ['r', 'o', 'y', 'g', 'b', 'v']


def best(line: str):
    meaningful = re.sub(r'^[?]*', '', line)

    # all ???
    if not meaningful:
        return 1

    # len 1
    if all(pair[0] == '?' or pair[0] == pair[1]
           for pair in zip(line, itertools.repeat(meaningful[0]))):
        return 1

    for length in range(2, len(meaningful) + 1):
        candidates = generate_candidates(meaningful, length)
        for candidate in candidates:
            if matches(meaningful, candidate):
                return len(candidate)

    return -1


def generate_candidates(s: str, length: int):
    current = [s[0]]
    for i in range(1, length):
        nxt = []
        for c in current:
            if s[i] == '?':
                for color in colors:
                    nxt.append(c + color)
            else:
                nxt.append(c + s[i])
        current = nxt
    return current


def matches(barcode: str, pattern: str) -> bool:
    chunks = [barcode[i:i + len(pattern)] for i in range(0, len(barcode), len(pattern))]
    return all(chunk_matches(c, p) for c, p in zip(chunks, itertools.repeat(pattern)))


def chunk_matches(chunk: str, pattern: str) -> bool:
    return all(c == '?' or c == p for c, p in zip(chunk, pattern))


def solve(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        lines = [l.strip() for l in f.readlines()]

    result = 0
    for line in lines:
        b = best(line)
        result += b
    return result


def solve2(file: str) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        barcode = ''.join(l.strip() for l in f.readlines())

    meaningful = re.sub(r'^[?]*', '', barcode)

    for length in range(1, len(meaningful) + 1):
        chunks = [meaningful[i:i + length] for i in range(0, len(meaningful), length)]
        chunks[-1] = chunks[-1].ljust(length, "?")

        if satisfy(chunks, length):
            return length

    return 0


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
