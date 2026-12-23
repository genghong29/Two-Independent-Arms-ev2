import os
import torch
import copy

from cn.hong.model.service.impl.FileHandler import FileHandler
from cn.hong.reinforcement.domain.DBS import DBS
from cn.hong.reinforcement.domain.DBS_ESS import DBS_ESS
from cn.hong.reinforcement.domain.DQN import DQN
from cn.hong.reinforcement.domain.ESS import ESS
from cn.hong.experiment.Utils import Utils
from cn.hong.experiment.STAT import STAT
from cn.hong.reinforcement.domain.MSS import MSS
from cn.hong.reinforcement.domain.MSS_ESS import MSS_ESS


class Expe:

    @classmethod
    def expe(cls, expe_id, model_path, data_path, agent_path, dqn_type, hidden_dims, seeds, learning_rate, epsilon, wafer_num):
        expe_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resource", "experiment")
        model_file = os.path.join(expe_dir, model_path)
        data_file = os.path.join(expe_dir, data_path)
        agent_file = os.path.join(expe_dir, agent_path)

        dqn_env, ess_env, mss_ess_env, dbs_ess_env, mss_env, dbs_env, instance_handler = FileHandler().handling(model_file)

        state_dim, action_dim = dqn_env.get_state_dim(), dqn_env.get_action_dim()
        device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
        instance_num = 200

        copy_dqn_env, copy_instance_handler = copy.deepcopy(dqn_env), copy.deepcopy(instance_handler)
        copy_instance_handler.initialize_instances(instance_num, seeds[0])
        dqn = DQN(state_dim, hidden_dims, action_dim, learning_rate, STAT.GAMMA, epsilon, STAT.WEIGHT_UPDATE_PERIOD, instance_num, device, dqn_type)

        dqn = Utils.training_DQN(expe_id, data_file, agent_file, copy_instance_handler, copy_dqn_env, dqn, instance_num, wafer_num)

        copy_dqn_env, copy_ess_env, copy_mss_ess_env, copy_dbs_ess_env, copy_instance_handler = copy.deepcopy(dqn_env), copy.deepcopy(ess_env), copy.deepcopy(mss_ess_env), copy.deepcopy(dbs_ess_env), copy.deepcopy(instance_handler)
        copy_instance_handler.initialize_instances(instance_num, seeds[1])
        Utils.testing_DQN(expe_id, data_file, copy_instance_handler, copy_dqn_env, dqn, copy_ess_env, ESS(), copy_mss_ess_env, MSS_ESS(), copy_dbs_ess_env, DBS_ESS(), mss_env, MSS(), dbs_env, DBS(), instance_num, wafer_num)