from .solution import solve


def test_solves_example():
    assert solve('example.txt', 2026) == 3545
