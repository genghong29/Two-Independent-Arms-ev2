from decimal import Decimal, getcontext

from cn.hong.net.domain.Arc import Arc
from cn.hong.net.STAT import STAT
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class InhibitorArc(Arc):

    def __init__(self, place, transition):
        super().__init__(place, transition, STAT.Place_To_Transition, 0)

    def __str__(self):
        return super().__str__()

    def is_enabled_before_transition(self, debug, clock: Decimal, color=None):
        return super().get_place().is_empty()

    def is_enabled_after_transition(self, debug):
        pass

    def enabling_before_transition(self, clock: Decimal, color=None):
        pass

    def enabling_after_transition(self, clock, color=None):
        pass

