import copy


class Token:

    def __init__(self, color=None):
        self.__color = color

    def __deepcopy__(self, memodict={}):
        cls = self.__class__
        res = cls.__new__(cls)
        memodict[id(self)] = res
        for k, v in self.__dict__.items():
            setattr(res, k, copy.deepcopy(v, memodict))
        return res

    def get_color(self):
        return self.__color

    def is_colored(self):
        return self.__color is not None
