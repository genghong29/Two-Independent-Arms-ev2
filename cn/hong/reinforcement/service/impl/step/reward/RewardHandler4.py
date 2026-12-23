from decimal import Decimal

from cn.hong.reinforcement.service.Handler import Handler


class RewardHandler4(Handler):

    def handling(self, model, clock):
        taken_time = model.get_clock() - clock
        wafer_num = model.get_wafer_num()
        place = model.get_place_for_wafer_processing(cidx=0, idx=1)
        print("Reward 4")
        if place.is_empty():
            return - taken_time
        else:
            return - taken_time * Decimal(place.get_token_num() / wafer_num)

