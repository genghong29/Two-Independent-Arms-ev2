import copy
import math
import random
from decimal import Decimal, getcontext, ROUND_HALF_UP

from cn.hong.model.domain.Formula0 import Formula0
from cn.hong.reinforcement.STAT import RLSTAT

getcontext().prec = RLSTAT.PREC


def determined_by_css(maximum, minimum, wafer_num):
    ratio = maximum / minimum
    throughput1 = (1 + math.ceil(ratio)) / max(math.ceil(ratio) * minimum, maximum)
    throughput2 = (1 + math.floor(ratio)) / max(math.floor(ratio) * minimum, maximum)
    if throughput1 > throughput2:
        throughput, ratio = throughput1, math.ceil(ratio)
    else:
        throughput, ratio = throughput2, math.floor(ratio)
    wafer1_num, wafer2_num = wafer_num / (1 + ratio), wafer_num * ratio / (1 + ratio)
    return throughput, math.ceil(wafer1_num), math.floor(wafer2_num)


class InstanceHandler0:

    def __init__(self, recipe):
        self.__recipe = recipe
        self.__tool_time_duration = recipe.get_tool_time_duration()
        self.__instances, self.__instance = list(), None

    def initialize_instances(self, num, seed=0):
        random.seed(seed)
        self.__instances = [
            [
                [Decimal(
                    random.uniform(float(step_time_duration.get_minimum()), float(step_time_duration.get_maximum()))) \
                     .quantize(Decimal("0.00"), ROUND_HALF_UP) for step_time_duration in wafer_type_time_duration
                 ] for wafer_type_time_duration in self.__tool_time_duration
            ] for _ in range(num)
        ]

    def update_instance(self, idx):
        self.__instances[idx] = [
            [Decimal(
                random.uniform(float(step_time_duration.get_minimum()), float(step_time_duration.get_maximum()))) \
                 .quantize(Decimal("0.00"), ROUND_HALF_UP) for step_time_duration in wafer_type_time_duration
             ] for wafer_type_time_duration in self.__tool_time_duration
        ]

    def handling(self, wafer_num, idx):
        formula = copy.deepcopy(self.__recipe)
        formula.__class__ = Formula0
        self.__instance = self.__instances[idx]

        """
        generate experiment time for each chamber
        """
        chamber_process_times = [0 for _ in range(formula.get_chamber_num() + 1)]
        for i, wafer_type_process_time in enumerate(self.__instance):
            for j, step_process_time in enumerate(wafer_type_process_time):
                chamber_indexes = formula.get_chamber_indexes(i, j)
                for chamber_index in chamber_indexes:
                    chamber_process_times[chamber_index] = step_process_time
        formula.set_chamber_process_times(chamber_process_times)

        """
        get the indexes and maximum workload of chambers with maximum experiment time
        """
        maximum_indexes, maximum_process_times, maximum_workloads = [0, 0], [0.0, 0.0], [0.0, 0.0]
        for i, wafer_type_process_times in enumerate(self.__instance):
            for j, process_time in enumerate(wafer_type_process_times):
                if process_time >= maximum_process_times[i]:
                    maximum_process_times[i] = process_time
                    maximum_workloads[i] = process_time + formula.get_rotate_time() + formula.get_pick_time() + formula.get_place_time()
                    maximum_indexes[i] = max(formula.get_chamber_indexes(i, j))
        formula.set_maximum_workloads(maximum_workloads)
        formula.set_maximum_indexes(maximum_indexes)

        """
        determine the number of wafers for each wafer type and the throughput 
        """
        if maximum_workloads[0] > maximum_workloads[1]:
            throughput, wafer_num1, wafer_num2 = determined_by_css(maximum_workloads[0], maximum_workloads[1], wafer_num)
        else:
            throughput, wafer_num2, wafer_num1 = determined_by_css(maximum_workloads[1], maximum_workloads[0], wafer_num)
        formula.set_wafer_nums([None, wafer_num1, wafer_num2])
        formula.set_throughput(throughput)
        return formula
