from cn.hong.reinforcement.service.impl.step.StepHandler import StepHandler
from cn.hong.reinforcement.service.impl.step.state.StateHandler1 import StateHandler1
from cn.hong.reinforcement.service.impl.step.reward.RewardHandler4 import RewardHandler4
from cn.hong.reinforcement.service.impl.step.option.OptionHandler2 import OptionHandler2

class StepHandler214(StepHandler):

    def __init__(self):
        super().__init__()

    def get_state_dim(self, model):
        _, state_dim = StateHandler1().handling(model)
        return state_dim

    def handling(self, model, clock=None):
        done = super().handling(model)
        state, _ = StateHandler1().handling(model)
        option = OptionHandler2().handling(model)
        if clock is None:
            return state, option, done
        else:
            return state, option, done, RewardHandler4().handling(model, clock)