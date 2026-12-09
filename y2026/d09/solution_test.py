import pytest

from .solution import solve, parse, cost, fill_in


@pytest.mark.parametrize("filename, expected", [
    ('example2.txt', 50104),
    ('expected3.txt', 1853455),
])
def test_calculates_cost(filename: str, expected: int):
    board = parse(filename)
    assert cost(board) == expected

@pytest.mark.parametrize("filename, expected", [
    # ('example.txt', 'expected.txt'),
    ('example3.txt', 'expected3.txt'),
])
def test_calculates_cost(filename: str, expected: str):
    board = parse(filename)
    assert fill_in(board) == parse(expected)

def test_solves_example():
    assert solve('example3.txt') == 1853455
    assert solve('puzzle.txt') == 7917554176
