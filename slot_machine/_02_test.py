import numpy as np 

np.random.seed(0)
rewards = []

for n in range(1,11):
    reward = np.random.rand()
    rewards.append(reward)
    Q = sum(rewards) / n
    print(f"第{n}次试验，奖励为{reward}，Q值为{Q}")


# 求样本均值2 

Q = 0 
for n in range(1,11):
    reward = np.random.rand()
    Q = Q + (reward - Q) / n
    print(f"第{n}次试验，奖励为{reward}，Q值为{Q}")