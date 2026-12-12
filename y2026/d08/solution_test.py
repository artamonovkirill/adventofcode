from .solution import solve, solve2


def test_solves_example():
    assert solve('abcde', 60, 8) == 'dceacbed'
    assert solve('kjfvqbtp', 1506, 16) == 'tbqvkptbqjfqvftb'
    assert solve2('abcde', 60, 8) == 'dceacbed'
    assert solve2('kjfvqbtp', 1506, 16) == 'tbqvkptbqjfqvftb'
    # assert solve2('abcde', 100_000_000_000_000 + 60, 8) == 'edebcaac'
