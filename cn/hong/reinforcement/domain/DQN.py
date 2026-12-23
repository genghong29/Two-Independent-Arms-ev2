import copy

import numpy as np
import torch.optim
import torch.nn.functional as F

from cn.hong.reinforcement.domain.Qnet import Qnet
from cn.hong.reinforcement.domain.VAnet import VAnet


class DQN:

    def __init__(self, state_dim, hidden_dims, action_dim, learning_rate, gamma, epsilon, update_period, instance_num, device, dqn_type="DQN"):
        self.__action_dim, self.__device = action_dim, device
        if dqn_type == "DuelingDQN":
            self.__q_net = VAnet(state_dim, hidden_dims, self.__action_dim).to(self.__device)
            self.__target_q_net = VAnet(state_dim, hidden_dims, self.__action_dim).to(self.__device)
        else: # DoubleDQN or DQN
            self.__q_net = Qnet(state_dim, hidden_dims, self.__action_dim).to(self.__device)  # Q net
            self.__target_q_net = Qnet(state_dim, hidden_dims, self.__action_dim).to(self.__device)  # target Q net
        self.__optimizer = torch.optim.Adam(self.__q_net.parameters(), lr=learning_rate)  # Adam optimizer
        self.__gamma, self.__epsilon, self.__update_period, self.__learning_rate = gamma, epsilon, update_period, learning_rate

        self.__instance_num, self.__state_dict = instance_num, self.__q_net.state_dict()
        self.__dqn_type = dqn_type

    def save_q_net(self, addr):
        torch.save(self.__q_net, addr)

    def load_q_net(self, addr):
        self.__q_net = torch.load(addr, map_location=self.__device, weights_only=False)

    def train(self, cnt, state, option):
        print("Epsilon", self.__epsilon, "Learning Rate", self.__learning_rate)
        epsilon = max(0, self.__epsilon * (1 - cnt / (0.8 * self.__instance_num * self.__update_period)))
        if np.random.random() < epsilon:  # epsilon-greedy strategy
            choice = option[np.random.randint(len(option))]
        else:
            state = torch.tensor(state, dtype=torch.float).to(self.__device)
            q_value1s, q_value2s = self.__q_net(state)
            q_values = [q_value1s[idx1].item() + q_value2s[idx2].item() for (idx1, idx2) in option]
            choice = option[q_values.index(max(q_values))]
        return choice

    def test(self, state, option):
        state = torch.tensor(state, dtype=torch.float).to(self.__device)
        q_value1s, q_value2s = self.__q_net(state)
        q_values = [q_value1s[idx1].item() + q_value2s[idx2].item() for (idx1, idx2) in option]
        choice = option[q_values.index(max(q_values))]
        return choice

    def get_actor_state_dict(self):
        return self.__q_net.state_dict()

    def get_q_values(self, state, option):
        state = torch.tensor(state, dtype=torch.float).to(self.__device)
        option = torch.tensor(option, dtype=torch.int).to(self.__device)
        return self.__q_net(state).index_select(dim=0, index=option).item()

    def take_topk_q_values_and_choices(self, k, state, option):
        state = torch.tensor(state, dtype=torch.float).to(self.__device)
        option = copy.deepcopy(option)
        q_value1s, q_value2s = self.__q_net(state)
        q_values = [q_value1s[idx1].item() + q_value2s[idx2].item() for (idx1, idx2) in option]
        max_q_values, choices = list(), list()
        for _ in range(k):
            idx = q_values.index(max(q_values))
            max_q_values.append(q_values[idx])
            choices.append(option[idx])
            q_values.pop(idx), option.pop(idx)
        return max_q_values, choices

    def __get_q_values(self, q_values1s, q_values2s, options):
        res = [
            [q_values1[sub_option[0]].item() + q_values2[sub_option[1]].item() if sub_option != (0, 0) else -1
            for sub_option in option] for q_values1, q_values2, option in zip(q_values1s, q_values2s, options)
        ]
        return torch.tensor(res, dtype=torch.float).to(self.__device)


    def update(self, cnt, transition_dict):
        options = transition_dict["options"]
        max_len = max(len(option) for option in options)
        pad_options = tuple(option + [(0, 0)] * (max_len - len(option)) for option in options)

        states = torch.tensor(transition_dict["states"], dtype=torch.float).to(self.__device)
        options = torch.tensor(pad_options, dtype=torch.int).to(self.__device)
        choices = torch.tensor(transition_dict["choices"], dtype=torch.int64).view(-1, 2).to(self.__device)
        rewards = torch.tensor(transition_dict["rewards"], dtype=torch.float).view(-1, 1).to(self.__device)
        next_states = torch.tensor(transition_dict["next_states"], dtype=torch.float).to(self.__device)
        dones = torch.tensor(transition_dict["dones"], dtype=torch.float).view(-1, 1).to(self.__device)

        # Q value
        q_value1s, q_value2s = self.__q_net(states)
        q_values = q_value1s.gather(dim=1, index=choices[:, 0].unsqueeze(1)) + q_value2s.gather(dim=1, index=choices[:, 1].unsqueeze(1))

        # the maximum of Q values of target Q net on the next state
        next_q_value1s, next_q_value2s = self.__q_net(next_states)
        next_q_values = self.__get_q_values(next_q_value1s, next_q_value2s, options)

        if self.__dqn_type == "DoubleDQN":
            max_choices = next_q_values.max(1)[1].view(-1, 1)
            target_next_q_value1s, target_next_q_value2s = self.__target_q_net(next_states)
            target_next_q_values = self.__get_q_values(target_next_q_value1s, target_next_q_value2s, options)
            max_next_q_values = target_next_q_values.gather(1, max_choices)
        else:
            max_next_q_values = next_q_values.max(1)[0].view(-1, 1)

        q_targets = rewards + self.__gamma * max_next_q_values * (1 - dones)  # TD error target
        dqn_loss = torch.mean(F.mse_loss(q_values, q_targets))  # squared L2 norm
        self.__optimizer.zero_grad()  # reset the gradients of all the model's learnable parameters to zero
        dqn_loss.backward()  # back propagation to update parameters
        self.__optimizer.step()  # a single optimization step based on the computed gradients

        if cnt % self.__update_period == 0:
            self.__target_q_net.load_state_dict(self.__q_net.state_dict())  # update target Q net
        # self.__count += 1

    def set_actor_state_dict(self, state_dict):
        self.__q_net.load_state_dict(state_dict)
