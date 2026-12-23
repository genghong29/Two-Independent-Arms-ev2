from decimal import Decimal, getcontext
from cn.hong.net.domain.Arc import Arc
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class ActivatorArc(Arc):

    def __init__(self, place, transition, direction: bool, weight: int):
        super().__init__(place, transition, direction, weight)

    def __str__(self):
        return super().__str__()

    def is_enabled_before_transition(self, debug, clock=None, color=None):
        place = super().get_place()
        if debug:
            print("\t\t", color, place.get_token_num(color), super().get_weight(), place.get_token_num(color) >= super().get_weight())
        if place.get_token_num(color) >= super().get_weight():
            if debug:
                print("\t\t", (clock is None or place.if_time_constraint_is_satisfied(debug, clock, color)))
            if clock is None or place.if_time_constraint_is_satisfied(debug, clock, color):
                return True
        return False

    def is_enabled_after_transition(self, debug):
        place = super().get_place()
        if debug:
            print("\t\t", place.get_token_num(), super().get_weight(), place.get_capacity())
        return True if place.get_token_num() + super().get_weight() <= place.get_capacity() else False

    def enabling_before_transition(self, clock: Decimal, color=None):
        super().get_place().pop_tokens(super().get_weight(), clock, color)

    def enabling_after_transition(self, clock: Decimal, color=None):
        super().get_place().add_tokens(super().get_weight(), clock, color)
