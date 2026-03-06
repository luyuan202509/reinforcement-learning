import matplotlib.pyplot as plt
from bandit import Bandit,Agent
steps = 1000 
epsilon = 0.1

bandit = Bandit(arms=10)
agent = Agent(epsilon)

total_reward =0
total_rewards = []
rates = []

for step in range(steps):
    action = agent.get_action() # 1 选择行动
    reward = bandit.play(action) # 2 实际去玩，获得奖励
    agent.update(action,reward) # 从行动和奖励更新Q值，学习
    total_reward += reward
    total_rewards.append(total_reward)
    rates.append(total_reward/(step+1))
    #print(f"第{step}步，选择臂{action}，奖励为{reward}，Q值为{agent.Qs[action]}")

print(f"总奖励为{total_reward}")

# 绘制图形
plt.ylabel('Total reward')
plt.xlabel('Steps')
plt.plot(total_rewards)
plt.show()

# 绘制图形2
plt.ylabel('Rates')
plt.xlabel('Steps')
plt.plot(rates)
plt.show()