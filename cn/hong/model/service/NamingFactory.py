class NamingFactory:

    @staticmethod
    def to_string1(**kwargs):
        if kwargs.get("string", None) is not None:
            string = str(kwargs.get("string"))
        elif kwargs.get("cidx", None) is not None and kwargs.get("aidx", None) is not None:
            string = str(kwargs.get("cidx")) + str(kwargs.get("aidx"))
        elif kwargs.get("cidx", None) is not None and kwargs.get("idx", None) is not None:
            string = str(kwargs.get("cidx")) + str(kwargs.get("idx"))
        elif kwargs.get("aidx", None) is not None:
            string = str(kwargs.get("aidx"))
        else:
            string = str(kwargs.get("cidx"))
        return string

    @staticmethod
    def to_string2(**kwargs):
        if kwargs.get("string", None) is not None:
            string = str(kwargs.get("string"))
        else:
            string = str(kwargs.get("cidx1")) + str(kwargs.get("cidx2")) + str(kwargs.get("aidx"))
        return string

    @staticmethod
    def naming_place_for_wafer_processing(**kwargs):
        return "p" + NamingFactory.to_string1(**kwargs)

    @staticmethod
    def naming_place_for_before_loading(**kwargs):
        string = NamingFactory.to_string1(**kwargs)
        return "z" + string[0] + "1" + string[1]

    @staticmethod
    def naming_place_for_before_unloading(**kwargs):
        return "q" + NamingFactory.to_string1(**kwargs)

    @staticmethod
    def naming_place_for_after_unloading(**kwargs):
        string = NamingFactory.to_string1(**kwargs)
        return "z" + string[0] + "2" + string[1]

    @staticmethod
    def naming_place_for_locating(**kwargs):
        return "v" + NamingFactory.to_string1(**kwargs)

    @staticmethod
    def naming_transition_for_robot_arriving(**kwargs):
        return "y" + NamingFactory.to_string1(**kwargs)

    @staticmethod
    def naming_transition_for_robot_loading(**kwargs):
        string = NamingFactory.to_string1(**kwargs)
        return "s" + string[0] + "1" + string[1]

    @staticmethod
    def naming_transition_for_robot_unloading(**kwargs):
        string = NamingFactory.to_string1(**kwargs)
        return "s" + string[0] + "2" + string[1]

    @staticmethod
    def naming_transition_for_robot_moving(**kwargs):
        return "r" + NamingFactory.to_string2(**kwargs)

    @staticmethod
    def naming_transition_for_additive_robot_moving(**kwargs):
        return "x" + NamingFactory.to_string2(**kwargs)

    @staticmethod
    def naming_place_for_robot_availability(**kwargs):
        string = NamingFactory.to_string1(**kwargs)
        return "r" + string