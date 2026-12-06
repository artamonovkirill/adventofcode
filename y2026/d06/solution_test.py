from .solution import solve, solve2, mirror, rotate, possible_orientations, calculate_coordinates


def test_solves_example():
    assert solve('example.txt') == '6'
    assert solve2('example.txt', '7', {
        '1': (11, 20),
        '2': (10, 22),
        '3': (12, 20)
    }) == '12,22'

def test_mirror():
    grid: list[list[str]] = [
        ['4', '9', '2'],
        ['1', '6', '5'],
        ['3', '8', '7']
    ]
    assert mirror(grid) == [
        ['2', '9', '4'],
        ['5', '6', '1'],
        ['7', '8', '3']
    ]

def test_rotate():
    grid: list[list[str]] = [
        ['4', '9', '2'],
        ['1', '6', '5'],
        ['3', '8', '7']
    ]
    assert rotate(grid) == [
        ['3', '1', '4'],
        ['8', '6', '9'],
        ['7', '5', '2']
    ]
    assert rotate(rotate(rotate(rotate(grid)))) == grid
