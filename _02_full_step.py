import gym
from gym import envs
import numpy as np
from agent import BespokeAgent

# 查看当前gym库注册了哪些环境
env = gym.make("MountainCar-v0")
print(f'观测空间：{env.observation_space}')
print(f'动作空间：{env.action_space}')
print(f'观测范围：{env.observation_space.low} ~ {env.observation_space.high}')
print(f'动作数：{env.action_space.n}')

agent = BespokeAgent(env)

def play_montecarlo(env,agent,render=False,train=False):
    episode_reward = 0  # 记录回合总奖励，初始化为0 
    observation = env.reset()
    while True:  # 开始回合
        if render:
            env.render()
        action = agent.decide(observation)
        next_observation, reward, done, info = env.step(action)
        episode_reward += reward
        if train:
            agent.learn(observation, action, reward, done) # 学习
        if done:  # 回合结束
            break
        
        observation = next_observation
    
    return episode_reward


if __name__ == '__main__':
    #env.seed(0)
    episode_reward = play_montecarlo(env, agent, render=True)
    print(f'回合奖励：{episode_reward}')
    env.close()
    episode_rewards = [play_montecarlo(env, agent) for _ in range(50)]
    print(f'平均回合奖励：{np.mean(episode_rewards)}')