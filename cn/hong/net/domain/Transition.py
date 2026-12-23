import copy
from decimal import Decimal, getcontext

from cn.hong.net.domain.Vertex import Vertex
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Transition(Vertex):

    def __init__(self, alias: str, lower_time_duration: Decimal):
        super().__init__(alias)
        self.__entry_time, self.__departure_time, self.__lower_time_duration = None, None, lower_time_duration

    def __deepcopy__(self, memodict={}):
        cls = self.__class__
        res = cls.__new__(cls)
        memodict[id(self)] = res
        for k, v in self.__dict__.items():
            setattr(res, k, copy.deepcopy(v, memodict))
        res.set_pre_arcs(list()), res.set_post_arcs(list())
        return res

    def __eq__(self, other):
        return isinstance(other, Transition) \
            and super().get_alias() == other.get_alias()

    def __str__(self):
        tstr = super().get_alias() + ": \n\tattribute: "
        tstr += "\n\t\tlower_time_duration: " + str(self.__lower_time_duration) + " " + str(type(self.__lower_time_duration))
        tstr += "\n\tconnection: "

        for pre_arc in super().get_pre_arcs():
            tstr += "\n\t\t" + str(pre_arc)

        tstr += "\n\t\t-----------------"

        for post_arc in super().get_post_arcs():
            tstr += "\n\t\t" + str(post_arc)
        return tstr

    def set_entry_time(self, entry_time: Decimal):
        self.__entry_time = entry_time

    def set_departure_time(self, departure_time: Decimal):
        self.__departure_time = departure_time

    def get_entry_time(self):
        return self.__entry_time

    def get_departure_time(self):
        return self.__departure_time

    def get_lower_time_duration(self):
        return self.__lower_time_duration

    def is_enabled(self, debug, clock=None):
        for arc in super().get_pre_arcs():
            if debug:
                print("\t", arc, arc.is_enabled_before_transition(debug, clock))
            if not arc.is_enabled_before_transition(debug, clock):
                return False

        for arc in super().get_post_arcs():
            if debug:
                print("\t", arc, arc.is_enabled_after_transition(debug))
            if not arc.is_enabled_after_transition(debug):
                return False
        return True

    def enabling(self, clock):
        self.__entry_time, self.__departure_time = clock, clock + self.__lower_time_duration

        for arc in super().get_pre_arcs():
            arc.enabling_before_transition(clock=self.__entry_time)

        for arc in super().get_post_arcs():
            arc.enabling_after_transition(clock=self.__departure_time)
