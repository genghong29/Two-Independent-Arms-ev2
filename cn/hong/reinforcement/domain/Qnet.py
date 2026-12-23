import torch
import torch.nn.functional as F


class Qnet(torch.nn.Module):
    """只有一层隐藏层的 Q 网络"""

    def __init__(self, state_dim, hidden_dims, action_dim):
        super(Qnet, self).__init__()
        self.__fcs = torch.nn.ModuleList()
        self.__fcs.append(torch.nn.Linear(state_dim, hidden_dims[0]))
        for dim1, dim2 in zip(hidden_dims[:-1], hidden_dims[1:]):
            self.__fcs.append(torch.nn.Linear(dim1, dim2))
        self.__fc1 = torch.nn.Linear(hidden_dims[-1], action_dim)
        self.__fc2 = torch.nn.Linear(hidden_dims[-1], action_dim)

    def forward(self, x):
        for fc in self.__fcs:
            x = F.relu(fc(x))
        return self.__fc1(x), self.__fc2(x)
