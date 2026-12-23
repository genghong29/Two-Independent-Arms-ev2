import time
from collections import deque
from decimal import Decimal, getcontext

from cn.hong.model.service.NamingFactory import NamingFactory
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class Model:

    def __init__(self, net, data):
        self.__net, self.__data = net, data
        self.__start_time, self.__changes = None, None

    def get_transition(self, alias):
        return self.__net.get_transition(alias)

    def get_place_for_wafer_processing(self, **kwargs):
        return self.__net.get_place(NamingFactory.naming_place_for_wafer_processing(**kwargs))

    def get_place_for_locating(self, **kwargs):
        return self.__net.get_place(NamingFactory.naming_place_for_locating(**kwargs))

    def get_place_for_before_unloading(self, **kwargs):
        return self.__net.get_place(NamingFactory.naming_place_for_before_unloading(**kwargs))

    def get_place_for_before_loading(self, **kwargs):
        return self.__net.get_place(NamingFactory.naming_place_for_before_loading(**kwargs))

    def get_place_for_robot_availability(self, **kwargs):
        return self.__net.get_place(NamingFactory.naming_place_for_robot_availability(**kwargs))

    def get_transition_for_robot_loading(self, **kwargs):
        return self.__net.get_transition(NamingFactory.naming_transition_for_robot_loading(**kwargs))

    def get_transition_for_robot_unloading(self, **kwargs):
        return self.__net.get_transition(NamingFactory.naming_transition_for_robot_unloading(**kwargs))

    def get_transition_for_robot_moving(self, **kwargs):
        return self.__net.get_transition(NamingFactory.naming_transition_for_robot_moving(**kwargs))

    def get_transition_for_additive_robot_moving(self, **kwargs):
        return self.__net.get_transition(NamingFactory.naming_transition_for_additive_robot_moving(**kwargs))


    def set_clock(self, aidx: int, clock: Decimal):
        self.__data.set_clock(aidx, clock)

    def set_wafer_nums(self, wafer_nums: list):
        self.__data.set_wafer_nums(wafer_nums)

    def set_maximum_indexes(self, maximum_indexes):
        self.__data.set_maximum_indexes(maximum_indexes)

    def set_maximum_workloads(self, maximum_workloads):
        self.__data.set_maximum_workloads(maximum_workloads)

    def get_chamber_nums(self, wtype=None, sidx=None):
        return self.__data.get_chamber_nums(wtype, sidx)

    def get_wafer_num(self):
        return self.__data.get_wafer_num()

    def get_clock(self, aidx=None):
        return self.__data.get_clock(aidx)

    def get_action_dim(self):
        return self.__data.get_action_dim()

    def get_action_index(self, action: tuple):
        return self.__data.get_action_index(action)

    def get_action(self, aidx: int):
        return self.__data.get_action(aidx)

    def get_process_routes(self, wtype=None, sidx=None):
        return self.__data.get_process_routes(wtype, sidx)

    def get_step_num(self, wtype):
        return self.__data.get_step_num(wtype)

    def get_wafer_type_and_step_index(self, cidx):
        return self.__data.get_wafer_type_and_step_index(cidx)

    def get_move_time(self):
        return self.__data.get_move_time()

    def get_pick_time(self):
        return self.__data.get_pick_time()

    def get_place_time(self):
        return self.__data.get_place_time()



    def get_change(self, option):
        return self.__changes[option]

    def set_changes(self, changes):
        self.__changes = changes

    def start(self):
        self.__start_time = time.time()

    def close(self):
        throughput = Decimal(self.__data.get_wafer_num()) / self.__data.get_clock()
        return throughput

    def get_token_num_held_by_robot(self, aidx):
        place = self.get_place_for_robot_availability(aidx=aidx)
        return 0 if place.is_empty() else 1

    def get_location(self, aidx: int):
        chamber_num = self.__data.get_chamber_nums()
        for i in range(chamber_num + 1):
            if not self.get_place_for_locating(aidx=aidx, cidx=i).is_empty():
                return i

        for i in range(chamber_num + 1):
            if not self.get_place_for_before_unloading(aidx=aidx, cidx=i).is_empty():
                return i

        for i in range(chamber_num + 1):
            if not self.get_place_for_before_loading(aidx=aidx, cidx=i).is_empty():
                return i

        return None


    def run(self, change, debug=False):
        aidx, done = None, True
        queues = self.__get_transition_identifier_queues(change)
        while True:
            if not aidx:
                if queues[1] and queues[2]:
                    aidx = 1 if self.__data.get_clock(1) <= self.__data.get_clock(2) else 2
                elif queues[1] or queues[2]:
                    aidx = 1 if queues[1] else 2
                else:  # all the actions of two robot arms have been executed
                    break
            elif len(queues[aidx]) == 0 or queues[aidx][0] is None:
                # a robot arm waits for another robot arm executing
                # another robot arm has no action to execute or another robot arm is also waiting
                done = False
                break

            queue = queues[aidx]
            if not queue[0]:
                queue.popleft()
                continue
            else:
                (alias, dest), source = queue.popleft(), self.get_location(aidx)
                transition, enabling_time = self.__net.get_transition(alias), self.__get_enabling_time(aidx, alias)
                enabled_time = enabling_time + transition.get_lower_time_duration()

                is_enabled = transition.is_enabled(False, enabling_time)


                if is_enabled:
                    transition.enabling(enabling_time)
                    self.__data.set_clock(aidx, enabled_time)
                    aidx = None
                else:
                    # the firing of the transition should be delayed
                    if alias[0] == "r":
                        queue.extendleft([(alias, dest), None])
                        aidx = 3 - aidx
                        continue
                    else:
                        done = False
                        break

        return done

    def __get_enabling_time(self, aidx: int, alias: str):
        pre_arcs = self.__net.get_transition(alias).get_pre_arcs()
        res = max([arc.get_place().get_completed_time(0) if not arc.get_place().is_empty() else 0 for arc in pre_arcs])
        return max(res, self.__data.get_clock(aidx))

    def __get_transition_identifier_queues(self, change):
        queues, chamber_num = [None for _ in range(3)], self.__data.get_chamber_nums()
        adjacent = [chamber_num] + [i for i in range(chamber_num + 1)] + [0]
        for i, action in enumerate(change):
            self.__done_before_action_performed(i + 1, action)
            source = self.get_location(i + 1)
            if action is None:
                queues[i + 1] = deque()
            elif action == 0:
                queues[i + 1] = self.__get_moving_transition_identifier_sequence(i + 1, source, 0, adjacent[source + 2])
            elif action == 1:
                queues[i + 1] = self.__get_moving_transition_identifier_sequence(i + 1, source, 1, adjacent[source])
            else:
                queues[i + 1] = self.__get_backward_transition_identifier_sequence(i + 1, source,  *action)
        return queues


    def __get_backward_transition_identifier_sequence(self, aidx, source, direct1, dest1, direct2, dest2):
        queue = deque()
        queue.extend(self.__get_moving_transition_identifier_sequence(aidx, source, direct1, dest1))
        queue.extend([("y" + str(dest1) + str(aidx), dest2), ("s" + str(dest1) + "2" + str(aidx), dest1)])

        queue.extend(self.__get_moving_transition_identifier_sequence(aidx, dest1, direct2, dest2))
        queue.extend([("x" + str(dest1) + str(dest2) + str(aidx), dest2), ("s" + str(dest2) + "1" + str(aidx), dest2)])
        return queue

    def __get_moving_transition_identifier_sequence(self, aidx: int, source: int, direct: bool, dest: int):
        queue = deque()
        if source != dest:
            path_table = self.__data.get_path_table()
            # True： anticlockwise; False: clockwise
            path = path_table[source][dest] if not direct else path_table[dest][source][::-1]
            # if direct:
            #     print("&&&", direct, source, dest, path)
            # else:
            #     print("&&&", direct, source, dest, path)
            for cidx1, cidx2 in zip(path[:-1], path[1:]):
                queue.append(("r" + str(cidx1) + str(cidx2) + str(aidx), cidx2))
        return queue

    def __done_before_action_performed(self, aidx: int, action: tuple):
        if action not in {None, 0, 1} and action[1] == 0:
            wtype = 1 if action[3] in self.__data.get_process_routes(1, 1) else 2
            self.get_transition_for_robot_unloading(cidx=0, aidx=aidx).set_input_color(NamingFactory.naming_place_for_wafer_processing(cidx=0, idx=1), wtype)
