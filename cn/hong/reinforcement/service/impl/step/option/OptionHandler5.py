import copy
from decimal import Decimal

from cn.hong.model.service.Handler import Handler

class OptionHandler5(Handler):

    def __init__(self):
        self.__model = None

    def handling(self, model):
        self.__model = model
        return self.__options()

    def __options(self):
        options, changes = self.__get_effective_options_and_changes()
        # string = "#1 "
        # for option in options:
        #     string += str(self.__model.get_action(option[0])) + "-" + str(self.__model.get_action(option[1])) + " "
        # print(string)

        if len(options) == 0:
            options, changes = self.__get_ineffective_options_and_changes()
            # string = "#2 "
            # for option in options:
            #     string += str(self.__model.get_action(option[0])) + "-" + str(self.__model.get_action(option[1])) + " "
            # print(string)

        self.__model.set_changes(changes)
        print("Option 5")
        return options

    def __get_effective_options_and_changes(self):
        changes, chamber_num, wafer_type_num = dict(), self.__model.get_chamber_nums(), 2

        # from input loadlock to step 1 and from step 1 to step 2

        p01 = self.__model.get_place_for_wafer_processing(cidx=0, idx=1)

        for i in range(wafer_type_num):
            wtype = i + 1
            if not p01.is_empty(color=wtype):
                step_num = self.__model.get_step_num(wtype=wtype)
                process_routes2 = self.__model.get_process_routes(wtype, 1)
                for cidx21 in process_routes2:
                    place21 = self.__model.get_place_for_wafer_processing(cidx=cidx21)

                    if place21.is_empty():
                        for cidx22 in process_routes2:
                            place22 = self.__model.get_place_for_wafer_processing(cidx=cidx22)
                            if not place22.is_empty():
                                if step_num >= 2:
                                    process_routes3 = self.__model.get_process_routes(wtype, 2)
                                    for cidx3 in process_routes3:
                                        place3 = self.__model.get_place_for_wafer_processing(cidx=cidx3)
                                        if place3.is_empty():
                                            action1, action2 = (0, cidx21), (cidx22, cidx3)
                                            key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                            changes[key] = self.__get_minimum_change(action1, action2)
                                else:
                                    action1, action2 = (0, cidx21), (cidx22, 0)
                                    key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                    changes[key] = self.__get_minimum_change(action1, action2)
                    else:
                        cidx22 = cidx21

                        if step_num >= 2:
                            process_routes3 = self.__model.get_process_routes(wtype, 2)
                            for cidx3 in process_routes3:
                                place3 = self.__model.get_place_for_wafer_processing(cidx=cidx3)
                                if place3.is_empty():
                                    action1, action2 = (0, cidx21), (cidx22, cidx3)
                                    key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                    changes[key] = self.__get_minimum_change(action1, action2)
                        else:
                            action1, action2 = (0, cidx21), (cidx22, 0)
                            key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                            changes[key] = self.__get_minimum_change(action1, action2)

        if len(changes) != 0:
            return [key for key, value in changes.items() if value is not None], {key: value for key, value in changes.items() if value is not None}

        # from step i to step i + 1 and from step i + 1 to step i + 2
        # from the last second step to the last step and from the last step to the output loadlock

        for i in range(wafer_type_num):
            wtype, temp = i + 1, dict()
            step_num = self.__model.get_step_num(wtype)
            if step_num >= 2:
                for j in range(step_num - 2):

                    if len(temp) != 0:
                        break

                    sidx1 = j + 1
                    process_routes1 = self.__model.get_process_routes(wtype, sidx1)
                    for cidx1 in process_routes1:
                        place1 = self.__model.get_place_for_wafer_processing(cidx=cidx1)
                        if not place1.is_empty():
                            sidx2 = sidx1 + 1
                            process_routes2 = self.__model.get_process_routes(wtype, sidx2)
                            for cidx21 in process_routes2:
                                place21 = self.__model.get_place_for_wafer_processing(cidx=cidx21)

                                if place21.is_empty():
                                    for cidx22 in process_routes2:
                                        place22 = self.__model.get_place_for_wafer_processing(cidx=cidx22)
                                        if not place22.is_empty():
                                            if step_num >= 3:
                                                sidx3 = sidx2 + 1
                                                process_routes3 = self.__model.get_process_routes(wtype, sidx3)
                                                for cidx3 in process_routes3:
                                                    place3 = self.__model.get_place_for_wafer_processing(cidx=cidx3)
                                                    if place3.is_empty():
                                                        action1, action2 = (cidx1, cidx21), (cidx22, cidx3)
                                                        key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                                        temp[key] = self.__get_minimum_change(action1, action2)

                                            elif step_num == 2:
                                                action1, action2 = (cidx1, cidx21), (cidx22, 0)
                                                key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                                temp[key] = self.__get_minimum_change(action1, action2)
                                else:
                                    cidx22 = cidx21
                                    if step_num >= 3:
                                        sidx3 = sidx2 + 1
                                        process_routes3 = self.__model.get_process_routes(wtype, sidx3)
                                        for cidx3 in process_routes3:
                                            place3 = self.__model.get_place_for_wafer_processing(cidx=cidx3)
                                            if place3.is_empty():
                                                action1, action2 = (cidx1, cidx21), (cidx22, cidx3)
                                                key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                                temp[key] = self.__get_minimum_change(action1, action2)

                                    elif step_num == 2:
                                        action1, action2 = (cidx1, cidx21), (cidx22, 0)
                                        key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
                                        temp[key] = self.__get_minimum_change(action1, action2)
            changes = changes | temp


        # from the last step to the output loadlock and from the input loadlock to step 1
        # for i in range(wafer_type_num):
        #     wtype = i + 1
        #     step_num = self.__model.get_step_num(wtype=wtype)
        #     sidx1 = step_num
        #     process_routes1 = self.__model.get_process_routes(wtype, sidx1)
        #     for cidx1 in process_routes1:
        #         place1 = self.__model.get_place_for_wafer_processing(cidx=cidx1)
        #         if not place1.is_empty() and not self.__model.get_place_for_wafer_processing(cidx=0, idx=1).is_empty():
        #             process_routes3 = self.__model.get_process_routes(wtype, 1)
        #             for cidx3 in process_routes3:
        #                 place3 = self.__model.get_place_for_wafer_processing(cidx=cidx3)
        #                 if place3.is_empty():
        #                     action1, action2 = (cidx1, 0), (0, cidx3)
        #                     key = (self.__model.get_action_index(action1), self.__model.get_action_index(action2))
        #                     changes[key] = self.__get_minimum_change(action1, action2)


        return [key for key, value in changes.items() if value is not None], {key: value for key, value in changes.items() if value is not None}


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

        if len(actions) != 0:
            return actions

        # from a chamber to its next chamber
        for i in range(1, chamber_num + 1):
            # the chamber holds a wafer
            if not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
                for j in range(i + 1, chamber_num + 1):
                    # the chamber is with the next step and also empty
                    if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=j, aidx=1) is not None and self.__model.get_place_for_wafer_processing(cidx=j).is_empty():
                        actions.append((i, j))

        if len(actions) != 0:
            return actions

        # from a step to output loadlock
        for i in range(1, chamber_num + 1):
            # the chamber is with the last step and holds a wafer
            if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=0, aidx=1) is not None and not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
                actions.append((i, 0))

        return actions

    def __get_ineffective_options_and_changes(self):
        actions, clock, changes = self.__get_feasible_actions(),  self.__model.get_clock(), dict()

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
        clock, minimum, res = self.__model.get_clock(), Decimal("inf"), None
        if action1 in {None, 1, 0}:
            changes = [(action1, (d1, action2[0], d2, action2[1])) for d1 in range(2) for d2 in range(2)]
        elif action2 in {None, 1, 0}:
            changes = [((d1, action1[0], d2, action1[1]), action2) for d1 in range(2) for d2 in range(2)]
        else:
            changes = [((d1, action1[0], d2, action1[1]), (d3, action2[0], d4, action2[1])) for d1 in range(2) for d2 in range(2) for d3 in range(2) for d4 in range(2)]

        for change in changes:
            copy_model = copy.deepcopy(self.__model)
            done = copy_model.run(change, False)
            taken_time = copy_model.get_clock() - clock
            if done and taken_time < minimum:
                res, minimum = change, taken_time
            del copy_model
        return res



