from decimal import Decimal, getcontext

from cn.hong.net.domain.Place import Place

getcontext().prec = 10


class PlaceBuilder:

    def __init__(self, alias):
        self.__config = {
            "alias": alias,
        }

    def set_capacity(self, capacity):
        self.__config["capacity"] = 1 if capacity is None else int(capacity)
        return self

    def set_lower_time_duration(self, lower_time_duration: Decimal):
        self.__config["lower_time_duration"] = Decimal(0) if lower_time_duration is None else lower_time_duration
        return self

    def build(self):
        return Place(**self.__config)