import copy

from cn.hong.model.service.impl.InitializeHandler1 import InitializeHandler1
from cn.hong.reinforcement.domain.Env import Env
from cn.hong.reinforcement.service.impl.step.DBSStepHandler import DBSStepHandler


class DBS_ESS_Env(Env):

    def __init__(self, model):
        super().__init__(model)
        self.__initialize_handler = InitializeHandler1()
        self.__step_handler = DBSStepHandler()


    def reset(self, formula, debug):
        super().reset(formula, debug)
        model = super().get_model()
        self.__initialize_handler.handling(model, formula)
        return self.__step_handler.handling(model)

    def step(self, choice, debug):
        model = super().get_model()
        before_model = copy.deepcopy(model)
        model.run(model.get_change(choice), debug)
        option, done = self.__step_handler.handling(model)
        after_model = copy.deepcopy(model)
        return option, done