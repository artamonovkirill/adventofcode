import pytest

from .solution import solve, shortest_pattern, solve2


@pytest.mark.parametrize("barcode, expected", [
    ('??b?????', 1),
    ('?rv', 2),
    ('rgbrgbrgbr', 3),
    ('??bg?v??', 4),
    ('o??v???y', 5),
])
def test_best(barcode: str, expected: int):
    assert shortest_pattern(barcode) == expected


def test_solves_example():
    assert solve('example.txt') == 16
    assert solve2('example2.txt') == 16
