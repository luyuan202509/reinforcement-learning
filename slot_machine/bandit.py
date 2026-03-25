import numpy as np 

class Bandit:
    ''' 老虎机 稳态策略'''
    def __init__(self, arms=10):
        self.rates = np.random.rand(arms)# 每个臂的奖励概率
    
    def play(self,arm):
        rate = self.rates[arm]# 选择臂的奖励概率
        if rate > np.random.rand():# 随机选择一个奖励概率
            return 1 # 奖励
        else:
            return 0 # 不奖励

class NonStatBandit:
    '''老虎机 非稳态策略'''
    def __init__(self, arms=10):
        self.arms = arms
        self.rates = np.random.rand(arms)   
    
    def play(self,arm):
        rate = self.rates[arm]
        self.rates += 0.1 * np.random.randn(self.arms) # 添加噪声
        if rate > np.random.rand():
            return 1
        else:
            return 0

class Agent:
    def __init__(self, epsilon,action_size=10):
        self.epsilon = epsilon
        self.Qs = np.zeros(action_size)
        self.ns = np.zeros(action_size)

    def update(self,action,reward):
        self.ns[action] += 1
        self.Qs[action] += (reward - self.Qs[action]) / self.ns[action]
        # self.Qs[action] = round(self.Qs[action], 2)
    
    def get_action(self):
        if np.random.rand() < self.epsilon:
            return np.random.randint(0, len(self.Qs))
        return np.argmax(self.Qs)

class AlphaAgent:
    def __init__(self, epsilon,alpha, action_size=10):
        self.epsilon = epsilon
        self.alpha = alpha
        self.Qs = np.zeros(action_size)

    def update(self,action,reward):
        # 使用alpha更新Q值
        self.Qs[action] += self.alpha * (reward - self.Qs[action])

    def get_action(self):
        if np.random.rand() < self.epsilon:
            return np.random.randint(0, len(self.Qs))
        return np.argmax(self.Qs)

def play_slot_1():
    '''连续3次选择臂0'''
    bandit = Bandit(arms=10)
    for i in range(3):
        print(bandit.play(0))

def play_slot_2():
    '''连续10次选择臂0'''
    bandit = Bandit()
    Q = 0 
    for n in range(1,11):
        reward = bandit.play(0)  # 选择臂0的奖励
        Q = round(Q + (reward - Q) / n, 2) # 计算Q值，保留2位小数
        print(f"第{n}次试验，奖励为{reward}，Q值为{Q}")

def play_slot_3():
    '''随机选择臂，计算Q值'''
    bandit = Bandit()
    Qs = np.zeros(10)
    ns = np.zeros(10)
    for i in range(11):
        action = np.random.randint(0, 10) # 随机选择一个臂
        reward = bandit.play(action)

        ns[action] += 1 

        Qs[action] = round(Qs[action] + (reward - Qs[action]) / ns[action], 2)
        print(f"第{i}次试验，选择臂{action}，奖励为{reward}，Q值为{Qs[action]}")




if __name__ == "__main__":
    pass 
        