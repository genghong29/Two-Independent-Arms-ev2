from decimal import Decimal, getcontext

from cn.hong.net.domain.Transition import Transition
from cn.hong.net.domain.ColoredTransition import ColoredTransition
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class TransitionBuilder:

    def __init__(self, alias):
        self.__config = {
            "alias": alias
        }

    def set_input_color(self, input_color: dict):
        if input_color is not None:
            self.__config["input_color"] = input_color
        return self

    def set_output_color(self, output_color: dict):
        if output_color is not None:
            self.__config["output_color"] = output_color
        return self

    def set_lower_time_duration(self, lower_time_duration: Decimal):
        self.__config["lower_time_duration"] = Decimal(0) if lower_time_duration is None else lower_time_duration
        return self

    def build(self):
        return Transition(**self.__config) \
            if "input_color" not in self.__config and "output_color" not in self.__config \
            else ColoredTransition(**self.__config)
