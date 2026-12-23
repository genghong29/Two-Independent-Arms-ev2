import copy
from decimal import Decimal

from cn.hong.model.service.Handler import Handler


class OptionHandler2(Handler):

    def __init__(self):
        self.__model = None

    def handling(self, model):
        self.__model, self.__shift_to_time = model, dict()
        return self.__options()

    def __options(self):
        options, changes = self.__get_effective_options_and_changes()
        if not options:
            options, changes = self.__get_ineffective_options_and_changes()

        self.__model.set_changes(changes)
        print("Option 2")
        return options

    def __get_feasible_actions(self):
        actions, chamber_num, wafer_type_num = list(), self.__model.get_chamber_nums(), 2

        # from input loadlock to step 1
        p01 = self.__model.get_place_for_wafer_processing(cidx=0, idx=1)
        for i in range(wafer_type_num):
            wtype = i + 1
            if not p01.is_empty(wtype):
                process_route = self.__model.get_process_routes(wtype, 1)
                for cidx in process_route:
                    place = self.__model.get_place_for_wafer_processing(cidx=cidx)
                    if place.is_empty():
                        actions.append((0, cidx))


        # from a chamber to its next chamber
        for i in range(1, chamber_num + 1):
            # the chamber holds a wafer
            if not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
                for j in range(i + 1, chamber_num + 1):
                    # the chamber is with the next step and also empty
                    if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=j, aidx=1) is not None and self.__model.get_place_for_wafer_processing(cidx=j).is_empty():
                        actions.append((i, j))

        # from a step to output loadlock
        for i in range(1, chamber_num + 1):
            # the chamber is with the last step and holds a wafer
            if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=0, aidx=1) is not None and not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
                actions.append((i, 0))

        return actions

    def __get_effective_options_and_changes(self):
        actions, clock, changes = self.__get_feasible_actions(), self.__model.get_clock(), dict()
        for _action1 in actions:
            for _action2 in actions:
                if (_action1[0] == 0 and _action2[0] == 0 and _action1[1] != _action2[1]) or (_action1[0] != _action2[0] and _action1[1] == 0 and _action2[1] == 0) or (_action1[0] != _action2[0] and _action1[1] != _action2[1]):
                    key = (self.__model.get_action_index(_action1), self.__model.get_action_index(_action2))
                    changes[key] = self.__get_minimum_change(_action1, _action2)

        return [key for key, value in changes.items() if value is not None], {key: value for key, value in changes.items() if value is not None}

    def __get_ineffective_options_and_changes(self):
        actions, clock, changes = self.__get_feasible_actions(), self.__model.get_clock(), dict()
        for _action1 in actions:
            for _action2 in [None, 1, 0]:
                key = (self.__model.get_action_index(_action1), self.__model.get_action_index(_action2))
                changes[key] = self.__get_minimum_change(_action1, _action2)

        for _action1 in [None, 1, 0]:
            for _action2 in actions:
                key = (self.__model.get_action_index(_action1), self.__model.get_action_index(_action2))
                changes[key] = self.__get_minimum_change(_action1, _action2)

        return [key for key, value in changes.items() if value is not None], {key: value for key, value in changes.items() if value is not None}

    def __get_minimum_change(self, action1, action2):
        clock, res = self.__model.get_clock(), None
        if action1 in {None, 1, 0}:
            changes = [(action1, (d1, action2[0], d2, action2[1])) for d1 in range(2) for d2 in range(2)]
            wtype21, sidx21 = self.__model.get_wafer_type_and_step_index(action2[0])
            wtype22, sidx22 = self.__model.get_wafer_type_and_step_index(action2[1])
            shift = (action1, wtype21, sidx21, sidx22)
        elif action2 in {None, 1, 0}:
            changes = [((d1, action1[0], d2, action1[1]), action2) for d1 in range(2) for d2 in range(2)]
            wtype11, sidx11 = self.__model.get_wafer_type_and_step_index(action1[0])
            wtype12, sidx12 = self.__model.get_wafer_type_and_step_index(action1[1])
            shift = (wtype11, sidx11, sidx12, action2)
        else:
            changes = [((d1, action1[0], d2, action1[1]), (d3, action2[0], d4, action2[1])) for d1 in range(2) for d2 in range(2) for d3 in range(2) for d4 in range(2)]
            wtype11, sidx11 = self.__model.get_wafer_type_and_step_index(action1[0])
            wtype12, sidx12 = self.__model.get_wafer_type_and_step_index(action1[1])
            wtype21, sidx21 = self.__model.get_wafer_type_and_step_index(action2[0])
            wtype22, sidx22 = self.__model.get_wafer_type_and_step_index(action2[1])
            shift = (wtype11, sidx11, sidx12, wtype21, sidx21, sidx22)

        for change in changes:
            copy_model = copy.deepcopy(self.__model)
            done = copy_model.run(change, False)
            time = copy_model.get_clock() - clock
            if done and \
                    (shift not in self.__shift_to_time or (shift in self.__shift_to_time and time < self.__shift_to_time[shift])):
                self.__shift_to_time[shift], res = time, change
            del copy_model
        return res


