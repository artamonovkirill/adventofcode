from .solution import solve


def test_solves_example():
    assert solve('example.txt') == '10185,13797'
    assert solve('puzzle.txt') == '11331,11094'
