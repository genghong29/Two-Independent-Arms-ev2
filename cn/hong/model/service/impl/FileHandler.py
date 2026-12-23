from cn.hong.model.service.Handler import Handler
from cn.hong.model.service.impl.ParseHandler1 import ParseHandler1
from cn.hong.model.service.impl.ModelingHandler import ModelingHandler


class FileHandler(Handler):

    def handling(self, path):
        return ModelingHandler().handling(ParseHandler1().handling(path))