from abc import abstractmethod, ABC


class Arc(ABC):

    def __init__(self, place, transition, direction: int, weight: int):
        self.__place, self.__transition = place, transition
        self.__direction, self.__weight = direction, weight

    def __eq__(self, other):
        return isinstance(other, Arc) \
            and self.__place.get_alias() == other.get_place().get_alias() \
            and self.__transition.get_alias() == other.get_transition().get_alias() \
            and self.__direction == other.get_direction()

    def __str__(self):
        astr = ""
        astr += self.__place.get_alias() + " -> " + self.__transition.get_alias() if self.__direction else \
            self.__transition.get_alias() + " -> " + self.__place.get_alias()
        return astr + ": " + str(self.__weight)

    def get_place(self):
        return self.__place

    def get_transition(self):
        return self.__transition

    def get_direction(self):
        return self.__direction

    def set_place(self, place):
        self.__place = place

    def set_transition(self, transition):
        self.__transition = transition

    def get_weight(self):
        return self.__weight

    @abstractmethod
    def is_enabled_before_transition(self, debug, clock, color=None):
        pass

    @abstractmethod
    def is_enabled_after_transition(self, debug):
        pass

    @abstractmethod
    def enabling_before_transition(self, clock, color=None):
        pass

    @abstractmethod
    def enabling_after_transition(self, clock, color=None):
        pass
