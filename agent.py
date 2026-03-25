class BespokeAgent:
    def __init__(self, env):
        self.env = env

    def decide(self, observation):
        '''决策函数：根据当前状态决定动作'''
        if isinstance(observation, tuple):
            observation =  observation[0]
        position, velocity = observation
        lb = min(-0.09 * (position + 0.25) ** 2 + 0.03, 
                 0.03 * (position + 0.9) ** 4 - 0.008)
        ub = -0.07 * (position - 0.38) ** 2 + 0.06
        if lb < velocity < ub:
            action = 2 # 加速向右
        else:
            action = 0 # 向左加速
        return action # 返回动作

    def learn(self, *args):
        '''学习函数：根据经验学习'''
        pass
