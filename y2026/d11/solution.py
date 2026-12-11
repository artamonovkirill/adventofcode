from pathlib import Path


def solve(file: str, acc: int) -> int:
    path = Path(__file__).parent / file
    with path.open() as f:
        content = [l.strip() for l in f.readlines()]
    for line in content:
        assert line.startswith("acc = ")
        action = line.replace("acc = ", "")
        if "if" in line:
            action, condition = action.split(" if ")
            left, direction, right = condition.split(" ")
            assert left == "acc"
            if (direction == ">" and acc <= int(right)) or (direction == "<" and acc >= int(right)):
                continue
        left, op, right = action.split(" ")
        fn = (lambda a, b: a + b) if op == "+" else (lambda a, b: a - b)
        if left == "acc":
            acc = fn(acc, int(right))
        else:
            assert right == "acc"
            acc = fn(int(left), acc)

    return acc


if __name__ == "__main__":
    print(solve('puzzle.txt', 2026))
