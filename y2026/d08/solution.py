def solve(seed: str, password_start: int, password_length: int) -> str:
    password = seed
    i = 0
    while len(password) < password_start + password_length:
        password += "".join(reversed(password[i:i + i + 1]))
        i += 1
    return password[password_start - 1:password_start - 1 + password_length]


def solve2(seed: str, password_start: int, password_length: int) -> str:
    chunks: list[tuple[int, int]] = [(0, len(seed) - 1)]
    refs: list[tuple[int, int] | None] = [None]
    i = 0
    while True:
        _, previous_right = chunks[-1]
        left = previous_right + 1
        right = left + i
        chunks.append((left, right))
        refs.append((i, i + i))
        if right > password_start + password_length:
            break
        i += 1
    chars = []
    for i in range(password_start - 1, password_start + password_length - 1):
        pointer = len(chunks) - 1
        current = i
        while pointer > 0:
            start, _ = chunks[pointer]
            _, ref_end = refs[pointer]
            shift = current - start
            nxt = ref_end - shift
            while nxt < chunks[pointer][0]:
                pointer -= 1
            current = nxt
        chars.append(seed[current])
    return "".join(chars)


if __name__ == "__main__":
    print(solve('kjfvqbtp', 1506, 16))
    print(solve2('kjfvqbtp', 1506, 16))
    print(solve2('kjfvqbtp', 100_000_000_000_000 + 1506, 16))
