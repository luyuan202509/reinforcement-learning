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


class EpsilonGreedy(Solver):
    """ epsilon 贪婪算法,继承 Solver 类 """
    def __init__(self, bandit,epsilon = 0.01,init_porb = 0.5):
        super(EpsilonGreedy,self).__init__(bandit)
        self.epsilon = epsilon
        # 初始化拉动所有拉杆的期望奖励值 
        self.estimates = np.array([init_porb] * self.bandit.k)

    def run_one_step(self):
        # 策略函数
        if np.random.rand() < self.epsilon:
            # 探索
            k = np.random.randint(self.bandit.k) # 随机选择一根拉杆 
        else:
            # 利用
            k = np.argmax(self.estimates)
        
        # 获取当前动作的奖励并更新策略
        reward = self.bandit.step(k)  # 得到本次动作的奖励
        # 新平均值 = (旧平均值 × 旧计数 + 新数值) / (旧计数 + 1)
        self.estimates[k] = (self.estimates[k] * self.counts[k] + reward) / (self.counts[k] + 1)
        return k
    
    def plot_results(self,solvers,solver_name):
        """生成累积懊悔随时间变化的图像。输入 solvers 是一个列表,列表中的每个元素是一种特定的策略。"""
        for idx,sover in enumerate(solvers):
            time_list = range(len(sover.regrets))
            plt.plot(time_list,sover.regrets,label=solver_name[idx])
    
        plt.xlabel("Time Steps")
        plt.ylabel("Cumulative Regret")
        plt.title(f"{solvers[0].bandit.k}Cumulative Regret of Different Policies")
        plt.legend()
        plt.show()


class DecayingEpsilonGreedy(Solver):
    """ epsilon 值随时间衰减的 epsilon-贪婪算法,继承 Solver 类 """
    def __init__(self, bandit,init_porb = 1.0):
        super(DecayingEpsilonGreedy,self).__init__(bandit)
        self.estimates = np.array([init_porb] * self.bandit.k)
        self.total_count = 0

    def run_one_step(self):
        self.total_count += 1
        #if np.random.random() < 1 / self.total_counts:
        if np.random.random() < 1 / self.total_count: # epsilon 值随时间衰减
            # 探索
            k = np.random.randint(self.bandit.k) # 随机选择一根拉杆 
        else:
            # 利用
            k = np.argmax(self.estimates)
        
        r = self.bandit.step(k)
        self.estimates[k] = 1. /(self.counts[k] + 1) * (r - self.estimates[k])
        return k
    
    def plot_results(self, solvers, solver_name):

        """生成累积懊悔随时间变化的图像。输入 solvers 是一个列表,列表中的每个元素是一种特定的策略。"""
        for idx,sover in enumerate(solvers):
            time_list = range(len(sover.regrets))
            plt.plot(time_list,sover.regrets,label=solver_name[idx])
    
        plt.xlabel("Time Steps")
        plt.ylabel("Cumulative Regret")
        plt.title(f"{solvers[0].bandit.k}Cumulative Regret of Different Policies")
        plt.legend()
        plt.show()

    

def main():
    np.random.seed(0)
    K = 10
    bandit_10_arm = BernoulliBandit(K)
   # print(bandit_10_arm.probs)
    print(f"随机生成一个{K}臂伯努利老虎机")
    print(f"该老虎机的最优拉杆是{bandit_10_arm.best_idx}号，其概率为{bandit_10_arm.best_prob:.4f}")
    
def main2():
    np.random.seed(0)
    K = 10
    bandit_10_arm = BernoulliBandit(K)
    epsilon_greedy_solver = EpsilonGreedy(bandit_10_arm,epsilon=0.01)
    epsilon_greedy_solver.run(5000)
    print(f"epsilon-贪婪算法的累积懊悔为: {epsilon_greedy_solver.regret}")
    epsilon_greedy_solver.plot_results([epsilon_greedy_solver],["EpsilonGreedy"])
def main2_2():
    np.random.seed(0)
    K = 10
    bandit_10_arm = BernoulliBandit(K)
    epsilons = [1e-4, 0.01, 0.1, 0.25, 0.5]
    epsilon_greedy_solver = [EpsilonGreedy(bandit_10_arm, epsilon=e) for e in epsilons]
    epsilon_greedy_solver_names = [f"epsilon = {e}" for e in epsilons]
    cnt = len(epsilons)
    for solver in epsilon_greedy_solver:
        solver.run(5000)
        cnt -= 1
        if cnt == 1:
           solver.plot_results(epsilon_greedy_solver, epsilon_greedy_solver_names)

    
def main3():
    np.random.seed(1)
    K = 10
    bandit_10_arm = BernoulliBandit(K)
    decaying_epsilon_greedy_solver = DecayingEpsilonGreedy(bandit_10_arm)
    decaying_epsilon_greedy_solver.run(5000)
    print('epsilon 值衰减的贪婪算法的累积懊悔为:', decaying_epsilon_greedy_solver.regret)
    decaying_epsilon_greedy_solver.plot_results([decaying_epsilon_greedy_solver], ["DecayingEpsilonGreedy"])
    

if __name__ == "__main__":
    main3()  

