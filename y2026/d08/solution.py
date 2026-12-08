def solve(seed: str, password_start: int, password_length: int) -> str:
    password = seed
    i = 0
    while len(password) < password_start + password_length:
        password += "".join(reversed(password[i:i+i+1]))
        i += 1
    return password[password_start-1:password_start-1 + password_length]


if __name__ == "__main__":
    print(solve('kjfvqbtp', 1506, 16))
