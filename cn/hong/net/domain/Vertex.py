import copy


class Vertex:

    def __init__(self, alias: str):
        self.__alias = alias
        self.__pre_arcs, self.__post_arcs = list(), list()

    def __str__(self):
        return self.__alias

    def get_alias(self):
        return self.__alias

    def add_pre_arc(self, arc):
        self.__pre_arcs.append(arc)

    def add_post_arc(self, arc):
        self.__post_arcs.append(arc)

    def set_pre_arcs(self, arcs):
        self.__pre_arcs = arcs

    def set_post_arcs(self, arcs):
        self.__post_arcs = arcs

    def get_pre_arc_num(self):
        return len(self.__pre_arcs)

    def get_pre_arc(self, idx: int):
        if not self.__pre_arcs \
                or idx < 0 or idx >= len(self.__pre_arcs):
            return None
        return self.__pre_arcs[idx]

    def get_post_arc_num(self):
        return len(self.__post_arcs)

    def get_post_arc(self, idx: int):
        if not self.__post_arcs \
                or idx < 0 \
                or idx >= len(self.__post_arcs):
            return None
        return self.__post_arcs[idx]

    def get_pre_arcs(self):
        return self.__pre_arcs

    def get_post_arcs(self):
        return self.__post_arcs

    def clear_arcs(self):
        self.__pre_arcs, self.__post_arcs = list(), list()
