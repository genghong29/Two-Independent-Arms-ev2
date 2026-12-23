class Info0:

    def __init__(self):
        self.__alias_map = dict()
        self.__edges = list()

    def add_vertex(self, vertex):
        self.__alias_map[vertex.get_alias()] = vertex

    def add_edge(self, edge):
        self.__edges.append(edge)

    def get_alias_map(self):
        return self.__alias_map

    def get_vertex_by_alias(self, alias):
        return self.__alias_map.get(alias, None)

    def get_edges(self):
        return self.__edges
