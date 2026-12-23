import copy

from cn.hong.model.service.impl.InitializeHandler1 import InitializeHandler1
from cn.hong.reinforcement.service.impl.step.StepHandler214 import StepHandler214
from cn.hong.reinforcement.domain.Env import Env


class DQN_Env(Env):

    def __init__(self, model):
        super().__init__(model)
        self.__initial_handler = InitializeHandler1()
        self.__step_handler = StepHandler214()

    def get_state_dim(self):
        return self.__step_handler.get_state_dim(super().get_model())

    def reset(self, formula, debug=False):
        super().reset(formula, debug)
        model = super().get_model()
        self.__initial_handler.handling(model, formula)
        return self.__step_handler.handling(model)

    def step(self, choice, debug):
        model = super().get_model()
        clock = copy.deepcopy(model.get_clock())
        change = model.get_change(choice)
        model.run(change, debug)
        state, option, done, reward = self.__step_handler.handling(model, clock=clock)
        # state, option, done, reward = self.__step_handler.handling(model, change=change)
        return state, option, done, reward
