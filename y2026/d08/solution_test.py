from .solution import solve


def test_solves_example():
    assert solve('abcde', 60, 8) == 'dceacbed'
    assert solve('kjfvqbtp', 1506, 16) == 'tbqvkptbqjfqvftb'
