import copy


class Net:

    def __init__(self):
        self.__places, self.__transitions, self.__arcs = list(), list(), list()
        self.__place_alias_dict, self.__transition_alias_dict = dict(), dict()

    def __str__(self):
        string = ""
        # for place in self.__places:
        #     string += str(place) + "\n"
        for transition in self.__transitions:
            string += str(transition) + "\n"
        return string

    def __deepcopy__(self, memodict={}):
        cls = self.__class__
        res = cls.__new__(cls)
        memodict[id(self)] = res
        for k, v in self.__dict__.items():
            setattr(res, k, copy.deepcopy(v, memodict))
        if res.__arcs:
            for arc in res.__arcs:
                place = res.get_place(arc.get_place().get_alias())
                transition = res.get_transition(arc.get_transition().get_alias())
                arc.set_place(place), arc.set_transition(transition)
                if arc.get_direction():
                    place.add_post_arc(arc), transition.add_pre_arc(arc)
                else:
                    place.add_pre_arc(arc), transition.add_post_arc(arc)
        return res

    def get_places(self):
        return self.__places

    def get_transitions(self):
        return self.__transitions

    def get_arcs(self):
        return self.__arcs

    def get_place(self, alias: str):
        idx = self.__place_alias_dict.get(alias, None)
        return None if idx is None else self.__places[idx]

    def get_transition(self, alias: str):
        idx = self.__transition_alias_dict.get(alias, None)
        return None if idx is None else self.__transitions[idx]

    def is_with_place(self, place):
        return place.get_alias() in self.__place_alias_dict

    def is_with_transition(self, transition):
        return transition.get_alias() in self.__transition_alias_dict

    def is_with_arc(self, arc):
        return any(ele == arc for ele in self.__arcs)

    def add_places(self, places: list):
        for place in places:
            self.add_place(place)

    def add_place(self, place):
        self.__place_alias_dict[place.get_alias()] = len(self.__places)
        self.__places.append(place)

    def add_transitions(self, transitions: list):
        for transition in transitions:
            self.add_transition(transition)

    def add_transition(self, transition):
        self.__transition_alias_dict[transition.get_alias()] = len(self.__transitions)
        self.__transitions.append(transition)

    def add_arcs(self, arcs: list):
        for arc in arcs:
            self.__arcs.append(arc)

    def add_arc(self, arc):
        self.__arcs.append(arc)


