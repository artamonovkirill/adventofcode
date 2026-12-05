from .solution import solve, solve2


def test_solves_example():
    assert solve('[9] [*9] [/2] [1->9] [oct] [bksp]') == 4268
    assert solve2('[9] [*9] [/2] [1->9] [oct] [bksp]') == 35332647
