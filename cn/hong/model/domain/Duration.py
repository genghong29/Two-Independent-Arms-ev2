from decimal import Decimal, getcontext

from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Duration:

    def __init__(self, minimum: Decimal, maximum: Decimal):
        self.__minimum = minimum
        self.__maximum = maximum

    def __str__(self):
        return self.__minimum.__str__() + '-' + self.__maximum.__str__()

    def get_minimum(self):
        return self.__minimum

    def get_maximum(self):
        return self.__maximum