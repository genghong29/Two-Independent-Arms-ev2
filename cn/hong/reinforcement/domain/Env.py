from cn.hong.reinforcement.service.impl.EnvToStringHandler import EnvToStringHandler


class Env:

    def __init__(self, model):
        self.__model = model


    def __str__(self):
        return EnvToStringHandler().handling(self.__model)

    def get_model(self):
        return self.__model

    def get_action_dim(self):
        return self.__model.get_action_dim()

    def get_state_dim(self):
        pass

    def reset(self, formula, debug):
        self.__model.start()


    def step(self, choices, debug):
        pass

    def close(self):
        return self.__model.close()