import itertools
import math
import re

class Button:
    def __init__(self, button: str):
        self.str = button
        button = button[1:-1]
        if re.match(r'^[0-9]$', button):
            value = int(button)
            self.fn = lambda x: x*10 + value
        elif re.match(r'^[*][0-9]$', button):
            value = int(button[1:])
            self.fn =  lambda x: x * value
        elif re.match(r'^[/][0-9]$', button):
            value = int(button[1:])
            self.fn =  lambda x: math.floor(x / value)
        elif re.match(r'^oct$', button):
            self.fn =  lambda x: int(oct(x)[2:])
        elif re.match(r'^bksp$', button):
            self.fn =  lambda x: math.floor((x - x%10)/10)
        elif re.match(r'^[0-9]->[0-9]$', button):
            frm = button[0]
            to = button[-1]
            self.fn =  lambda x: int(str(x).replace(frm, to))
        else:
            raise NotImplementedError

    def __call__(self, value: int):
        return self.fn(value)

    def __repr__(self):
        return self.str


def solve(buttons: str) -> int:
    buttons = [Button(b) for b in buttons.split(' ')]
    numbers = set()
    for r in (1, 2, 3):
        for combination in itertools.product(buttons, repeat=r):
            value = 0
            for fn in combination:
                value = fn(value)
            numbers.add(value)
    return sum(numbers)

def solve2(buttons: str) -> int:
    buttons = [Button(b) for b in buttons.split(' ')]
    current = set(fn(0) for fn in buttons)

    while True:
        nxt = set()
        for c in current:
            for fn in buttons:
                value = fn(c)
                nxt.add(value if value < 10000 else c)
        if len(nxt) == len(current):
            return sum(current)
        current = nxt


if __name__ == "__main__":
    print(solve('[*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]'))
    print(solve2('[*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]'))
