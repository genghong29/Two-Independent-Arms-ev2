from decimal import Decimal

from cn.hong.reinforcement.service.Handler import Handler


class RewardHandler6(Handler):

    def handling(self, model, change):
        print("Reward 6")

        reward = 0
        for _change in change:
            if _change not in {None, 1, 0}:
                cidx = _change[3]
                if cidx != 0:
                    place = model.get_place_for_wafer_processing(cidx=cidx)
                    entry_time, departure_time = place.get_entry_time(0), place.get_departure_time(0)
                    departure_time = 0 if departure_time is None else departure_time
                    reward += (entry_time - departure_time)

        place = model.get_place_for_wafer_processing(cidx=0, idx=1)
        wafer_num = model.get_wafer_num()

        return - reward * Decimal(place.get_token_num() / wafer_num)

