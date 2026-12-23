import random


class MSS:

    def __init__(self):
        pass

    def test(self, option):
        return option[random.randint(0, len(option) - 1)][0]
