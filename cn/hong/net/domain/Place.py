import copy
from decimal import Decimal, getcontext

from cn.hong.net.domain.Vertex import Vertex
from cn.hong.net.domain.Token import Token
from cn.hong.net.domain.Slot import Slot
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Place(Vertex):

    def __init__(self, alias: str, capacity: int, lower_time_duration: Decimal):
        super().__init__(alias)
        self.__slots, self.__lower_time_duration = [Slot() for _ in range(capacity)], lower_time_duration

    def __deepcopy__(self, memodict={}):
        cls = self.__class__
        res = cls.__new__(cls)
        memodict[id(self)] = res
        for k, v in self.__dict__.items():
            setattr(res, k, copy.deepcopy(v, memodict))
        res.set_pre_arcs(list()), res.set_post_arcs(list())
        return res

    def __eq__(self, other):
        return isinstance(other, Place) and super().get_alias() == other.get_alias()

    def __str__(self):
        pstr = super().get_alias() + ": \n\tattribute: "
        pstr += "\n\t\tcapacity: " + str(len(self.__slots))
        pstr += "\n\t\ttoken_num: " + str(sum(not slot.is_empty() for slot in self.__slots))
        pstr += "\n\t\tlower_time_duration: " + str(self.__lower_time_duration) + " " + str(
            type(self.__lower_time_duration))
        pstr += "\n\tconnection: "

        for pre_arc in super().get_pre_arcs():
            pstr += "\n\t\t" + str(pre_arc)

        pstr += "\n\t\t-----------------"

        for post_arc in super().get_post_arcs():
            pstr += "\n\t\t" + str(post_arc)
        return pstr

    def set_lower_time_duration(self, lower_time_duration: Decimal):
        self.__lower_time_duration = lower_time_duration

    def set_capacity(self, capacity: int):
        self.__slots = [Slot() for _ in range(capacity)]

    def set_tokens(self, num: int, color=None):
        for slot in self.__slots:
            if num > 0 and slot.is_empty():
                num -= 1
                slot.set_token(Token(color)), slot.set_entry_time(Decimal(0))

    def is_empty(self, color=None):
        return all(slot.is_empty(color) for slot in self.__slots)

    def if_time_constraint_is_satisfied(self, debug, clock: Decimal, color=None):
        for slot in self.__slots:
            if debug:
                print("\t\t\t", not slot.is_empty())
            if not slot.is_empty():
                token = slot.get_token()
                if color is None or not token.is_colored() or token.get_color() == color:
                    if debug:
                        print("\t\t\t", clock - slot.get_entry_time() >= self.__lower_time_duration)
                    if clock - slot.get_entry_time() >= self.__lower_time_duration:
                        return True
        return False

    def get_held_durations(self, idx):
        return self.__slots[idx].get_held_durations()

    def get_capacity(self):
        return len(self.__slots)

    def get_lower_time_duration(self):
        return self.__lower_time_duration

    def get_entry_time(self, idx: int):
        return self.__slots[idx].get_entry_time()

    def get_completed_time(self, idx: int):
        return self.__slots[idx].get_entry_time() + self.__lower_time_duration

    def get_departure_time(self, idx: int):
        return self.__slots[idx].get_departure_time()

    def get_held_token_num(self):
        return sum(slot.get_held_token_num() for slot in self.__slots)

    def get_token(self, idx: int):
        return self.__slots[idx].get_token()

    def add_tokens(self, token_num: int, clock: Decimal, color=None):
        for slot in self.__slots:
            if slot.is_empty() and token_num > 0:
                token_num -= 1
                slot.set_entry_time(clock), slot.add_token(Token(color))

    def pop_tokens(self, token_num: int, clock: Decimal, color=None):
        for slot in self.__slots:
            if not slot.is_empty() and token_num > 0:
                if slot.get_entry_time() + self.__lower_time_duration <= clock:
                    if color is None or not slot.get_token().is_colored() or slot.get_token().get_color() == color:
                        token_num -= 1
                        slot.pop_token(), slot.set_departure_time(clock)

    def get_token_num(self, color=None):
        res = 0
        for slot in self.__slots:
            if not slot.is_empty():
                token = slot.get_token()
                if color is None or not token.is_colored() or token.get_color() == color:
                    res += 1
        return res

        # return sum(1 if not slot.is_empty() and ((color is None) or (not slot.get_token().is_colored()) or
        #                                          (slot.get_token().get_color() == color)) else 0
        #            for slot in self.__slots)
