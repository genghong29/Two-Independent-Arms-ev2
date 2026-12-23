from cn.hong.reinforcement.service.Handler import Handler
from cn.hong.reinforcement.service.impl.DoneHandler import DoneHandler

class StepHandler(Handler):

    def __init__(self):
        super().__init__()

    def get_state_dim(self, model):
        pass

    def handling(self, model):
        return DoneHandler().handling(model)