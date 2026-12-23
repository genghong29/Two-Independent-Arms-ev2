from cn.hong.reinforcement.service.Handler import Handler

class EnvToStringHandler(Handler):

    def __init__(self):
        super().__init__()
        self.__model = None

    def handling(self, model):
        self.__model = model

        string = "Input LoadLock: "
        place = self.__model.get_place_for_wafer_processing(cidx=0, idx=1)
        for i in range(2):
            string += str(place.get_token_num(i)) + ", "
        string += "\n"

        place = self.__model.get_place_for_locating(cidx=0, idx=2)
        string += "Output LoadLock: " + str(place.get_token_num()) + "\n"
        for i in range(2):
            string += "Robot Arm " + str(i + 1) + ": \n"
            string += "\tLocation: " + str(self.__model.get_location(i + 1)) + "\n"
            string += "\tToken Num: " + str(self.__model.get_token_num_held_by_robot(aidx=i + 1)) + "\n"
            string += "\tClock: " + str(self.__model.get_clock(i + 1)) + "\n"

        chamber_num = self.__model.get_chamber_num()

        for i in range(chamber_num):
            place = self.__model.get_place_for_wafer_processing(cidx=i + 1)
            string += "Chamber " + str(i + 1) + ": \n"
            string += "\tToken Num: " + str(place.get_token_num()) + "\n"

        return string