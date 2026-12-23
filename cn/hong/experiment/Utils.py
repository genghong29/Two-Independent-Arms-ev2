import sys
import csv
import time
import copy
from tqdm import tqdm

from cn.hong.reinforcement.domain.ReplayBuffer import ReplayBuffer
from cn.hong.reinforcement.domain.NoOptionError import NoOptionError


class Utils:

    @staticmethod
    def training_DQN(expe_id, data_file, agent_file, instance_handler, dqn_env, dqn, instance_num, wafer_num,
                     buffer_size=10000, minimal_size=500, batch_size=64, instance_update_period=20):

        cnt1, max_throughput = 0, float("-inf")
        replay_buffer, actor_state_dict = ReplayBuffer(buffer_size), dqn.get_actor_state_dict()
        column_name = ["Instance Number", "Throughput", "Max Throughput"]


        with open(data_file, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(column_name)
            while cnt1 < instance_num * instance_update_period:
                with tqdm(total=instance_update_period, desc="Iteration %d" % (cnt1 // instance_update_period + 1)) as pbar:
                    for _ in range(instance_update_period):
                        formula, copy_dqn_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(dqn_env)
                        state, option, done = copy_dqn_env.reset(formula, False)

                        cnt2 = 0
                        while not done:
                            choice = dqn.train(cnt1, state, option)
                            next_state, next_option, done, reward = copy_dqn_env.step(choice, False)
                            replay_buffer.add(state, option, choice, reward, next_state, done)

                            cnt2 += 1
                            print(expe_id, "train-", cnt1, "-", cnt2, "choice:", choice, "next state:", next_state, "next option:", next_option, "done:", done, "reward:", reward, "\n")
                            state, option = next_state, next_option


                        throughput = copy_dqn_env.close()
                        writer.writerow([cnt1, throughput, max_throughput])
                        if throughput > max_throughput:
                            max_throughput, actor_state_dict = throughput, copy.deepcopy(dqn.get_actor_state_dict())

                        if replay_buffer.size() > minimal_size:
                            b_states, b_options, b_choices, b_rewards, b_next_states, b_dones = replay_buffer.sample(batch_size)
                            transition_dict = {"states": b_states, "options": b_options, "choices": b_choices, "rewards": b_rewards, "next_states": b_next_states, "dones": b_dones}
                            dqn.update(cnt1, transition_dict)

                        if cnt1 % instance_update_period == 0:
                            instance_handler.update_instance(cnt1 % instance_num)
                            pbar.set_postfix({"period": "%d" % (cnt1 / instance_update_period), "maximum throughput": "%.3f" % max_throughput})

                        cnt1 += 1
                        pbar.update(1)

        dqn.set_actor_state_dict(actor_state_dict)
        dqn.save_q_net(agent_file)
        return dqn



    @staticmethod
    def testing_DQN(expe_id, data_file, instance_handler, dqn_env, dqn, ess_env, ess, mss_ess_env, mss_ess, dbs_ess_env, dbs_ess, mss_env, mss, dbs_env, dbs, instance_num, wafer_num):
        cnt1, gap1s, gap2s, gap3s, gap4s, gap5s = 0, list(), list(), list(), list(), list()
        column_name = ["Instance Number", "DQN Throughput", "ESS Throughput", "MSS_ESS Throughput", "DBS_ESS Throughput", "MSS Throughput", "DBS Throughput", "GAP1", "GAP2", "GAP3", "GAP4", "GAP5"]

        with open(data_file, "a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(column_name)
            while cnt1 <= instance_num:
                formula, copy_dqn_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(dqn_env)
                state, option, done = copy_dqn_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = dqn.test(state, option)
                    next_state, next_option, done, reward = copy_dqn_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next state:", next_state, "next option:", next_option, "done:", done, "reward:", reward, "\n")
                    state, option = next_state, next_option


                dqn_throughput = copy_dqn_env.close()

                print("Earliest Starting Strategy")

                formula, copy_ess_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(ess_env)
                option, done = copy_ess_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = ess.test(option)
                    next_option, done = copy_ess_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next option:", next_option, "done:", done, "\n")
                    option = next_option


                ess_throughput = copy_ess_env.close()

                print("Modified Swap Sequence + Earliest Starting Strategy")

                formula, copy_mss_ess_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(mss_ess_env)
                option, done = copy_mss_ess_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = mss_ess.test(option)
                    next_option, done = copy_mss_ess_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next option:", next_option, "done:", done, "\n")
                    option = next_option


                mss_ess_throughput = copy_mss_ess_env.close()

                print("Dual-Backward Sequence + Earliest Starting Strategy")

                formula, copy_dbs_ess_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(dbs_ess_env)
                option, done = copy_dbs_ess_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = dbs_ess.test(option)
                    next_option, done = copy_dbs_ess_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next option:", next_option, "done:", done, "\n")
                    option = next_option

                dbs_ess_throughput = copy_dbs_ess_env.close()

                print("Modified Swap Sequence")

                formula, copy_mss_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(mss_env)
                option, done = copy_mss_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = mss.test(option)
                    next_option, done = copy_mss_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next option:", next_option, "done:", done, "\n")
                    option = next_option

                mss_throughput = copy_mss_env.close()

                print("Dual-Backward Sequence")

                formula, copy_dbs_env = instance_handler.handling(wafer_num, cnt1 % instance_num), copy.deepcopy(dbs_env)
                option, done = copy_dbs_env.reset(formula, False)

                cnt2 = 0
                while not done:
                    choice = dbs.test(option)
                    next_option, done = copy_dbs_env.step(choice, False)

                    cnt2 += 1
                    print(expe_id, "test-", cnt1, "-", cnt2, "choice:", choice, "next option:", next_option, "done:", done, "\n")
                    option = next_option

                dbs_throughput = copy_dbs_env.close()

                cnt1 += 1

                gap1, gap2, gap3 = (dqn_throughput - ess_throughput) / ess_throughput, (dqn_throughput - mss_ess_throughput) / mss_ess_throughput, (dqn_throughput - dbs_ess_throughput) / dbs_ess_throughput
                gap4, gap5 = (dqn_throughput - mss_throughput) / mss_throughput, (dqn_throughput - dbs_throughput) / dbs_throughput
                gap1s.append(gap1), gap2s.append(gap2), gap3s.append(gap3), gap4s.append(gap4), gap5s.append(gap5)

                writer.writerow([cnt1, dqn_throughput, ess_throughput, mss_ess_throughput, dbs_ess_throughput, gap1, gap2, gap3, gap4, gap5])


            writer.writerow([cnt1 + 1, sum(gap1s) / cnt1, sum(gap2s) / cnt1, sum(gap3s) / cnt1, sum(gap4s) / cnt1, sum(gap5s) / cnt1])


