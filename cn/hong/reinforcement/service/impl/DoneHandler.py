from cn.hong.model.service.Handler import Handler


class DoneHandler(Handler):

    def handling(self, model):
        place = model.get_place_for_wafer_processing(cidx=0, idx=2)
        return place.get_capacity() == place.get_token_num()