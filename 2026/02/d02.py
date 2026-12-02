from collections import defaultdict
from pathlib import Path

from pygments.lexers import q

pattern = 'roygbv'


def solve(input: str) -> int:
    result = 0
    current = 0
    for c in input:
        if c == pattern[current]:
            result += 6
        else:
            nxt = pattern.index(c)
            if nxt > current:
                result += nxt - current
            elif nxt < current:
                result += (6 - current) + nxt
            else:
                raise NotImplementedError
            current = nxt

    return result


def solve2(input: str) -> int:
    counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    for c in input:
        counts[c] += 1

    current = 'r'
    result = 0
    while True:
        if counts[current] > 0:
            result += 6 * counts[current]
            counts[current] = 0
        else:
            candidates = [k for k in counts.keys() if counts[k] > 0]
            if len(candidates) == 0:
                return result
            candidates = sorted(candidates, key=lambda x: distance(current, x), reverse=True)
            best = candidates[0]
            result += distance(current, best)
            counts[best] -= 1
            current = best


def distance(frm: str, to: str) -> int:
    if pattern.index(frm) < pattern.index(to):
        return pattern.index(to) - pattern.index(frm)
    elif pattern.index(frm) > pattern.index(to):
        return (6 - pattern.index(frm)) + pattern.index(to)
    else:
        raise NotImplementedError


if __name__ == "__main__":
    path = Path(__file__).parent / 'puzzle.txt'
    with path.open() as f:
        input = f.read()
    print(solve(input))
    print(solve2(input))
