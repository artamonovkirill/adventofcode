import pytest

from .solution import solve, solve2


@pytest.mark.parametrize("filename, expected", [
    *[(f, 1) for f in ['example.txt', 'example2.txt', 'example3.txt', 'example4.txt']],
    *[(f, 2) for f in ['example5.txt', 'example6.txt', 'example7.txt', 'example8.txt']],
    ('example9.txt', 5),
    ('example10.txt', 30),
])
def test_part1(filename: str, expected: int):
    assert solve('examples/1/' + filename) == expected


@pytest.mark.parametrize("filename, expected", [
    *[(f, 1) for f in ['example.txt', 'example2.txt', 'example3.txt', 'example4.txt']],
    *[(f, 6) for f in ['example5.txt', 'example6.txt']],
    ('example7.txt', 5),
    ('example8.txt', 196),
])
def test_part2(filename: str, expected: int):
    assert solve2('examples/2/' + filename) == expected
    # for filename in ['example5.txt', 'example6.txt']:
    #     assert solve2('examples/2/' + filename) == 6
    # assert solve2('examples/2/example7.txt') == 5
    # assert solve2('examples/2/example8.txt') == 5
