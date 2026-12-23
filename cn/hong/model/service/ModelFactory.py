import copy
from decimal import Decimal, getcontext

from cn.hong.model.domain.Data import Data
from cn.hong.model.service.NamingFactory import NamingFactory
from cn.hong.model.domain.Duration import Duration
from cn.hong.net.domain.Net import Net
from cn.hong.net.service.NetFactory import NetFactory
from cn.hong.reinforcement.domain.DBS_ESS_Env import DBS_ESS_Env
from cn.hong.reinforcement.domain.DBS_Env import DBS_Env
from cn.hong.reinforcement.domain.DQN_Env import DQN_Env
from cn.hong.model.domain.Model import Model
from cn.hong.reinforcement.domain.ESS_Env import ESS_Env
from cn.hong.reinforcement.STAT import STAT
from cn.hong.reinforcement.domain.MSS_ESS_Env import MSS_ESS_Env
from cn.hong.reinforcement.domain.MSS_Env import MSS_Env

getcontext().prec = STAT.PREC


class ModelFactory:

    @staticmethod
    def create_chamber_petri_net(cidx: int, pick_time: Decimal, place_time: Decimal):
        """
        the method is used to create a PC by using some places and transitions
        """
        chamber_petri_net = Net()
        zi11 = NetFactory.create_place(NamingFactory.naming_place_for_before_loading(cidx=cidx, aidx=1))
        zi12 = NetFactory.create_place(NamingFactory.naming_place_for_before_loading(cidx=cidx, aidx=2))

        pi = NetFactory.create_place(NamingFactory.naming_place_for_wafer_processing(cidx=cidx))

        qi1 = NetFactory.create_place(NamingFactory.naming_place_for_before_unloading(cidx=cidx, aidx=1))
        qi2 = NetFactory.create_place(NamingFactory.naming_place_for_before_unloading(cidx=cidx, aidx=2))

        zi21 = NetFactory.create_place(NamingFactory.naming_place_for_after_unloading(cidx=cidx, aidx=1))
        zi22 = NetFactory.create_place(NamingFactory.naming_place_for_after_unloading(cidx=cidx, aidx=2))

        r1 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=1))
        r2 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=2))

        vi1 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=1))
        vi2 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=2))

        chamber_petri_net.add_places([zi11, zi12, pi, qi1, qi2, zi21, zi22, r1, r2, vi1, vi2])

        # si11 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=1), lower_time_duration=place_time, output_color={"v" + str(cidx) + "1": None})
        # si12 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=2), lower_time_duration=place_time, output_color={"v" + str(cidx) + "2": None})
        si11 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=1), lower_time_duration=place_time)
        si12 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=2), lower_time_duration=place_time)

        # si21 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=1), lower_time_duration=pick_time, output_color={"v" + str(cidx) + "1": None})
        # si22 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=2), lower_time_duration=pick_time, output_color={"v" + str(cidx) + "2": None})

        si21 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=1), lower_time_duration=pick_time)
        si22 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=2), lower_time_duration=pick_time)


        yi1 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_arriving(cidx=cidx, aidx=1))
        yi2 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_arriving(cidx=cidx, aidx=2))

        chamber_petri_net.add_transitions([si11, si12, si21, si22, yi1, yi2])

        chamber_petri_net.add_arcs(
            [NetFactory.create_activator_arc(zi11, si11), NetFactory.create_activator_arc(si11, vi1),
             NetFactory.create_activator_arc(si11, r1), NetFactory.create_activator_arc(si11, pi),
             NetFactory.create_activator_arc(zi12, si12), NetFactory.create_activator_arc(si12, vi2),
             NetFactory.create_activator_arc(si12, r2), NetFactory.create_activator_arc(si12, pi),
             NetFactory.create_activator_arc(vi1, yi1), NetFactory.create_activator_arc(yi1, qi1),
             NetFactory.create_activator_arc(vi2, yi2), NetFactory.create_activator_arc(yi2, qi2),
             NetFactory.create_activator_arc(qi1, si21), NetFactory.create_activator_arc(pi, si21),
             NetFactory.create_activator_arc(r1, si21), NetFactory.create_activator_arc(si21, vi1),
             NetFactory.create_activator_arc(si21, zi21), NetFactory.create_activator_arc(qi2, si22),
             NetFactory.create_activator_arc(pi, si22), NetFactory.create_activator_arc(r2, si22),
             NetFactory.create_activator_arc(si22, zi22), NetFactory.create_activator_arc(si22, vi2)]
        )
        return chamber_petri_net

    @staticmethod
    def create_chamber_petri_nets(chamber_num: int, pick_time: Decimal, place_time: Decimal):
        return [ModelFactory.create_chamber_petri_net(i + 1, pick_time, place_time) for i in range(chamber_num)]

    @staticmethod
    def create_loadlock_petri_nets(pick_time: Decimal, place_time: Decimal):
        output_loadlock_petri_net, cidx = Net(), 0
        v01 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=1))
        v02 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=2))

        q01 = NetFactory.create_place(NamingFactory.naming_place_for_before_unloading(cidx=cidx, aidx=1))
        q02 = NetFactory.create_place(NamingFactory.naming_place_for_before_unloading(cidx=cidx, aidx=2))

        p01 = NetFactory.create_place(NamingFactory.naming_place_for_wafer_processing(cidx=cidx, idx=1))

        r1 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=1))
        r2 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=2))

        z021 = NetFactory.create_place(NamingFactory.naming_place_for_after_unloading(cidx=cidx, aidx=1))
        z022 = NetFactory.create_place(NamingFactory.naming_place_for_after_unloading(cidx=cidx, aidx=2))

        output_loadlock_petri_net.add_places([v01, v02, q01, q02, p01, r1, r2, z021, z022])

        y01 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_arriving(cidx=cidx, aidx=1))
        y02 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_arriving(cidx=cidx, aidx=2))

        # s021 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=1), lower_time_duration=pick_time, input_color={"p01": None}, output_color={"v01": None})
        # s022 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=2), lower_time_duration=pick_time, input_color={"p01": None}, output_color={"v02": None})

        s021 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=1), lower_time_duration=pick_time, input_color={"p01": None})
        s022 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_unloading(cidx=cidx, aidx=2), lower_time_duration=pick_time, input_color={"p01": None})

        output_loadlock_petri_net.add_transitions([y01, y02, s021, s022])

        output_loadlock_petri_net.add_arcs(
            [NetFactory.create_activator_arc(v01, y01), NetFactory.create_activator_arc(y01, q01),
             NetFactory.create_activator_arc(v02, y02), NetFactory.create_activator_arc(y02, q02),
             NetFactory.create_activator_arc(q01, s021), NetFactory.create_activator_arc(p01, s021),
             NetFactory.create_activator_arc(r1, s021), NetFactory.create_activator_arc(s021, v01),
             NetFactory.create_activator_arc(s021, z021), NetFactory.create_activator_arc(p01, s022),
             NetFactory.create_activator_arc(q02, s022), NetFactory.create_activator_arc(r2, s022),
             NetFactory.create_activator_arc(s022, v02), NetFactory.create_activator_arc(s022, z022)])

        input_loadlock_petri_net = Net()
        z011 = NetFactory.create_place(NamingFactory.naming_place_for_before_loading(cidx=cidx, aidx=1))
        z012 = NetFactory.create_place(NamingFactory.naming_place_for_before_loading(cidx=cidx, aidx=2))

        v01 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=1))
        v02 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=2))

        r1 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=1))
        r2 = NetFactory.create_place(NamingFactory.naming_place_for_robot_availability(aidx=2))

        p02 = NetFactory.create_place(NamingFactory.naming_place_for_wafer_processing(cidx=cidx, idx=2))

        input_loadlock_petri_net.add_places([z011, z012, v01, v02, r1, r2, p02])

        s011 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=1), lower_time_duration=place_time)
        s012 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_loading(cidx=cidx, aidx=2), lower_time_duration=place_time)

        input_loadlock_petri_net.add_transitions([s011, s012])

        input_loadlock_petri_net.add_arcs(
            [NetFactory.create_activator_arc(z011, s011), NetFactory.create_activator_arc(s011, p02),
             NetFactory.create_activator_arc(s011, v01), NetFactory.create_activator_arc(s011, r1),
             NetFactory.create_activator_arc(z012, s012), NetFactory.create_activator_arc(s012, v02),
             NetFactory.create_activator_arc(s012, p02), NetFactory.create_activator_arc(s012, r2)]
        )

        return [output_loadlock_petri_net, input_loadlock_petri_net]

    @staticmethod
    def create_robot_arm_for_chamber_petri_net(aidx: int, pre_cidx: int, cidx: int, next_cidx: int, move_time: Decimal):
        robot_arm_for_chamber_petri_net = Net()
        vi = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx))
        vi1 = NetFactory.create_place(NamingFactory.naming_place_for_locating(cidx=cidx, aidx=aidx))
        robot_arm_for_chamber_petri_net.add_places([vi, vi1])

        r1 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_moving(cidx1=pre_cidx, cidx2=cidx, aidx=aidx), lower_time_duration=move_time)
        r2 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_moving(cidx1=cidx, cidx2=pre_cidx, aidx=aidx), lower_time_duration=move_time)

        robot_arm_for_chamber_petri_net.add_transitions([r1, r2])

        robot_arm_for_chamber_petri_net.add_arcs([
            NetFactory.create_activator_arc(r1, vi1), NetFactory.create_activator_arc(vi1, r2),
            NetFactory.create_activator_arc(vi, r1), NetFactory.create_activator_arc(r2, vi)
        ])

        r1 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_moving(cidx1=cidx, cidx2=next_cidx, aidx=aidx), lower_time_duration=move_time)
        r2 = NetFactory.create_transition(NamingFactory.naming_transition_for_robot_moving(cidx1=next_cidx, cidx2=cidx, aidx=aidx), lower_time_duration=move_time)

        robot_arm_for_chamber_petri_net.add_transitions([r1, r2])

        robot_arm_for_chamber_petri_net.add_arcs([
            NetFactory.create_activator_arc(vi1, r1), NetFactory.create_activator_arc(r2, vi1),
            NetFactory.create_activator_arc(r1, vi), NetFactory.create_activator_arc(vi, r2)
        ])

        return robot_arm_for_chamber_petri_net

    @staticmethod
    def create_robot_arms_petri_net(chamber_number: int, move_time: Decimal):
        tmp = [chamber_number] + [i for i in range(chamber_number + 1)] + [0]

        robot_arm_for_chamber_petri_nets = [
            ModelFactory.create_robot_arm_for_chamber_petri_net(i + 1, tmp[j - 1], tmp[j], tmp[j + 1], move_time)
            for i in range(2) for j in range(1, chamber_number + 2)]

        robot_arms_petri_net = NetFactory.merge_petri_nets(*robot_arm_for_chamber_petri_nets)
        return robot_arms_petri_net

    @staticmethod
    def create_wafer_type_petri_net(wafer_type: int, process_route: list, robot_arms_petri_net,
                                    loadlock_petri_nets: list, chamber_petri_nets: list):
        wafer_type_petri_net = NetFactory.merge_petri_nets(robot_arms_petri_net)
        wafer_type_petri_net = NetFactory.merge_petri_nets(wafer_type_petri_net, *loadlock_petri_nets)
        wafer_type_petri_net = NetFactory.merge_petri_nets(wafer_type_petri_net, *chamber_petri_nets)
        for i in process_route[1]:
            for j in range(1, 3):
                # x0ij = NetFactory.create_transition(NamingFactory.naming_transition_for_additive_robot_moving(cidx1=0, cidx2=i, aidx=j), input_color={"z02" + str(j): wafer_type})
                x0ij = NetFactory.create_transition(NamingFactory.naming_transition_for_additive_robot_moving(cidx1=0, cidx2=i, aidx=j))
                wafer_type_petri_net.add_transition(x0ij)

                vij = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_locating(cidx=i, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(vij, x0ij))
                z02j = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_after_unloading(cidx=0, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(z02j, x0ij))
                zi1j = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_before_loading(cidx=i, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(x0ij, zi1j))

        for pre_chamber_indexes, chamber_indexes in zip(process_route[1:-1], process_route[2:]):
            for i in chamber_indexes:
                for j in pre_chamber_indexes:
                    for k in range(1, 3):
                        xjik = NetFactory.create_transition(NamingFactory.naming_transition_for_additive_robot_moving(cidx1=j, cidx2=i, aidx=k))
                        wafer_type_petri_net.add_transition(xjik)

                        vik = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_locating(cidx=i, aidx=k))
                        wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(vik, xjik))
                        zj2k = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_after_unloading(cidx=j, aidx=k))
                        wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(zj2k, xjik))
                        zi1k = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_before_loading(cidx=i, aidx=k))
                        wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(xjik, zi1k))

        for i in process_route[-1]:
            for j in range(1, 3):
                xi0j = NetFactory.create_transition(NamingFactory.naming_transition_for_additive_robot_moving(cidx1=i, cidx2=0, aidx=j))
                wafer_type_petri_net.add_transition(xi0j)

                v0j = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_locating(cidx=0, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(v0j, xi0j))
                zi2j = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_after_unloading(cidx=i, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(zi2j, xi0j))
                z01j = wafer_type_petri_net.get_place(NamingFactory.naming_place_for_before_loading(cidx=0, aidx=j))
                wafer_type_petri_net.add_arc(NetFactory.create_activator_arc(xi0j, z01j))

        return wafer_type_petri_net

    @staticmethod
    def create_tool_petri_net(wafer_type_petri_nets):
        tool_petri_net = NetFactory.merge_petri_nets(*wafer_type_petri_nets)

        # add tokens to places
        # the availabilities of robot arms
        for i in range(1, 3):
            tool_petri_net.get_place(NamingFactory.naming_place_for_robot_availability(aidx=i)).set_tokens(1)

        return tool_petri_net

    @staticmethod
    def create_environments(net, chamber_num: int, process_routes: list, move_time, pick_time, place_time):

        path_table = [[[k for k in range(i, j + 1)] if i <= j else [k for k in range(i, chamber_num + 1)] + [k for k in range(0, j + 1)] for j in range(chamber_num + 1)] for i in range(chamber_num + 1)]
        actions = [(idx1, idx2) for process_route in process_routes for idx1s, idx2s in zip(process_route, process_route[1:] + [[0]]) for idx1 in idx1s for idx2 in idx2s] + [None, 1, 0]

        data = Data(actions, path_table, process_routes, move_time, pick_time, place_time)

        model = Model(net, data)
        dqn_env, ess_env, mss_ess_env, dbs_ess_env = DQN_Env(copy.deepcopy(model)), ESS_Env(copy.deepcopy(model)), MSS_ESS_Env(copy.deepcopy(model)), DBS_ESS_Env(copy.deepcopy(model))

        mss_env, dbs_env = MSS_Env(copy.deepcopy(model)), DBS_Env(copy.deepcopy(model))

        return dqn_env, ess_env, mss_ess_env, dbs_ess_env, mss_env, dbs_env

    @staticmethod
    def create_tool_time_duration(process_routes: list, wafer_type_time_ranges: list):
        tool_time_duration = [[], [Duration(Decimal(0), Decimal(0))], [Duration(Decimal(0), Decimal(0))]]
        for i, (wafer_type_time_range, process_route) in enumerate(zip(wafer_type_time_ranges[1:], process_routes[1:])):
            tool_time_duration[i + 1].extend([Duration(*wafer_type_time_range) for _ in process_route[1:]])

        return tool_time_duration
