import copy

from cn.hong.net.domain.ActivatorArc import ActivatorArc
from cn.hong.net.domain.InhibitorArc import InhibitorArc
from cn.hong.net.domain.Net import Net
from cn.hong.net.domain.Place import Place
from cn.hong.net.service.PlaceBuilder import PlaceBuilder
from cn.hong.net.service.TransitionBuilder import TransitionBuilder
from cn.hong.net.STAT import STAT


class NetFactory:

    @staticmethod
    def create_place(alias, **kwargs):
        """
        **kwargs:
        alias: str
        capacity: int
        input_color: int
        output_color: int
        lower_time_duration: float
        upper_time_duration: float
        """

        return PlaceBuilder(alias) \
            .set_capacity(kwargs.get("capacity", None)) \
            .set_lower_time_duration(kwargs.get("lower_time_duration", None)) \
            .build()

    @staticmethod
    def create_transition(alias, **kwargs):
        return TransitionBuilder(alias) \
            .set_input_color(kwargs.get("input_color", None)) \
            .set_output_color(kwargs.get("output_color", None)) \
            .set_lower_time_duration(kwargs.get("lower_time_duration", None)) \
            .build()

    @staticmethod
    def create_activator_arc(vertex1, vertex2, weight: int = 1):
        """
        vertex1: transition or place
        vertex2: transition or place
        an arc from vertex1 to vertex2
        """
        if isinstance(vertex1, Place):
            activator_arc = ActivatorArc(vertex1, vertex2, STAT.Place_To_Transition, weight)
        else:
            activator_arc = ActivatorArc(vertex2, vertex1, STAT.Transition_To_Place, weight)
        vertex1.add_post_arc(activator_arc), vertex2.add_pre_arc(activator_arc)
        return activator_arc

    @staticmethod
    def create_inhibitor_arc(place, transition):
        inhibitor_arc = InhibitorArc(place, transition)
        place.add_post_arc(inhibitor_arc), transition.add_pre_arc(inhibitor_arc)
        return inhibitor_arc

    @staticmethod
    def merge_petri_nets(*args):
        res = Net()

        for petri_net in args:
            petri_net = copy.deepcopy(petri_net)
            for place in petri_net.get_places():
                place = copy.deepcopy(place)
                if not res.is_with_place(place):
                    res.add_place(place)

            for transition in petri_net.get_transitions():
                transition = copy.deepcopy(transition)
                if not res.is_with_transition(transition):
                    res.add_transition(transition)

            for arc in petri_net.get_arcs():
                arc = copy.deepcopy(arc)
                if not res.is_with_arc(arc):
                    place, transition = res.get_place(arc.get_place().get_alias()), \
                        res.get_transition(arc.get_transition().get_alias())
                    arc.set_place(place), arc.set_transition(transition)
                    if arc.get_direction():
                        place.add_post_arc(arc), transition.add_pre_arc(arc)
                    else:
                        place.add_pre_arc(arc), transition.add_post_arc(arc)
                    res.add_arc(arc)

        return res
