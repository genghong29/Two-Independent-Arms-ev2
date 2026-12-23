from abc import ABC, abstractmethod


class Handler(ABC):

    @abstractmethod
    def handling(self, **kwargs):
        pass
