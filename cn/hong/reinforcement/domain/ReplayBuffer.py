from collections import deque
import random


class ReplayBuffer:

    def __init__(self, capacity):
        self.__buffer = deque(maxlen=capacity)

    def add(self, state, option, choice, reward, next_state, done):
        self.__buffer.append((state, option, choice, reward, next_state, done))

    def sample(self, batch_size):
        transitions = random.sample(self.__buffer, batch_size)
        states, options, choices, rewards, next_states, dones = zip(*transitions)
        return states, options, choices, rewards, next_states, dones

    def size(self):
        return len(self.__buffer)