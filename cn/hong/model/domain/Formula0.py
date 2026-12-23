from cn.hong.model.domain.Recipe import Recipe


class Formula0(Recipe):

    def __init__(self, wafer_num, process_routes, pick_time, place_time, rotate_time):
        super().__init__(wafer_num, process_routes, pick_time, place_time, rotate_time)
        self.__chamber_process_times, self.__throughput = None, None
        self.__maximum_indexes, self.__maximum_workloads, self.__wafer_nums = None, None, None

    def set_chamber_process_times(self, chamber_process_times):
        self.__chamber_process_times = chamber_process_times

    def set_maximum_indexes(self, maximum_indexes):
        self.__maximum_indexes = maximum_indexes

    def set_maximum_workloads(self, maximum_workloads):
        self.__maximum_workloads = maximum_workloads

    def set_wafer_nums(self, wafer_nums):
        self.__wafer_nums = wafer_nums

    def set_throughput(self, throughput):
        self.__throughput = throughput

    def get_process_times(self):
        return self.__chamber_process_times

    def get_maximum_indexes(self):
        return self.__maximum_indexes

    def get_maximum_workloads(self):
        return self.__maximum_workloads

    def get_wafer_nums(self):
        return self.__wafer_nums

    def get_throughput(self):
        return self.__throughput

    def get_chamber_num(self):
        return super().get_chamber_num()
