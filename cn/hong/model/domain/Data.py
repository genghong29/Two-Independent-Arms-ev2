from decimal import Decimal


class Data:

    def __init__(self, actions, path_table, process_routes, move_time, pick_time, place_time):
        self.__actions, self.__path_table, self.__process_routes = actions, path_table, process_routes
        self.__clock, self.__wafer_nums = [None, Decimal(0), Decimal(0)], [None, 0, 0]
        self.__maximum_indexes, self.__maximum_workloads = None, None
        self.__move_time, self.__pick_time, self.__place_time = move_time, pick_time, place_time

    def set_clock(self, aidx: int, clock: Decimal):
        self.__clock[aidx] = clock

    def set_wafer_nums(self, wafer_nums: list):
        self.__wafer_nums = wafer_nums

    def set_maximum_indexes(self, maximum_indexes):
        self.__maximum_indexes = maximum_indexes

    def set_maximum_workloads(self, maximum_workloads):
        self.__maximum_workloads = maximum_workloads

    def get_action_dim(self):
        return len(self.__actions)

    def get_action_index(self, action: tuple):
        for i, ele in enumerate(self.__actions):
            if ele == action:
                return i
        return None

    def get_action(self, aidx: int):
        return self.__actions[aidx]

    def get_path_table(self):
        return self.__path_table

    def get_step_num(self, wtype):
        return len(self.__process_routes[wtype][1:])

    def get_chamber_nums(self, wtype=None, sidx=None):
        if wtype is None and sidx is None:
            return sum(len(chamber_indexes) for process_route in self.__process_routes for chamber_indexes in process_route[1:])
        else:
            return len(self.__process_routes[wtype][sidx])

    def get_wafer_num(self):
        return sum(self.__wafer_nums[1:])

    def get_clock(self, aidx=None):
        return max(self.__clock[1:]) if not aidx else self.__clock[aidx]

    def get_process_routes(self, wtype=None, sidx=None):
        if wtype is not None and sidx is not None:
            return self.__process_routes[wtype][sidx]
        elif wtype is not None and sidx is None:
            return self.__process_routes[wtype]
        elif wtype is None and sidx is None:
            return self.__process_routes
        return None

    def get_wafer_type_and_step_index(self, cidx):
        for i, process_route in enumerate(self.__process_routes):
            for j, chamber_indexes in enumerate(process_route):
                for chamber_index in chamber_indexes:
                    if chamber_index == cidx:
                        return i + 1, j
        return None

    def get_move_time(self):
        return self.__move_time

    def get_pick_time(self):
        return self.__pick_time

    def get_place_time(self):
        return self.__place_time


