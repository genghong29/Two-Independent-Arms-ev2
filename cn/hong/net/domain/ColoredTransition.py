import copy
from decimal import Decimal, getcontext

from cn.hong.net.domain.Transition import Transition
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class ColoredTransition(Transition):

    def __init__(self, alias: str, lower_time_duration=Decimal(0), input_color: dict = None,
                 output_color: dict = None):
        super(ColoredTransition, self).__init__(alias, lower_time_duration)
        self.__input_color, self.__output_color = input_color, output_color

    def __deepcopy__(self, memodict={}):
        cls = self.__class__
        res = cls.__new__(cls)
        memodict[id(self)] = res
        for k, v in self.__dict__.items():
            setattr(res, k, copy.deepcopy(v, memodict))
        res.set_pre_arcs(list()), res.set_post_arcs(list())
        return res

    def __str__(self):
        tstr = super().get_alias() + ": \n\tattribute: "
        tstr += "\n\t\tlower_time_duration: " + str(super().get_lower_time_duration())
        tstr += "\n\t\tinput_color: " + str(self.__input_color)
        tstr += "\n\t\toutput_color: " + str(self.__output_color)
        tstr += "\n\tconnection: "

        for pre_arc in super().get_pre_arcs():
            tstr += "\n\t\t" + str(pre_arc)

        tstr += "\n\t\t-----------------"

        for post_arc in super().get_post_arcs():
            tstr += "\n\t\t" + str(post_arc)
        return tstr

    def get_input_colors(self):
        return self.__input_color

    def set_input_color(self, alias: str, color: int):
        self.__input_color[alias] = color

    def set_output_color(self, alias: str, color: int):
        self.__output_color[alias] = color

    def is_enabled(self, debug, clock=None):
        for arc in super().get_pre_arcs():
            alias = arc.get_place().get_alias()
            color = None if self.__input_color is None or alias not in self.__input_color else self.__input_color[alias]
            if debug:
                print("\t", arc, arc.is_enabled_before_transition(debug, clock, color))
            if not arc.is_enabled_before_transition(debug, clock, color):
                return False

        for arc in super().get_post_arcs():
            if debug:
                print("\t", arc, arc.is_enabled_after_transition(debug))
            if not arc.is_enabled_after_transition(debug):
                return False
        return True

    def enabling(self, clock: Decimal):
        super().set_entry_time(clock), super().set_departure_time(clock + super().get_lower_time_duration())

        for arc in super().get_pre_arcs():
            alias = arc.get_place().get_alias()
            color = None if self.__input_color is None or alias not in self.__input_color else self.__input_color[alias]
            arc.enabling_before_transition(super().get_entry_time(), color)

        for arc in super().get_post_arcs():
            alias = arc.get_place().get_alias()
            color = None if self.__output_color is None or alias not in self.__output_color else self.__output_color[alias]
            arc.enabling_after_transition(super().get_departure_time(), color)


