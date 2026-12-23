import os
import sys

abspath = os.path.abspath(__file__)
dirname = os.path.dirname(abspath)
sys.path.append(os.path.join(os.path.dirname(abspath), "..", "..", "..", "..", "..", ".."))

from cn.hong.experiment.STAT import STAT
from cn.hong.experiment.DQN.Exper import Exper
from cn.hong.experiment.DQN.E_13.STAT13 import STAT13


def main():
    expe_type, hidden_dims, seeds, epsilon = STAT13.EXPE_TYPE, STAT13.HIDDEN_DIMS, STAT13.SEEDS, STAT13.EPSILON
    learning_rate = 2e-3

    Exper.exper(expe_type, "111_111", "10", hidden_dims, seeds, learning_rate, epsilon, wafer_num=30)


if __name__ == "__main__":
    main()