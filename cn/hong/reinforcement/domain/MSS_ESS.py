class MSS_ESS:

    def __init__(self):
        pass

    def test(self, option):
        sorted_option = sorted(option, key=lambda x: x[1])
        return sorted_option[0][0]
