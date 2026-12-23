from cn.hong.model.domain.Recipe import Recipe


class Formula1(Recipe):

    def __init__(self, wafer_num, process_routes, pick_time, place_time, move_time, tool_time_interval):
        super().__init__(wafer_num, process_routes, pick_time, place_time, move_time, tool_time_interval)
        self.__chamber_process_times, self.__wafer_nums = None, None

    def set_chamber_process_times(self, chamber_process_times):
        self.__chamber_process_times = chamber_process_times

    def set_wafer_nums(self, wafer_nums):
        self.__wafer_nums = wafer_nums

    def get_process_times(self):
        return self.__chamber_process_times

    def get_wafer_nums(self):
        return self.__wafer_nums

    def get_chamber_num(self):
        return super().get_chamber_num()
