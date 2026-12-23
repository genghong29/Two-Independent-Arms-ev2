

class Recipe:

    def __init__(self, chamber_num, process_routes, pick_time, place_time, move_time, tool_time_duration):
        self.__chamber_num = chamber_num
        self.__process_routes = process_routes
        self.__pick_time = pick_time
        self.__place_time = place_time
        self.__move_time = move_time
        self.__tool_time_duration = tool_time_duration

    def __str__(self):
        return str(self.__chamber_num) + " " + str(self.__process_routes) + " " + str(self.__pick_time) + " " \
                + str(self.__place_time) + " " + str(self.__move_time)

    def get_chamber_num(self):
        return self.__chamber_num

    def get_process_routes(self, wtype=None, sidx=None):
        if wtype is None and sidx is None:
            return self.__process_routes
        else:
            return self.__process_routes[wtype][sidx]

    def get_pick_time(self):
        return self.__pick_time

    def get_place_time(self):
        return self.__place_time

    def get_rotate_time(self):
        return self.__chamber_num * self.__move_time

    def get_parallel_chamber_num(self, wtype, sidx):
        return len(self.__process_routes[wtype][sidx])

    def get_tool_time_duration(self):
        return self.__tool_time_duration


