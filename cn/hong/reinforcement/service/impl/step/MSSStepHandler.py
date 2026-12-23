import copy

from cn.hong.reinforcement.service.impl.step.StepHandler import StepHandler
from cn.hong.reinforcement.service.impl.step.option.OptionHandler5 import OptionHandler5


class MSSStepHandler(StepHandler):

    def __init__(self):
        super().__init__()

    def handling(self, model):
        new_option, clock = list(), model.get_clock()
        done = super().handling(model)
        option = OptionHandler5().handling(model)
        for _option in option:
            copy_model = copy.deepcopy(model)
            copy_model.run(model.get_change(_option), debug=False)
            time = copy_model.get_clock() - clock
            new_option.append((_option, time))
        return new_option, done
