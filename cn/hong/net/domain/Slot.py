from decimal import Decimal, getcontext

from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Slot:

    def __init__(self):
        self.__token, self.__held_token_num = None, 0
        self.__entry_time, self.__departure_time = None, None
        self.__held_durations = list()

    def get_held_token_num(self):
        return self.__held_token_num

    def get_held_durations(self):
        return self.__held_durations

    def set_token(self, token):
        self.__token = token

    def add_token(self, token):
        if self.__token is None:
            self.__token = token
            self.__held_token_num += 1
            return True
        return False

    def pop_token(self):
        if self.__token is not None:
            self.__token = None
            return True
        return False

    def set_entry_time(self, entry_time):
        self.__entry_time = entry_time
        self.__held_durations.append([entry_time, Decimal("Infinity")])

    def set_departure_time(self, departure_time):
        self.__departure_time = departure_time
        self.__held_durations[-1][1] = departure_time

    def get_token(self):
        return self.__token

    def get_entry_time(self):
        return self.__entry_time

    def get_departure_time(self):
        return self.__departure_time

    def is_empty(self, color=None):
        if self.__token is None:
            return True
        else:
            if color is None:
                return False
            else:
                if self.__token.get_color() == color:
                    return False
                else:
                    return True
