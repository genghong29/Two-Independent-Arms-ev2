import torch
import torch.nn.functional as F


class VAnet(torch.nn.Module):

    def __init__(self, state_dim, hidden_dims, action_dim, device):
        super(VAnet, self).__init__()
        self.__fcs = torch.nn.ModuleList()
        self.__fcs.append(torch.nn.Linear(state_dim, hidden_dims[0]))
        for dim1, dim2 in zip(hidden_dims[:-1], hidden_dims[1:]):
            self.__fcs.append(torch.nn.Linear(dim1, dim2))
        self.__fc1_A = torch.nn.Linear(hidden_dims[-1], action_dim)
        self.__fc1_V = torch.nn.Linear(hidden_dims[-1], 1)
        self.__fc2_A = torch.nn.Linear(hidden_dims[-1], action_dim)
        self.__fc2_V = torch.nn.Linear(hidden_dims[-1], 1)

    def forward(self, x):
        for fc in self.__fcs:
            x = F.relu(fc(x))
        fc1_A = self.__fc1_A(F.relu(x))
        fc1_V = self.__fc1_V(F.relu(x))
        fc1_Q = fc1_V + fc1_A - fc1_A.mean(1).view(-1, 1)
        fc2_A = self.__fc2_A(F.relu(x))
        fc2_V = self.__fc2_V(F.relu(x))
        fc2_Q = fc2_V + fc2_A - fc2_A.mean(1).view(-1, 1)
        return fc1_Q, fc2_Q