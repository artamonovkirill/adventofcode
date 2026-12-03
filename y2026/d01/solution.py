from pathlib import Path


def solve(file: str) -> int:
    return _solve(file, reverse=True)

def solve2(file: str) -> int:
    return _solve(file)


def _solve(file: str, reverse: bool = False) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = f.readlines()
    counts = {}
    for line in content:
        line = line.strip()
        if line not in counts:
            counts[line] = 1
        else:
            counts[line] += 1
    tops = sorted(counts.items(), key=lambda item: item[1], reverse=reverse)[:3]
    return int(tops[0][0])*int(tops[1][0])*int(tops[2][0])


if __name__ == "__main__":
    print(solve('puzzle.txt'))
    print(solve2('puzzle.txt'))
