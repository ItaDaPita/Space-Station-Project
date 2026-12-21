from Capability import Capability
from Tool import Tool

# a robotic arm analysis + lifting  costs 4 energy
class RoboticArm(Tool):
    def __init__(self, name="RoboticArm", max_arm_load=10):
        # invalid inputs
        if not isinstance(max_arm_load, int) or isinstance(max_arm_load, bool):
            raise TypeError("max_arm_load must be type of int")
        # invalid inputs
        if max_arm_load <= 0:
            raise ValueError("max_arm_load must be greater than 0")
        super().__init__(name, energy_cost=4, capabilities=[Capability.ANALYSIS, Capability.LIFTING])
        self.__max_arm_load = max_arm_load

    def get_max_arm_load(self):
        return self.__max_arm_load

    def use(self):
        print(f"Robotic arm {self.get_name()} is being used.")
        return super().use()
