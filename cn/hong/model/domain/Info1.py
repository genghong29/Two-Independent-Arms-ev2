from decimal import Decimal, getcontext

from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Info1:

    def __init__(self, pick_time: Decimal, place_time: Decimal, move_time: Decimal):
        self.__chamber_nums, self.__pick_time = [None for _ in range(3)], pick_time
        self.__place_time, self.__move_time = place_time, move_time
        self.__chamber_process_times = None
        self.__time_ranges = [tuple()]
        self.__process_routes = [list()]

    def get_chamber_nums(self, wtype=None):
        if wtype is None:
            return self.__chamber_nums
        else:
            return self.__chamber_nums[wtype]

    def get_pick_time(self):
        return self.__pick_time

    def get_place_time(self):
        return self.__place_time

    def get_move_time(self):
        return self.__move_time

    def set_chamber_num(self, wtype, chamber_num):
        self.__chamber_nums[wtype] = chamber_num

    def set_time_range(self, minimum, maximum):
        self.__time_ranges.append((minimum, maximum))

    def set_process_route(self, process_route):
        self.__process_routes.append(process_route)

    def get_process_routes(self, wtype=None):
        if wtype is None:
            return self.__process_routes
        else:
            return self.__process_routes[wtype]

    def get_time_ranges(self):
        return self.__time_ranges
