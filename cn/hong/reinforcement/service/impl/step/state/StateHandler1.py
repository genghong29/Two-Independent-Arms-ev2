from decimal import Decimal

from cn.hong.reinforcement.service.Handler import Handler
from cn.hong.reinforcement.STAT import STAT

class StateHandler1(Handler):

    def __init__(self):
        super().__init__()
        self.__model = None

    def handling(self, model):
        self.__model = model
        return self.__state()

    def __state(self):
        state, chamber_num = list(), self.__model.get_chamber_nums()

        state.extend([self.__model.get_location(i + 1) for i in range(2)])
        state.extend([float(self.__model.get_clock(i + 1)) for i in range(2)])

        for i in range(chamber_num):
            state.extend(self.__get_chamber_status(i + 1))

        state.extend([float(self.__get_chamber_ratio(i + 1)) for i in range(chamber_num)])
        state.extend([self.__get_raw_wafer_num(), self.__get_processing_wafer_num(), self.__get_completed_wafer_num()])

        print("State 1")
        return state, len(state)

    def __get_chamber_status(self, cidx):
        place = self.__model.get_place_for_wafer_processing(cidx=cidx)
        clock = max([self.__model.get_clock(i + 1) for i in range(2)])
        if place.is_empty():
            return STAT.IDLE
        else:
            if clock <= place.get_completed_time(0):
                return STAT.PROCESSING
            else:
                return STAT.COMPELETED

    def __get_chamber_ratio(self, cidx):
        place = self.__model.get_place_for_wafer_processing(cidx=cidx)
        clock = max([self.__model.get_clock(i + 1) for i in range(2)])
        lower_time_duration = place.get_lower_time_duration()
        if not place.is_empty():
            return (place.get_completed_time(0) - clock) / lower_time_duration
        else:
            held_token_num = place.get_held_token_num()
            if held_token_num == 0:
                if clock == Decimal(0):
                    return 0
                else:
                    return (0 - clock) / lower_time_duration
            else:
                return (place.get_departure_time(0) - clock) / lower_time_duration

    def __get_raw_wafer_num(self):
        return self.__model.get_place_for_wafer_processing(cidx=0, idx=1).get_token_num()

    def __get_processing_wafer_num(self):
        wafer_num, chamber_num = 0, self.__model.get_chamber_nums()
        for i in range(chamber_num):
            place = self.__model.get_place_for_wafer_processing(cidx=i + 1)
            if not place.is_empty() and place.get_token_num() != 0:
                wafer_num += 1
        return wafer_num

    def __get_completed_wafer_num(self):
        return self.__model.get_place_for_wafer_processing(cidx=0, idx=2).get_token_num()