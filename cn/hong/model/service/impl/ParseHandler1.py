from decimal import Decimal, getcontext

import yaml

from cn.hong.model.domain.Info1 import Info1
from cn.hong.model.service.Handler import Handler
from cn.hong.reinforcement.STAT import STAT

getcontext().prec = STAT.PREC


class ParseHandler1(Handler):

    def handling(self, file_path):
        with (open(file_path, "r") as f):
            file = yaml.safe_load(f)
            info = Info1(Decimal(str(file.get("pick_time"))), Decimal(str(file.get("place_time"))),
                         Decimal(str(file.get("move_time"))))

            for i in range(2):
                wafer_type_map = file.get("type-" + str(i + 1) + "_wafer")
                step_num = int(wafer_type_map.get("step_num"))
                chamber_num = int(wafer_type_map.get("chamber_num"))
                time_range = wafer_type_map.get("time_range").split(" ")
                info.set_chamber_num(i + 1, chamber_num)
                info.set_time_range(Decimal(time_range[0]), Decimal(time_range[1]))
                process_route = [[0]]
                for j in range(step_num):
                    chamber_idx_str = wafer_type_map.get("step" + str(j + 1)).split(" ")
                    process_route.append(list(map(lambda s: int(s[2:]), chamber_idx_str)))
                info.set_process_route(process_route)

            return info
