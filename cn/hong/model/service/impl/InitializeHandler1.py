from cn.hong.model.service.Handler import Handler
from cn.hong.model.domain.Formula0 import Formula0


class InitializeHandler1(Handler):

    def __init__(self):
        self.__model = None

    def handling(self, model, formula):
        self.__model = model
        if isinstance(formula, Formula0):
            model.set_maximum_workloads(formula.get_maximum_workloads())
            model.set_maximum_indexes(formula.get_maximum_indexes())

        wafer_nums = formula.get_wafer_nums()
        self.__model.set_wafer_nums(wafer_nums)

        self.__set_process_time_of_chambers(formula.get_process_times())
        self.__set_capacity_of_loadlocks(sum(wafer_nums[1:]))
        self.__place_raw_wafers(wafer_nums)
        self.__place_two_robot_arms([None, 1, self.__model.get_chamber_nums()])
        return model

    def __set_process_time_of_chambers(self, process_times: list):
        for i, process_time in enumerate(process_times[1:]):
            self.__model.get_place_for_wafer_processing(cidx=i + 1).set_lower_time_duration(process_time)

    def __set_capacity_of_loadlocks(self, wafer_num: int):
        self.__model.get_place_for_wafer_processing(cidx=0, idx=1).set_capacity(wafer_num)
        self.__model.get_place_for_wafer_processing(cidx=0, idx=2).set_capacity(wafer_num)

    def __place_raw_wafers(self, wafer_nums: list):
        place = self.__model.get_place_for_wafer_processing(cidx=0, idx=1)
        for i, num in enumerate(wafer_nums[1:]):
            place.set_tokens(num, color=i + 1)

    def __place_two_robot_arms(self, locations: list):
        chamber_num = self.__model.get_chamber_nums()
        for i, location in enumerate(locations[1:]):
            self.__model.get_place_for_locating(aidx=i + 1, cidx=location).set_tokens(1)

        for i in range(0, chamber_num + 1):
            if i not in locations[1:]:
                self.__model.get_place_for_locating(cidx=i).set_tokens(1)