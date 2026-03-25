import gym
from gym import envs

# 查看当前gym库注册了哪些环境
env = gym.make("CartPole-v1")
env_ids = list(envs.registry.keys())
print(env_ids)


