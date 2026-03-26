from re import S
import numpy as np
import matplotlib.pyplot as plt
import typing 

class BernoulliBandit:
    """ 伯努利多臂老虎机,输入 K 表示拉杆个数 """
    def __init__(self, k:int):
        self.probs = np.random.uniform(size=k) # 每个拉杆的概率
        self.best_idx = int(np.argmax(self.probs))
        self.best_prob = self.probs[self.best_idx]
        self.k = k 

    def step(self,k):
        # 当玩家选择k号拉杆后，更具该老虎机的k号拉杆获得奖励的概率返回1（成功）或者0（失败）
        if np.random.rand() < self.probs[k]:
            return 1
        else:
            return 0



class Solver:
    """ 多臂老虎机算法基本框架 """
    def __init__(self, bandit):
        self.bandit = bandit
        self.counts = np.zeros(self.bandit.k) # 每根拉杆的尝试次数
        self.regret = 0.0 # 当前步骤的懊悔值
        self.actions = [] # 维护一个列表记录每个动作
        self.regrets = [] # 维护一个列表记录每一步累积懊悔

    def update_regrets(self,k):
        # 计算累积懊悔并保存 k为本地动作选择的拉杆
        self.regret += self.bandit.best_prob - self.bandit.probs[k]
        self.regrets.append(self.regret)

    def run_one_step(self):
        # 返回当前动作选择那一根拉杆，有每个具体的策略实现 
        #TODO 
        return NotImplementedError

    def run(self,num_steps):
        # 运行一定次数，num_steps为总运行次数
        for _ in range(num_steps):
            k = self.run_one_step()
            self.counts[k] += 1
            self.update_regrets(k)
            self.actions.append(k)


def main():
    np.random.seed(0)
    K = 10
    bandit_10_arm = BernoulliBandit(K)
   # print(bandit_10_arm.probs)
    print(f"随机生成一个{K}臂伯努利老虎机")
    print(f"该老虎机的最优拉杆是{bandit_10_arm.best_idx}号，其概率为{bandit_10_arm.best_prob:.4f}")
    
def main2():
    np.random.seed(0)
    bandit= BernoulliBandit(10)

    
    solver_instance = Solver(bandit)
    solver_instance.run(10000)

if __name__ == "__main__":
    main()  

