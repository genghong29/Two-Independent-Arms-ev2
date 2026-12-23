import copy
import math
from decimal import Decimal, getcontext, ROUND_HALF_UP
import random

from cn.hong.model.domain.Formula1 import Formula1
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class InstanceHandler2:

    def __init__(self, recipe):
        self.__recipe, self.__instances, self.__instance = recipe, list(), None
        self.__tool_time_duration, self.__process_routes = recipe.get_tool_time_duration(), recipe.get_process_routes()

    def initialize_instances(self, num, seed=0):
        print("Instance Handler2")
        random.seed(seed)
        self.__instances = \
        [
            [
                [
                    Decimal(random.uniform(float(step_time_duration.get_minimum()), float(step_time_duration.get_maximum())) * len(chamber_indexes)).quantize(Decimal("0.00"), ROUND_HALF_UP)
                    for step_time_duration, chamber_indexes in zip(wafer_type_time_duration[1:], process_route[1:])
                ] for wafer_type_time_duration, process_route in zip(self.__tool_time_duration[1:], self.__process_routes[1:])
            ] for _ in range(num)
        ]


    def update_instance(self, idx):
        print("Instance Handler2")
        self.__instances[idx] = \
        [
            [
                Decimal(random.uniform(float(step_time_duration.get_minimum()), float(step_time_duration.get_maximum())) * len(chamber_indexes)).quantize(Decimal("0.00"), ROUND_HALF_UP)
                for step_time_duration, chamber_indexes in zip(wafer_type_time_duration[1:], process_route[1:])
            ] for wafer_type_time_duration, process_route in zip(self.__tool_time_duration[1:], self.__process_routes[1:])
        ]

    def handling(self, wafer_num, idx):
        formula = copy.deepcopy(self.__recipe)
        formula.__class__ = Formula1
        self.__instance = self.__instances[idx]

        chamber_process_times = [0 for _ in range(formula.get_chamber_num() + 1)]
        for wafer_type_process_time, process_route in zip(self.__instance, self.__process_routes[1:]):
            for step_process_time, chamber_indexes in zip(wafer_type_process_time, process_route[1:]):
                for chamber_index in chamber_indexes:
                    chamber_process_times[chamber_index] = step_process_time
        formula.set_chamber_process_times(chamber_process_times)

        maximum_workloads = [0.0, 0.0]
        for i, (wafer_type_process_time, process_route) in enumerate(zip(self.__instance, self.__process_routes[1:])):
            for step_process_time, chamber_indexes in zip(wafer_type_process_time, process_route[1:]):
                workload = step_process_time / len(chamber_indexes)
                if workload >= maximum_workloads[i]:
                    maximum_workloads[i] = workload

        wafer_nums = [None, math.ceil(wafer_num * maximum_workloads[1] / sum(maximum_workloads)), math.floor(wafer_num * maximum_workloads[0] / sum(maximum_workloads))]
        formula.set_wafer_nums(wafer_nums)

        return formula

