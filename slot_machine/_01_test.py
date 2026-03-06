import  numpy as np

class SlotMachine:
    def __init__(self, p):
        self.p = p

    def pull(self):
        return np.random.random() < self.p

class SlotMachineEnv:
    def __init__(self, num_machines=10):
        self.num_machines = num_machines
        self.machines = [SlotMachine(np.random.uniform(0, 1)) for _ in range(num_machines)]
        self.current_machine = 0

    def reset(self):
        self.current_machine = 0
        return self.current_machine

    def step(self, action):
        if action == 0:
            self.current_machine = (self.current_machine + 1) % self.num_machines
        return self.current_machine, 0, False, {}
    
    def render(self):
        print(f"Current machine: {self.current_machine}")
        print(f"Machines: {self.machines}")

if __name__ == "__main__":
    env = SlotMachineEnv()
    env.reset()
    env.step(0)
    env.render()