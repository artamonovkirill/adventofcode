from .solution import solve, solve2


def test_solves_example():
    assert solve('example.txt') == 143
    assert solve2('example.txt') == 123

