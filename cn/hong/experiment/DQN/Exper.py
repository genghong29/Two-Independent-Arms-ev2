import os

from cn.hong.experiment.DQN.STAT import STAT
from cn.hong.experiment.Expe import Expe

class Exper:

    @staticmethod
    def exper(expe_type, flow_pattern, idx, hidden_dims, seeds, learning_rate, epsilon, wafer_num=50):
        expe_id = expe_type + "_" + flow_pattern + "_" + idx

        model_name = "Tool" + expe_id + ".yaml"
        data_name = "Data" + expe_id + "_" + STAT.DQN_TYPE + ".csv"
        agent_name = "Agent" + expe_id + "_" + STAT.DQN_TYPE + ".pth"

        model_path = os.path.join("Net", expe_type, flow_pattern, model_name)
        data_path = os.path.join(STAT.DQN_TYPE, "data", data_name)
        agent_path = os.path.join(STAT.DQN_TYPE, "agent", agent_name)

        Expe.expe(expe_id, model_path, data_path, agent_path, STAT.DQN_TYPE, hidden_dims, seeds, learning_rate, epsilon, wafer_num)