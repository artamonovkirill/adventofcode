from .solution import solve, solve2


def test_solves_example():
    assert solve('obbvb') == 16
    assert solve('roygbv') == 11
    assert solve('vbgyor') == 30
    assert solve('vvvvvv') == 35
    assert solve2('rybryb') == 32
    assert solve2('vrvbvg') == 33
    assert solve2('groovyyoyo') == 55
    assert solve2('roygbvroygbvroygbv') == 103
