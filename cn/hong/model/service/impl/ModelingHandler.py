from cn.hong.model.service.ModelFactory import ModelFactory
from cn.hong.model.domain.Recipe import Recipe
from cn.hong.model.service.Handler import Handler
from cn.hong.model.service.impl.InstanceHandler1 import InstanceHandler1
from cn.hong.model.service.impl.InstanceHandler2 import InstanceHandler2


class ModelingHandler(Handler):

    def handling(self, info):
        chamber_num, pick_time, place_time = sum(info.get_chamber_nums()[1:]), info.get_pick_time(), info.get_place_time()
        move_time = info.get_move_time()

        chamber_petri_nets = ModelFactory.create_chamber_petri_nets(chamber_num, pick_time, place_time)

        loadlock_petri_nets = ModelFactory.create_loadlock_petri_nets(pick_time, place_time)

        robot_arms_petri_net = ModelFactory.create_robot_arms_petri_net(chamber_num, info.get_move_time())

        wafer_type_petri_nets = [ModelFactory.create_wafer_type_petri_net(i + 1, info.get_process_routes(i + 1), robot_arms_petri_net, loadlock_petri_nets, chamber_petri_nets) for i in range(2)]

        tool_petri_net = ModelFactory.create_tool_petri_net(wafer_type_petri_nets)

        tool_time_duration = ModelFactory.create_tool_time_duration(info.get_process_routes(), info.get_time_ranges())

        recipe = Recipe(chamber_num, info.get_process_routes(), pick_time, place_time, move_time, tool_time_duration)

        dqn_env, ess_env, mss_ess_env, dbs_ess_env, mss_env, dbs_env = ModelFactory.create_environments(tool_petri_net, chamber_num, info.get_process_routes(), move_time, pick_time, place_time)

        instance_handler = InstanceHandler1(recipe)
        # instance_handler = InstanceHandler2(recipe)

        return dqn_env, ess_env, mss_ess_env, dbs_ess_env, mss_env, dbs_env, instance_handler
