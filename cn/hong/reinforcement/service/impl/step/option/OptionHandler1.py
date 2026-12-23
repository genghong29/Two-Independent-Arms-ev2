import copy
from decimal import Decimal

from cn.hong.model.service.Handler import Handler

class OptionHandler1(Handler):

    def __init__(self):
        self.__model = None

    def handling(self, model):
        self.__model = model
        return self.__options()

    def __options(self):
        options, changes = self.__get_effective_options_and_changes()
        if not options:
            options, changes = self.__get_ineffective_options_and_changes()

        self.__model.set_changes(changes)
        print("Option 1")
        return options

    def __get_feasible_actions(self):
        actions, chamber_num = list(), self.__model.get_chamber_nums()

        # from input loadlock to step 1
        if not self.__model.get_place_for_wafer_processing(cidx=0, idx=1).is_empty():
            for j in range(1, chamber_num + 1):
                # the chamber is with step 1 and also empty
                if self.__model.get_transition_for_additive_robot_moving(cidx1=0, cidx2=j, aidx=1) and self.__model.get_place_for_wafer_processing(cidx=j).is_empty():
                    actions.append((0, j))

        # from a chamber to its next chamber
        for i in range(1, chamber_num + 1):
            # the chamber holds a wafer
            if not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
                for j in range(i + 1, chamber_num + 1):
                    # the chamber is with the next step and also empty
                    if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=j, aidx=1) and self.__model.get_place_for_wafer_processing(cidx=j).is_empty():
                        actions.append((i, j))

        # from a step to output loadlock
        for i in range(1, chamber_num + 1):
            # the chamber is with the last step and holds a wafer
            if self.__model.get_transition_for_additive_robot_moving(cidx1=i, cidx2=0, aidx=1) and not self.__model.get_place_for_wafer_processing(cidx=i).is_empty():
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
                res = change
            del copy_model
        return res



